# TokenRail SDK & Client Configuration Templates

[![Validate configs](https://github.com/huzhiyu484/tokenrail-configs/actions/workflows/validate.yml/badge.svg)](https://github.com/huzhiyu484/tokenrail-configs/actions/workflows/validate.yml) [![Latest release](https://img.shields.io/github/v/release/huzhiyu484/tokenrail-configs)](https://github.com/huzhiyu484/tokenrail-configs/releases/latest) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

![TokenRail Unified AI API Gateway](assets/tokenrail-banner-en.jpg)

Official ready-to-use configuration templates for **[TokenRail](https://tokenrail.org)** — Managed Cloud Developer AI Inference API Platform (OpenAI `/v1`, Anthropic `/v1/messages`, Google Gemini `/v1beta`, 120+ models, GPT-6.3-astra).

- **Website & Console:** https://tokenrail.org
- **Full Documentation (6 Languages):** https://tokenrail.org/about
- **Claude Code / Codex / Cline Guide:** https://tokenrail.org/guides/claude-code
- **GPT-6.3-astra + OpenAI Codex Guide:** https://tokenrail.org/guides/gpt-6-3-codex
- **SillyTavern Flat Per-Call Guide:** https://tokenrail.org/guides/sillytavern
- **Ultra-Low-Cost Chinese Models (DeepSeek V4 / GLM 5.3–5.4 / MiniMax / Kimi):** https://tokenrail.org/guides/chinese-models
- **Pay-As-You-Go API vs $200/mo Subscriptions (Honest Math):** https://tokenrail.org/guides/pay-as-you-go-vs-subscription
- **Русская документация (без VPN из РФ):** [`README.ru.md`](README.ru.md) | https://tokenrail.org/guides/russia-api
- **Official Updates Channel:** https://t.me/tokenrail_ai
- **24/7 Automated Support Bot (EN / RU):** `@tokenrail_service_bot`
- **Human Support:** `support@tokenrail.org` | Telegram `@tokenrail_tim`

---

## Verified Compute Tiers & Selling Points (120+ Models, One Key)

| Tier (`group`) | Highlights & Models | Verified Pricing |
|---|---|---|
| **GPT-6.3 Flagship Economy (`gpt-plus` · `0.05x`)** | `gpt-6.3-astra` (1.05M ctx, 5% cache), `gpt-6.2-sol`, `gpt-6.2-astra` | **`$0.40 / $2.00`** (6.3-astra) · **`$0.10 / $0.50`** (6.2-sol) per 1M tokens |
| **GPT-6.3 Fast (`gpt-pro` · `0.10x`)** | `gpt-6.3-astra`, `gpt-6.2-sol` (server-side Fast ON) | **`$0.80 / $4.00`** (6.3-astra) · **`$0.20 / $1.00`** (6.2-sol) per 1M tokens |
| **GPT UltraFast 8x (`gpt-ultrafast` · `0.25x`)** | Dedicated priority high-speed queue for coding & agents | Separate UltraFast tier (Fast built in) |
| **Claude 5.5 Native (`claude-eco` `0.15x` / `pro` `0.22x` / `max` `0.55x`)** | `Sonnet 5.5`, `Opus 5.5`, `Fable 5.2` (`/v1/messages` + Prompt Caching + Thinking) | Sonnet **`$0.30/$1.50`**, Opus **`$0.60/$3.00`** / **`$0.88/$4.40`**, Fable **`$4.40/$22.00`** |
| **Gemini 4 Per-Call (`per-call` · `0.50x`)** | `hydrogen`, `neon`, `carbon`, `carbon-antitrunc`, `argon` + `MiniMax-M3.1-Flash-percall` | **Flat `$0.006` / `$0.018`–`$0.032` per request** up to **1M context** (cost never grows with context length!) |
| **Ultra-Low-Cost CN AI (`cn-eco` · `0.06x`)** | `GLM 5.3 Flash`, `DeepSeek V4.1 Flash`, `DeepSeek V4 Pro`, `GLM 5.4`, `MiniMax M4`, `Kimi K2.8` | From **`$0.06 / $0.21`** (GLM 5.3 Flash) & **`$0.12 / $0.48`** (DeepSeek V4.1 Flash) |
| **Image & Video Studio (`image-studio` · `0.50x`)** | **Google Nano Banana 3 (2K / 4K)**, **GPT-Image**, **Grok Video 1.5**, NovelAI Diffusion 5 | 2K/4K images & 1080p video in one unified API |

- **Free `$0.10` Trial:** Instantly credited after email verification on https://tokenrail.org.
- **0% Charge on Errors:** Automatic upstream failover with zero billing on empty replies or 5xx errors.
- **Flexible Top-Ups:** Crypto from **`$0.50`** via `@CryptoBot` (0 gas) or `$2+` via NOWPayments (350+ coins); Russian Rubles / SBP / RF cards 24/7 via `@tokenrail_service_bot`.

---

## Unified Base URLs

| Protocol / Client | Base URL |
|---|---|
| **OpenAI-Compatible** (Codex, SillyTavern, Cursor, Cline, OpenCode, Image API) | `https://tokenrail.org/v1` |
| **Anthropic Native** (Claude Code CLI, Anthropic SDK) | `https://tokenrail.org` *(do NOT add `/v1`)* |
| **Google Gemini Native** (Gemini SDK `/v1beta`, Antigravity) | `https://tokenrail.org` |

> **Important Note on GPT Fast Mode:** Every GPT compute tier except `gpt-plus` (`default`, `gpt-pro`, `gpt-pro-plus`, `gpt-ultrafast`) already includes server-side Fast / UltraFast routing by default. Do **not** enable client-side `--fast` or `service_tier="priority"`.

---

## Quick Start

1. Create an API key at **https://tokenrail.org**.
2. Clone this repository:
   ```bash
   git clone https://github.com/huzhiyu484/tokenrail-configs.git
   cd tokenrail-configs
   export TOKENRAIL_API_KEY="sk-REPLACE_WITH_YOUR_TOKENRAIL_KEY"
   ```
3. Merge the matching template into your existing client configuration:
   - **Claude Code:** merge the `env` block from [`claude-code/settings.json`](claude-code/settings.json) into `~/.claude/settings.json`.
   - **OpenAI Codex:** merge [`codex/config.toml`](codex/config.toml) into `~/.codex/config.toml`.
   - **OpenCode:** merge [`opencode/opencode.json`](opencode/opencode.json) into your OpenCode config.
   - **Cline / Roo Code / Cursor / SillyTavern:** follow the dedicated guides below.
4. Verify the key and catalog with the neutral auditor:
   ```bash
   python3 tools/verify-gateway.py --base-url https://tokenrail.org --api-key "$TOKENRAIL_API_KEY"
   ```

> Never commit a real key. All files in this repository contain placeholders only.

---

## Included Templates

- [`claude-code/settings.json`](claude-code/settings.json) — Native Anthropic `/v1/messages` with Prompt Caching & Extended Thinking (`claude-sonnet-5-5`, `claude-opus-5-5`, `claude-fable-5-2`)
- [`codex/config.toml`](codex/config.toml) — Native OpenAI `/v1/responses` for `@openai/codex` (defaults to `gpt-6.3-astra`; also `gpt-6.2-sol`, `gpt-6.2-astra`)
- [`cline-roo-code/README.md`](cline-roo-code/README.md) — Native Anthropic & OpenAI-compatible setup for Cline & Roo Code in VS Code
- [`cursor/README.md`](cursor/README.md) — Custom OpenAI Base URL setup for Cursor IDE
- [`opencode/opencode.json`](opencode/opencode.json) — Dual OpenAI + Anthropic provider config for OpenCode
- [`sillytavern/TokenRail-AntiTruncation-Preset.json`](sillytavern/TokenRail-AntiTruncation-Preset.json) — 1-click importable SillyTavern preset tuned for flat per-call long-context models (`gemini-4-carbon-antitrunc-percall`)
- [`tools/verify-gateway.py`](tools/verify-gateway.py) — Zero-dependency neutral Python auditor to verify `/v1/models`, hidden prompt-token inflation, SSE TTFT, and Anthropic `/v1/messages` prompt caching on any gateway
- [`benchmark/verify_cache_and_latency.py`](benchmark/verify_cache_and_latency.py) — Reproducible benchmark for network RTT/TLS latency, streaming TPS, and Prompt Caching 5% / 10% input billing verification
- [`README.ru.md`](README.ru.md) — Full Russian quick-start & pricing guide (43–48 ms TCP RTT from Moscow/SPb, measured 2026-12-28)
- **OpenRouter Comparison & Context Cost Calculator:** https://tokenrail.org/compare/openrouter

---

## Быстрый старт (RU)

- Работает **без VPN из РФ** (типичный TCP RTT 43–48 ms из Москвы/СПб по замерам 28.12.2026; HTTPS-запрос 124–147 ms; SSE без буферизации).
- Один API-ключ для 120+ моделей (`GPT-6.3-astra`, `GPT-6.2`, `Claude Opus 5.5 / Fable 5.2`, `Gemini 4 Carbon`, `Grok 4.7`, `DeepSeek V4`) с потокенным и фиксированным `per-call` биллингом.
- Подробные инструкции по CC Switch, Claude Code, Codex, Antigravity, SillyTavern и генерации изображений: https://tokenrail.org/about

---

## Validation and Contributing

Run the repository checker before opening a pull request:

```bash
python scripts/validate_repo.py
```

See [`CONTRIBUTING.md`](CONTRIBUTING.md) for contribution rules and [`SECURITY.md`](SECURITY.md) for private vulnerability reporting. Never paste a real API key into an issue or pull request.

## License

MIT License. See [`LICENSE`](LICENSE).
