# TokenRail Benchmark: Latency + Streaming + Prompt Caching

Zero-dependency Python 3 benchmark for `tokenrail.org` or any compatible gateway.

## 1. Public network latency (no key, no spend)

```bash
python3 verify_cache_and_latency.py --base-url https://tokenrail.org --runs 5
```

It measures TCP/TLS connect, TTFB, and full HTTPS response time, then reads `/api/pricing` to show the declared `cache_ratio` for the target model.

## 2. Streaming TPS + Anthropic prompt-cache usage (uses your key)

```bash
export TOKENRAIL_API_KEY="sk-..."
python3 verify_cache_and_latency.py --base-url https://tokenrail.org \
  --model gpt-6.3-astra --check-cache --anthropic-model claude-sonnet-5-5
```

It checks `/v1/models`, a short chat reply, SSE time-to-first-token and chunk rate, then performs two `/v1/messages` calls with a cached system block. Prompt-caching billing is verified from `cache_read_input_tokens` / `cache_creation_input_tokens` plus the `cache_ratio` in `/api/pricing` (5% means cached input is billed at 5% of standard input; 10% means 10%). Confirm actual balance delta in the TokenRail console; the script never prints or guesses your key.

## Reference measurement (2026-12-28)

Independent check-host.net Russia probes to `tokenrail.org` (Frankfurt) reported typical TCP RTT **43–48 ms** from Moscow and Saint Petersburg, and full HTTPS request time **124–147 ms**. A 512 KiB end-to-end download passed 5/5 check-host nodes and 7 Russian last-mile networks with matching SHA-256.
