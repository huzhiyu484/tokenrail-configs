# Changelog

All notable changes to the TokenRail client configuration repository are documented here.

## [1.0.0] - 2026-12-28

### Added

- Official configuration templates for Claude Code, OpenAI Codex, OpenCode, Cline, Roo Code, Cursor, and SillyTavern.
- GPT-6.3-astra, Claude 5.5, Gemini 4 per-call, Chinese-model, and image/video tier documentation.
- English and Russian quick-start guides with verified Frankfurt-to-Russia latency notes.
- Zero-dependency `tools/verify-gateway.py` gateway auditor.
- Reproducible `benchmark/verify_cache_and_latency.py` benchmark script.
- Repository validation workflow and local `scripts/validate_repo.py` checker.
- MIT license, contribution guide, security policy, and issue templates.

### Changed

- Updated model names, prices, cache ratios, and base URLs against the live production catalog.
- Standardized all templates on `https://tokenrail.org` and `https://tokenrail.org/v1`.
- Added explicit warnings not to enable client-side Fast/Priority on tiers where server-side Fast is already active.
