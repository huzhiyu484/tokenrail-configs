# TokenRail SDK & Client Configuration Templates

![TokenRail Unified AI API Gateway](assets/tokenrail-banner-en.jpg)

Official ready-to-use configuration templates for **[TokenRail](https://tokenrail.org)** — Managed Cloud Developer AI Inference API Platform (OpenAI `/v1`, Anthropic `/v1/messages`, Google Gemini `/v1beta`, 113+ models).

- **Website & Console:** https://tokenrail.org
- **Full Documentation (6 Languages):** https://tokenrail.org/about
- **Claude Code / Codex / Cline Guide:** https://tokenrail.org/guides/claude-code
- **SillyTavern Flat Per-Call Guide:** https://tokenrail.org/guides/sillytavern
- **Ultra-Low-Cost Chinese Models (DeepSeek V4 / GLM 5.3–5.4 / MiniMax / Kimi):** https://tokenrail.org/guides/chinese-models
- **Pay-As-You-Go API vs $200/mo Subscriptions (Honest Math):** https://tokenrail.org/guides/pay-as-you-go-vs-subscription
- **Русская документация (без VPN из РФ):** [`README.ru.md`](README.ru.md) | https://tokenrail.org/guides/russia-api
- **Official Updates Channel:** https://t.me/tokenrail_ai
- **Support:** `support@tokenrail.org` | Telegram `@tokenrail_tim`

---

## Unified Base URLs

| Protocol / Client | Base URL |
|---|---|
| **OpenAI-Compatible** (Codex, SillyTavern, Cursor, Cline, OpenCode, Image API) | `https://tokenrail.org/v1` |
| **Anthropic Native** (Claude Code CLI, Anthropic SDK) | `https://tokenrail.org` *(do NOT add `/v1`)* |
| **Google Gemini Native** (Gemini SDK `/v1beta`, Antigravity) | `https://tokenrail.org` |

> **Important Note on GPT Fast Mode:** Every GPT compute tier except `gpt-plus` (`default`, `gpt-pro`, `gpt-pro-plus`, `gpt-ultrafast`) already includes server-side Fast / UltraFast routing by default. Do **not** enable client-side `--fast` or `service_tier="priority"`.

---

## Included Templates

- [`claude-code/settings.json`](claude-code/settings.json) — Native Anthropic `/v1/messages` with Prompt Caching & Extended Thinking (`claude-sonnet-5-5`, `claude-opus-5-5`, `claude-fable-5-2`)
- [`codex/config.toml`](codex/config.toml) — Native OpenAI `/v1/responses` for `@openai/codex` (`gpt-6.2-sol`, `gpt-6.2-astra`)
- [`cline-roo-code/README.md`](cline-roo-code/README.md) — Native Anthropic & OpenAI-compatible setup for Cline & Roo Code in VS Code
- [`cursor/README.md`](cursor/README.md) — Custom OpenAI Base URL setup for Cursor IDE
- [`opencode/opencode.json`](opencode/opencode.json) — Dual OpenAI + Anthropic provider config for OpenCode
- [`sillytavern/TokenRail-AntiTruncation-Preset.json`](sillytavern/TokenRail-AntiTruncation-Preset.json) — 1-click importable SillyTavern preset tuned for flat per-call long-context models (`gemini-4-carbon-antitrunc-percall`)
- [`tools/verify-gateway.py`](tools/verify-gateway.py) — Zero-dependency neutral Python auditor to verify `/v1/models`, hidden prompt-token inflation, SSE TTFT, and Anthropic `/v1/messages` prompt caching on any gateway
- [`README.ru.md`](README.ru.md) — Full Russian quick-start & pricing guide (94–130 ms from Russia without VPN)
- **OpenRouter Comparison & Context Cost Calculator:** https://tokenrail.org/compare/openrouter

---

## Быстрый старт (RU)

- Работает **без VPN из РФ** (94–130 ms из Москвы, SSE без буферизации).
- Один API-ключ для 113 моделей (`GPT-6.2`, `Claude Opus 5.5 / Fable 5.2`, `Gemini 4 Carbon`, `Grok 4.7`, `DeepSeek V4`) с потокенным и фиксированным `per-call` биллингом.
- Подробные инструкции по CC Switch, Claude Code, Codex, Antigravity, SillyTavern и генерации изображений: https://tokenrail.org/about
