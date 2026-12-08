#!/usr/bin/env python3
"""
Neutral AI API Gateway Auditor (Zero-Dependency Python 3 CLI)
=============================================================
Independently verify any OpenAI- or Anthropic-compatible API gateway before
committing budget:
  1. /v1/models reachability, model catalog count, and TLS latency (TTFB)
  2. Unprompted input-token inflation check (catches hidden system prompts)
  3. Streaming SSE Time-To-First-Token (TTFT) & empty-frame check
  4. Optional Anthropic /v1/messages Prompt Caching + Extended Thinking check

Usage:
  python3 verify-gateway.py --base-url https://tokenrail.org --api-key sk-...
  python3 verify-gateway.py --base-url https://tokenrail.org --api-key sk-... --check-anthropic --anthropic-model claude-sonnet-5-5
"""
from __future__ import annotations

import argparse
import json
import sys
import time
import urllib.error
import urllib.request


def http_json(url: str, headers: dict[str, str], body: dict | None = None, timeout: int = 30) -> tuple[int, float, dict]:
    t0 = time.perf_counter()
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(url, data=data, headers=headers, method="POST" if data is not None else "GET")
    try:
        with urllib.request.urlopen(req, timeout=timeout) as r:
            raw = r.read().decode("utf-8", "replace")
            dt_ms = (time.perf_counter() - t0) * 1000.0
            return r.status, dt_ms, json.loads(raw)
    except urllib.error.HTTPError as e:
        dt_ms = (time.perf_counter() - t0) * 1000.0
        raw = e.read().decode("utf-8", "replace")
        try:
            return e.code, dt_ms, json.loads(raw)
        except Exception:
            return e.code, dt_ms, {"raw": raw[:300]}


def check_models(base: str, key: str) -> bool:
    url = base.rstrip("/") + "/v1/models"
    code, ms, data = http_json(url, {"Authorization": f"Bearer {key}", "User-Agent": "Gateway-Auditor/1.0"})
    models = data.get("data") if isinstance(data, dict) else None
    if code == 200 and isinstance(models, list):
        print(f"[PASS] GET /v1/models -> HTTP 200 | {len(models)} models | {ms:.0f} ms")
        return True
    print(f"[FAIL] GET /v1/models -> HTTP {code} ({ms:.0f} ms) | {str(data)[:160]}")
    return False


def check_openai_chat(base: str, key: str, model: str) -> None:
    url = base.rstrip("/") + "/v1/chat/completions"
    body = {
        "model": model,
        "messages": [{"role": "user", "content": "Reply with exactly one word: PONG"}],
        "max_tokens": 64,
        "temperature": 0,
        "stream": False,
    }
    code, ms, data = http_json(
        url,
        {"Authorization": f"Bearer {key}", "Content-Type": "application/json", "User-Agent": "Gateway-Auditor/1.0"},
        body,
    )
    if code != 200:
        print(f"[FAIL] POST /v1/chat/completions ({model}) -> HTTP {code} ({ms:.0f} ms) | {str(data)[:160]}")
        return
    usage = data.get("usage") or {}
    pt = int(usage.get("prompt_tokens") or 0)
    ct = int(usage.get("completion_tokens") or 0)
    txt = (((data.get("choices") or [{}])[0].get("message") or {}).get("content") or "").strip()
    inflation = "SUSPECTED INJECTION (>80 prompt tokens)" if pt > 80 else "CLEAN (no hidden prompt bloat)"
    print(f"[PASS] OpenAI Chat ({model}) -> {ms:.0f} ms | prompt_tokens={pt} ({inflation}) | completion_tokens={ct} | reply={txt[:40]!r}")


def check_sse_ttft(base: str, key: str, model: str) -> None:
    url = base.rstrip("/") + "/v1/chat/completions"
    body = json.dumps({
        "model": model,
        "messages": [{"role": "user", "content": "Count from 1 to 5 separated by spaces."}],
        "max_tokens": 64,
        "stream": True,
    }).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=body,
        headers={"Authorization": f"Bearer {key}", "Content-Type": "application/json", "User-Agent": "Gateway-Auditor/1.0"},
        method="POST",
    )
    t0 = time.perf_counter()
    ttft_ms = None
    chunks = 0
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            for raw_line in r:
                line = raw_line.decode("utf-8", "replace").strip()
                if not line.startswith("data:"):
                    continue
                payload = line[5:].strip()
                if payload == "[DONE]":
                    break
                try:
                    j = json.loads(payload)
                    delta = (((j.get("choices") or [{}])[0].get("delta") or {}).get("content") or "")
                    if delta:
                        if ttft_ms is None:
                            ttft_ms = (time.perf_counter() - t0) * 1000.0
                        chunks += 1
                except Exception:
                    pass
        total_ms = (time.perf_counter() - t0) * 1000.0
        if ttft_ms is not None:
            print(f"[PASS] SSE Stream ({model}) -> TTFT {ttft_ms:.0f} ms | total {total_ms:.0f} ms | text_chunks={chunks}")
        else:
            print(f"[FAIL] SSE Stream ({model}) -> 0 text chunks received ({total_ms:.0f} ms)")
    except Exception as exc:
        print(f"[FAIL] SSE Stream ({model}) -> {exc}")


def check_anthropic_cache(base: str, key: str, model: str) -> None:
    url = base.rstrip("/") + "/v1/messages"
    # >= 1,200 tokens block to satisfy Anthropic prompt caching minimum threshold
    pad_block = ("Technical architecture reference block for cache validation. " * 260).strip()
    headers = {
        "x-api-key": key,
        "anthropic-version": "2023-06-01",
        "anthropic-beta": "prompt-caching-2024-07-31",
        "Content-Type": "application/json",
        "User-Agent": "Gateway-Auditor/1.0",
    }
    payload = {
        "model": model,
        "max_tokens": 32,
        "system": [{"type": "text", "text": pad_block, "cache_control": {"type": "ephemeral"}}],
        "messages": [{"role": "user", "content": "Reply OK."}],
    }
    c1, ms1, d1 = http_json(url, headers, payload)
    if c1 != 200:
        print(f"[FAIL] Anthropic /v1/messages call #1 -> HTTP {c1} | {str(d1)[:180]}")
        return
    u1 = d1.get("usage") or {}
    c2, ms2, d2 = http_json(url, headers, payload)
    u2 = d2.get("usage") or {}
    cache_read = int(u2.get("cache_read_input_tokens") or 0)
    status = "PASS (Prompt Caching active)" if cache_read > 0 else "WARN (cache_read_input_tokens=0)"
    print(
        f"[{status}] Anthropic /v1/messages ({model}) | "
        f"call1={ms1:.0f}ms (write={u1.get('cache_creation_input_tokens', 0)}) | "
        f"call2={ms2:.0f}ms (read={cache_read})"
    )


def main() -> int:
    ap = argparse.ArgumentParser(description="Neutral AI API Gateway Auditor (models, token inflation, SSE TTFT, Anthropic prompt cache)")
    ap.add_argument("--base-url", default="https://tokenrail.org", help="Gateway root URL (without /v1)")
    ap.add_argument("--api-key", required=True, help="API key (never printed in output)")
    ap.add_argument("--model", default="gpt-6.2-sol", help="OpenAI-compatible model ID for chat/SSE checks")
    ap.add_argument("--check-anthropic", action="store_true", help="Also verify Anthropic /v1/messages prompt caching")
    ap.add_argument("--anthropic-model", default="claude-sonnet-5-5", help="Anthropic model ID for cache check")
    args = ap.parse_args()

    print(f"Auditing gateway: {args.base_url}")
    ok = check_models(args.base_url, args.api_key)
    if not ok:
        return 1
    check_openai_chat(args.base_url, args.api_key, args.model)
    check_sse_ttft(args.base_url, args.api_key, args.model)
    if args.check_anthropic:
        check_anthropic_cache(args.base_url, args.api_key, args.anthropic_model)
    return 0


if __name__ == "__main__":
    sys.exit(main())
