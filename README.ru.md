# TokenRail — Готовые конфиги AI API для РФ без VPN (Claude Code, Codex, Cline, Cursor, SillyTavern)

[![Validate configs](https://github.com/huzhiyu484/tokenrail-configs/actions/workflows/validate.yml/badge.svg)](https://github.com/huzhiyu484/tokenrail-configs/actions/workflows/validate.yml) [![Latest release](https://img.shields.io/github/v/release/huzhiyu484/tokenrail-configs)](https://github.com/huzhiyu484/tokenrail-configs/releases/latest) [![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

![TokenRail AI API Шлюз — Тарифы и модели](assets/tokenrail-banner-ru.jpg)

**[TokenRail](https://tokenrail.org)** — единая облачная AI API-платформа для разработчиков (120+ моделей в одном ключе, включая GPT-6.3-astra). Работает **напрямую из России без VPN**: типичный TCP RTT 43–48 ms из Москвы и СПб по замерам 28.12.2026 (HTTPS-запрос 124–147 ms), стриминг SSE без буферизации.

- **Сайт и консоль:** https://tokenrail.org
- **Руководство для РФ (RU):** https://tokenrail.org/guides/russia-api
- **GPT-6.3-astra + OpenAI Codex:** https://tokenrail.org/guides/gpt-6-3-codex
- **Полная документация (6 языков):** https://tokenrail.org/about
- **Канал обновлений и статуса:** https://t.me/tokenrail_ai
- **24/7 Авто-бот поддержки и оплаты РФ (EN / RU):** `@tokenrail_service_bot`
- **Поддержка (оплата / вопросы):** `support@tokenrail.org` | Telegram `@tokenrail_tim`

---

## Базовые URL (один API-ключ для всех протоколов)

| Протокол / Клиент | Base URL |
|---|---|
| **OpenAI-совместимый** (Codex, Cursor, Cline, Roo Code, SillyTavern, OpenCode) | `https://tokenrail.org/v1` |
| **Нативный Anthropic** (Claude Code CLI, Prompt Caching, Extended Thinking) | `https://tokenrail.org` *(без `/v1`)* |
| **Нативный Google Gemini** (Gemini SDK `/v1beta`, Antigravity) | `https://tokenrail.org` |

---

## Быстрый старт

1. Создайте API-ключ в консоли **https://tokenrail.org**.
2. Клонируйте репозиторий и задайте ключ в переменной окружения:

   ```bash
   git clone https://github.com/huzhiyu484/tokenrail-configs.git
   cd tokenrail-configs
   export TOKENRAIL_API_KEY="sk-REPLACE_WITH_YOUR_TOKENRAIL_KEY"
   ```

3. Скопируйте подходящий шаблон в конфигурацию клиента:
   - **Claude Code:** блок `env` из [`claude-code/settings.json`](claude-code/settings.json) в `~/.claude/settings.json`.
   - **OpenAI Codex:** [`codex/config.toml`](codex/config.toml) в `~/.codex/config.toml`.
   - **OpenCode:** [`opencode/opencode.json`](opencode/opencode.json) в конфигурацию OpenCode.
   - **Cline / Roo Code / Cursor / SillyTavern:** инструкции в соответствующих каталогах ниже.
4. Проверьте ключ и каталог моделей нейтральным аудитором:

   ```bash
   python3 tools/verify-gateway.py --base-url https://tokenrail.org --api-key "$TOKENRAIL_API_KEY"
   ```

> Никогда не коммитьте реальный ключ. Во всех файлах репозитория используются только заполнители.

---

## Все тарифы и ключевые преимущества (120+ моделей в одном ключе)

| Уровень (`group`) | Модели и особенности | Актуальная стоимость |
|---|---|---|
| **GPT-6.3 Флагман Эконом (`gpt-plus` · `0.05x`)** | `gpt-6.3-astra` (1.05M контекст, 5% кэш), `gpt-6.2-sol`, `gpt-6.2-astra` | **`$0.40 / $2.00`** (6.3-astra) · **`$0.10 / $0.50`** (6.2-sol) за 1M токенов |
| **GPT-6.3 Fast (`gpt-pro` · `0.10x`)** | `gpt-6.3-astra`, `gpt-6.2-sol` (серверный Fast уже включён) | **`$0.80 / $4.00`** (6.3-astra) · **`$0.20 / $1.00`** (6.2-sol) за 1M токенов |
| **GPT UltraFast 8x (`gpt-ultrafast` · `0.25x`)** | Отдельная приоритетная сверхбыстрая очередь для кода и агентов | Отдельный UltraFast-тариф (`--fast` в клиенте не нужен) |
| **Серия Claude 5.5 (`claude-eco` `0.15x` / `pro` `0.22x` / `max` `0.55x`)** | `Sonnet 5.5`, `Opus 5.5`, `Fable 5.2` (нативный `/v1/messages` + Prompt Caching + Extended Thinking) | Sonnet **`$0.30/$1.50`**, Opus **`$0.60/$3.00`** / **`$0.88/$4.40`**, Fable **`$4.40/$22.00`** |
| **Gemini 4 Per-Call (`per-call` · `0.50x`)** | `hydrogen`, `neon`, `carbon`, `carbon-antitrunc`, `argon` + `MiniMax-M3.1-Flash-percall` (до 1M контекста!) | **Фикс `$0.006` / `$0.018`–`$0.032` за запрос** (цена НЕ растёт от длины контекста!) |
| **Ультра-дешёвые китайские ИИ (`cn-eco` · `0.06x`)** | `GLM 5.3 Flash`, `DeepSeek V4.1 Flash`, `DeepSeek V4 Pro`, `GLM 5.4`, `MiniMax M4`, `Kimi K2.8` | От **`$0.06 / $0.21`** (GLM 5.3 Flash) и **`$0.12 / $0.48`** (DeepSeek V4.1 Flash) |
| **Фото и Видео (`image-studio` · `0.50x`)** | **Google Nano Banana 3 (2K / 4K)**, **GPT-Image**, **Grok Video 1.5**, NovelAI Diffusion 5 | Генерация 2K/4K картинок и 1080p видео в одном API |

- **Оплата от `$0.50`** без зарубежной карты через Telegram **`@CryptoBot`** (USDT/TON/BTC, 0% газ) и **NOWPayments** (350+ монет), а также **рублями / СБП / картой РФ 24/7** через автовыдачу (ссылка в `@tokenrail_service_bot`).
- **`$0.10` на тест** сразу после подтверждения почты на https://tokenrail.org.
- **0% списаний** при ошибках апстрима или пустых ответах благодаря автоматическому фэйловеру.

---

## Готовые файлы в репозитории

- [`claude-code/settings.json`](claude-code/settings.json) — нативный Anthropic `/v1/messages` с Prompt Caching
- [`codex/config.toml`](codex/config.toml) — конфиг для `@openai/codex`
- [`cline-roo-code/README.md`](cline-roo-code/README.md) — настройка Cline и Roo Code
- [`cursor/README.md`](cursor/README.md) — подключение в Cursor IDE
- [`opencode/opencode.json`](opencode/opencode.json) — конфиг OpenCode
- [`sillytavern/TokenRail-AntiTruncation-Preset.json`](sillytavern/TokenRail-AntiTruncation-Preset.json) — анти-обрыв пресет для SillyTavern (`per-call` без переплаты за длинный контекст)
- [`tools/verify-gateway.py`](tools/verify-gateway.py) — нейтральный аудитор без зависимостей: `/v1/models`, скрытое раздувание prompt-токенов, SSE TTFT и Anthropic Prompt Caching
- [`benchmark/verify_cache_and_latency.py`](benchmark/verify_cache_and_latency.py) — открытый скрипт для проверки задержки, скорости стриминга и стоимости Prompt Caching (5% / 10%)

---

## Проверка и участие

Перед отправкой pull request запустите локальную проверку репозитория:

```bash
python scripts/validate_repo.py
```

Правила участия описаны в [`CONTRIBUTING.md`](CONTRIBUTING.md), политика безопасности — в [`SECURITY.md`](SECURITY.md). Никогда не публикуйте реальный API-ключ в issue или pull request.

## Лицензия

MIT License. Подробности в [`LICENSE`](LICENSE).