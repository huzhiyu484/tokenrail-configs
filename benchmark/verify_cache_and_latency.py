#!/usr/bin/env python3
"""
TokenRail Gateway Benchmark: latency, streaming speed, and Prompt Caching audit
==============================================================================
Zero-dependency Python 3 script. It does not require any third-party package.

What it checks
--------------
1. Public network latency to the gateway root: DNS + TCP + TLS connect time and
   full HTTPS request time (median/min/max over several runs).
2. Public model catalog / pricing metadata: model count and declared `cache_ratio`
   (for example, 0.05 = 5% or 0.10 = 10% cache-input pricing).
3. With `--api-key`: `/v1/models` reachability, a quick chat completion, and a
   streaming SSE run with TTFT + chunk-rate measurements.
4. With `--api-key` and `--check-cache`: two Anthropic `/v1/messages` calls with a
   cached system block. Verifies cache write/read usage fields. For TokenRail,
   compare the console's balance/quota delta against the declared `cache_ratio`
   from `/api/pricing`; cached-token fields alone do not expose billed currency.

Usage
-----
  python3 verify_cache_and_latency.py --base-url https://tokenrail.org
  python3 verify_cache_and_latency.py --base-url https://tokenrail.org \
      --api-key sk-... --model gpt-6.3-astra --check-cache

The API key is read from `--api-key` or the TOKENRAIL_API_KEY environment
variable and is never printed.
"""
from __future__ import annotations

import argparse
import http.client
import json
import os
import ssl
import statistics
import sys
import time
import urllib.error
import urllib.parse
import urllib.request


def _timed_request(method: str, url: str, headers: dict[str, str] | None = None,
                   body: bytes | None = None, timeout: float = 30.0):
    """Return (status, ttfb_ms, total_ms, raw_bytes) using http.client."""
    parsed = urllib.parse.urlsplit(url)
    port = parsed.port
    host = parsed.hostname
    if not host:
        raise ValueError(f"invalid URL: {url}")
    path = parsed.path or "/"
    if parsed.query:
        path += "?" + parsed.query
    if parsed.scheme == "https":
        conn = http.client.HTTPSConnection(host, port or 443, timeout=timeout,
                                           context=ssl.create_default_context())
    else:
        conn = http.client.HTTPConnection(host, port or 80, timeout=timeout)
    t0 = time.perf_counter()
    conn.connect()
    connected = time.perf_counter()
    hdrs = {"User-Agent": "TokenRail-Benchmark/1.0", "Accept": "*/*"}
    if headers:
        hdrs.update(headers)
    conn.request(method, path, body=body, headers=hdrs)
    resp = conn.getresponse()
    ttfb = time.perf_counter()
    data = resp.read()
    end = time.perf_counter()
    status = resp.status
    conn.close()
    return status, (connected - t0) * 1000.0, (ttfb - t0) * 1000.0, (end - t0) * 1000.0, data


def measure_latency(base_url: str, runs: int) -> dict:
    url = base_url.rstrip("/") + "/"
    connects, ttfbs, totals = [], [], []
    last_status = None
    for _ in range(max(1, runs)):
        try:
            status, conn_ms, ttfb_ms, total_ms, _ = _timed_request("GET", url, {"Accept": "text/html"})
            last_status = status
            connects.append(conn_ms)
            ttfbs.append(ttfb_ms)
            totals.append(total_ms)
        except Exception as exc:
            print(f"[WARN] latency run failed: {exc}")
    if not totals:
        print("[FAIL] all public latency probes failed")
        return {}
    result = {
        "runs": len(totals),
        "status": last_status,
        "connect_median_ms": statistics.median(connects),
        "ttfb_median_ms": statistics.median(ttfbs),
        "total_median_ms": statistics.median(totals),
        "total_min_ms": min(totals),
        "total_max_ms": max(totals),
    }
    print(f"[LATENCY] status={last_status} runs={result['runs']} "
          f"connect(TCP/TLS) median={result['connect_median_ms']:.1f} ms | "
          f"TTFB median={result['ttfb_median_ms']:.1f} ms | "
          f"full HTTPS median={result['total_median_ms']:.1f} ms "
          f"(min {result['total_min_ms']:.1f}, max {result['total_max_ms']:.1f})")
    return result


def api_json(url: str, api_key: str, body: dict | None = None, timeout: float = 45.0):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json",
        "User-Agent": "TokenRail-Benchmark/1.0",
    }
    req = urllib.request.Request(url, data=data, headers=headers,
                                 method="POST" if data is not None else "GET")
    t0 = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read().decode("utf-8", "replace")
            return r.status, (time.perf_counter() - t0) * 1000.0, json.loads(raw)
    except urllib.error.HTTPError as e:
        raw = e.read().decode("utf-8", "replace")
        try:
            parsed = json.loads(raw)
        except Exception:
            parsed = {"raw": raw[:300]}
        return e.code, (time.perf_counter() - t0) * 1000.0, parsed


def check_pricing_catalog(base_url: str, model: str) -> dict:
    url = base_url.rstrip("/") + "/api/pricing"
    try:
        with urllib.request.urlopen(url, timeout=20) as r:
            obj = json.loads(r.read().decode("utf-8", "replace"))
    except Exception as exc:
        print(f"[PRICING] unavailable at {url}: {exc}")
        return {}
    rows = obj.get("data") if isinstance(obj, dict) else obj
    if not isinstance(rows, list):
        print("[PRICING] response is not a model list; skipped")
        return {}
    match = next((x for x in rows if isinstance(x, dict) and str(x.get("model_name", "")).lower() == model.lower()), None)
    if not match:
        print(f"[PRICING] model {model!r} not found in public pricing catalog ({len(rows)} rows)")
        return {}
    ratio = match.get("cache_ratio")
    try:
        ratio_float = float(ratio) if ratio is not None else None
    except Exception:
        ratio_float = None
    cache_pct = f"{ratio_float * 100:.1f}% of input" if ratio_float is not None else "not declared"
    print(f"[PRICING] model={model} rows={len(rows)} cache_ratio={ratio!r} ({cache_pct}) "
          f"create_cache_ratio={match.get('create_cache_ratio')!r} "
          f"model_ratio={match.get('model_ratio')!r} completion_ratio={match.get('completion_ratio')!r}")
    return match


def check_models(base_url: str, api_key: str) -> bool:
    url = base_url.rstrip("/") + "/v1/models"
    code, ms, data = api_json(url, api_key)
    rows = data.get("data") if isinstance(data, dict) else None
    if code == 200 and isinstance(rows, list):
        print(f"[PASS] GET /v1/models -> HTTP 200 | {len(rows)} models | {ms:.0f} ms")
        return True
    print(f"[FAIL] GET /v1/models -> HTTP {code} | {ms:.0f} ms | {str(data)[:160]}")
    return False


def check_chat(base_url: str, api_key: str, model: str) -> None:
    url = base_url.rstrip("/") + "/v1/chat/completions"
    body = {
        "model": model,
        "messages": [{"role": "user", "content": "Reply with exactly one word: PONG"}],
        "max_tokens": 16,
        "temperature": 0,
        "stream": False,
    }
    code, ms, data = api_json(url, api_key, body)
    if code != 200:
        print(f"[FAIL] chat {model} -> HTTP {code} | {ms:.0f} ms | {str(data)[:180]}")
        return
    usage = data.get("usage") or {}
    prompt = int(usage.get("prompt_tokens") or 0)
    completion = int(usage.get("completion_tokens") or 0)
    cached = int(((usage.get("prompt_tokens_details") or {}).get("cached_tokens") or 0)) if isinstance(usage.get("prompt_tokens_details"), dict) else 0
    text = (((data.get("choices") or [{}])[0].get("message") or {}).get("content") or "").strip()
    print(f"[PASS] chat {model} -> {ms:.0f} ms | prompt={prompt} completion={completion} "
          f"cached_tokens={cached} | reply={text[:40]!r}")


def check_stream_speed(base_url: str, api_key: str, model: str) -> None:
    url = base_url.rstrip("/") + "/v1/chat/completions"
    payload = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": "Count from 1 to 40 separated by single spaces. Output only the numbers."}],
        "max_tokens": 160,
        "temperature": 0,
        "stream": True,
    }).encode("utf-8")
    req = urllib.request.Request(
        url, data=payload,
        headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json",
                 "User-Agent": "TokenRail-Benchmark/1.0"},
        method="POST",
    )
    t0 = time.perf_counter()
    ttft_ms = None
    first_text = None
    chunks = 0
    chars = 0
    try:
        with urllib.request.urlopen(req, timeout=90) as r:
            for raw_line in r:
                line = raw_line.decode("utf-8", "replace").strip()
                if not line.startswith("data:"):
                    continue
                payload_line = line[5:].strip()
                if payload_line == "[DONE]":
                    break
                try:
                    obj = json.loads(payload_line)
                    delta = (((obj.get("choices") or [{}])[0].get("delta") or {}).get("content") or "")
                except Exception:
                    delta = ""
                if delta:
                    if ttft_ms is None:
                        ttft_ms = (time.perf_counter() - t0) * 1000.0
                        first_text = time.perf_counter()
                    chunks += 1
                    chars += len(delta)
        total_ms = (time.perf_counter() - t0) * 1000.0
        if ttft_ms is None:
            print(f"[FAIL] streaming {model} -> no text chunks ({total_ms:.0f} ms)")
            return
        gen_ms = max(1.0, (time.perf_counter() - (t0 + ttft_ms / 1000.0)) * 1000.0)
        print(f"[PASS] streaming {model} -> TTFT={ttft_ms:.0f} ms | total={total_ms:.0f} ms | "
              f"text_chunks={chunks} ({chunks / (gen_ms / 1000.0):.1f} chunks/s) | chars={chars}")
    except Exception as exc:
        print(f"[FAIL] streaming {model} -> {exc}")


def check_anthropic_cache(base_url: str, api_key: str, model: str) -> None:
    url = base_url.rstrip("/") + "/v1/messages"
    pad = ("Technical architecture reference block for cache validation. " * 260).strip()
    headers = {
        "x-api-key": api_key,
        "anthropic-version": "2023-06-01",
        "anthropic-beta": "prompt-caching-2024-07-31",
        "Content-Type": "application/json",
        "User-Agent": "TokenRail-Benchmark/1.0",
    }
    payload = {
        "model": model,
        "max_tokens": 32,
        "system": [{"type": "text", "text": pad, "cache_control": {"type": "ephemeral"}}],
        "messages": [{"role": "user", "content": "Reply OK."}],
    }
    def call():
        data = json.dumps(payload).encode("utf-8")
        req = urllib.request.Request(url, data=data, headers=headers, method="POST")
        t0 = time.perf_counter()
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                return r.status, (time.perf_counter() - t0) * 1000.0, json.loads(r.read().decode("utf-8", "replace"))
        except urllib.error.HTTPError as e:
            try:
                parsed = json.loads(e.read().decode("utf-8", "replace"))
            except Exception:
                parsed = {}
            return e.code, (time.perf_counter() - t0) * 1000.0, parsed
    c1, ms1, d1 = call()
    if c1 != 200:
        print(f"[FAIL] Anthropic cache call #1 -> HTTP {c1} | {str(d1)[:180]}")
        return
    u1 = d1.get("usage") or {}
    c2, ms2, d2 = call()
    if c2 != 200:
        print(f"[FAIL] Anthropic cache call #2 -> HTTP {c2} | {str(d2)[:180]}")
        return
    u2 = d2.get("usage") or {}
    write1 = int(u1.get("cache_creation_input_tokens") or 0)
    read2 = int(u2.get("cache_read_input_tokens") or 0)
    input2 = int(u2.get("input_tokens") or 0)
    print(f"[CACHE] {model} call1={ms1:.0f}ms write={write1} | call2={ms2:.0f}ms read={read2} input={input2}")
    if read2 > 0:
        print("[PASS] Anthropic prompt caching is active (cache_read_input_tokens > 0).")
        print("       Verify the billed amount by comparing your TokenRail console quota delta with the "
              "cache_ratio declared in /api/pricing; this script does not guess hidden monetary values.")
    else:
        print("[WARN] cache_read_input_tokens=0 on call #2; cache may be cold, unsupported for this model, or blocked.")


def main() -> int:
    ap = argparse.ArgumentParser(description="TokenRail latency, streaming and prompt-cache benchmark")
    ap.add_argument("--base-url", default="https://tokenrail.org", help="Gateway root (without /v1)")
    ap.add_argument("--api-key", default=os.environ.get("TOKENRAIL_API_KEY", ""), help="API key (never printed)")
    ap.add_argument("--model", default="gpt-6.3-astra", help="OpenAI-compatible model for chat/stream tests")
    ap.add_argument("--anthropic-model", default="claude-sonnet-5-5", help="Anthropic model for cache test")
    ap.add_argument("--runs", type=int, default=5, help="Public latency runs (default 5)")
    ap.add_argument("--check-cache", action="store_true", help="Run Anthropic two-call prompt cache check")
    args = ap.parse_args()

    print(f"TokenRail benchmark -> {args.base_url}")
    measure_latency(args.base_url, args.runs)
    check_pricing_catalog(args.base_url, args.model)
    if not args.api_key:
        print("[INFO] no API key supplied; public latency/pricing checks complete. "
              "Set TOKENRAIL_API_KEY or pass --api-key to run spend-incurring API tests.")
        return 0
    if not check_models(args.base_url, args.api_key):
        return 1
    check_chat(args.base_url, args.api_key, args.model)
    check_stream_speed(args.base_url, args.api_key, args.model)
    if args.check_cache:
        check_anthropic_cache(args.base_url, args.api_key, args.anthropic_model)
    return 0


if __name__ == "__main__":
    sys.exit(main())
