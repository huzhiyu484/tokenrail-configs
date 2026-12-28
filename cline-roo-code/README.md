# Cline & Roo Code Configuration for TokenRail

Run **Cline** or **Roo Code** in VS Code with native Anthropic prompt caching (`/v1/messages`) or OpenAI-compatible (`/v1`) endpoints through [TokenRail](https://tokenrail.org).

## Option A: Native Anthropic Provider (Recommended for Claude Sonnet 5.5 / Opus 5.5)

1. Open **Cline / Roo Code** Settings -> **API Provider** -> select **`Anthropic`**.
2. Check **Use custom base URL** and enter:
   ```text
   https://tokenrail.org
   ```
   *(Do NOT append `/v1` for the native Anthropic provider.)*
3. Paste your TokenRail API key (`sk-...`).
4. Select `claude-sonnet-5-5` (`$0.30/$1.50` per 1M in `claude-eco`, `$0.44/$2.20` in `claude-pro`) or `claude-opus-5-5` (`$0.60/$3.00` in `claude-eco`, `$0.88/$4.40` in `claude-pro`).

## Option B: OpenAI-Compatible Provider (GPT-6.2 / Gemini 4 Per-Call / DeepSeek V4)

1. Open Settings -> **API Provider** -> select **`OpenAI Compatible`**.
2. **Base URL:** `https://tokenrail.org/v1`
3. **API Key:** your TokenRail key (`sk-...`)
4. **Model ID:**
   - `gpt-6.3-astra` (`$0.40 / $2.00` per 1M in `gpt-plus`; `$0.80 / $4.00` in `gpt-pro`, server-side Fast included)
   - `gpt-6.2-sol` (`$0.10 / $0.50` per 1M in `gpt-plus`; server-side Fast included in `gpt-pro`+)
   - `gemini-4-hydrogen-percall` (`$0.018` flat/req) or `gemini-4-carbon-percall` (`$0.028` flat/req, up to 1M context)

- Full interactive docs: https://tokenrail.org/about
- Claude Code & Codex guide: https://tokenrail.org/guides/claude-code
- Russia no-VPN guide (RU): https://tokenrail.org/guides/russia-api
