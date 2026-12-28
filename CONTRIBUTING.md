# Contributing

Thanks for helping keep these TokenRail client templates accurate and useful.

## Useful contributions

- Fix a broken client setup step or outdated model ID.
- Add a minimal, portable configuration for a mainstream developer client.
- Improve the neutral verification and benchmark scripts.
- Report a documentation error with the exact command and observed output.

## Ground rules

1. **Never include real credentials.** Use placeholders such as `sk-REPLACE_WITH_YOUR_TOKENRAIL_KEY`.
2. **Keep templates portable.** Do not hard-code a personal home directory, account ID, or machine-specific path.
3. **Use current public model IDs and pricing.** Verify against `https://tokenrail.org/pricing` or the public `https://tokenrail.org/api/pricing` endpoint before changing a price table.
4. **Do not add promotional claims that cannot be reproduced.** Benchmark numbers must link to a command, date, and environment.
5. **Keep changes focused.** One client or one documentation fix per pull request is easiest to review.

## Local validation

Run the repository checker before opening a pull request:

```bash
python scripts/validate_repo.py
```

It parses every JSON and TOML file, compiles every Python script, checks relative Markdown links, and scans for accidentally committed API keys.

## Pull requests

Describe what changed, which client version you tested, and whether you ran the validator. If you changed a pricing table, include the source URL and date checked.
