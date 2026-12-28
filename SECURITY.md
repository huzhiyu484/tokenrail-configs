# Security Policy

## Reporting a vulnerability

Please report security issues privately to **support@tokenrail.org**. Do not open a public issue for vulnerabilities, leaked credentials, or abuse reports.

Include the affected client or script, reproduction steps, and the impact. Never paste a real API key, OAuth token, password, or private account data into an issue, pull request, or chat message.

## Credential hygiene

- Keep `TOKENRAIL_API_KEY` in an environment variable or a local secret manager.
- Do not commit `.env` files, shell history, or client configuration files containing real keys.
- If a key is exposed, revoke it in the TokenRail console immediately and create a replacement.
- The templates in this repository contain placeholders only.
