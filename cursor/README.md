# Cursor IDE Custom API Setup for TokenRail

Use your own [TokenRail](https://tokenrail.org) key inside **Cursor** to access 120+ models without regional blocks or VPN overhead (43–48 ms TCP RTT directly from Moscow/SPb, measured 2026-12-28).

## Setup Steps

1. Open **Cursor Settings** (`Ctrl + ,` / `Cmd + ,`) -> **Models**.
2. Toggle **OpenAI API Key** ON and paste your TokenRail key (`sk-...`).
3. Toggle **Override OpenAI Base URL** ON and set:
   ```text
   https://tokenrail.org/v1
   ```
4. Click **+ Add model** and add any TokenRail model ID:
   - `gpt-6.3-astra`
   - `gpt-6.2-sol`
   - `claude-sonnet-5-5`
   - `claude-opus-5-5`
   - `gemini-4-carbon-percall`
5. Click **Verify** and start coding.

- Pricing & live model latency: https://tokenrail.org/pricing
- Full setup docs (EN/RU/JA/FR/ES/VI): https://tokenrail.org/about
