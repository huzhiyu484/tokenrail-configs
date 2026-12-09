# TokenRail — Готовые конфиги AI API для РФ без VPN (Claude Code, Codex, Cline, Cursor, SillyTavern)

![TokenRail AI API Шлюз — Тарифы и модели](assets/tokenrail-banner-ru.jpg)

**[TokenRail](https://tokenrail.org)** — единая облачная AI API-платформа для разработчиков (113+ моделей в одном ключе). Работает **напрямую из России без VPN** (подтверждённый пинг 94–130 ms из Москвы и СПб, стриминг SSE без буферизации).

- **Сайт и консоль:** https://tokenrail.org
- **Руководство для РФ (RU):** https://tokenrail.org/guides/russia-api
- **Полная документация (6 языков):** https://tokenrail.org/about
- **Канал обновлений и статуса:** https://t.me/tokenrail_ai
- **Поддержка:** `support@tokenrail.org` | Telegram `@tokenrail_tim`

---

## Базовые URL (один API-ключ для всех протоколов)

| Протокол / Клиент | Base URL |
|---|---|
| **OpenAI-совместимый** (Codex, Cursor, Cline, Roo Code, SillyTavern, OpenCode) | `https://tokenrail.org/v1` |
| **Нативный Anthropic** (Claude Code CLI, Prompt Caching, Extended Thinking) | `https://tokenrail.org` *(без `/v1`)* |
| **Нативный Google Gemini** (Gemini SDK `/v1beta`, Antigravity) | `https://tokenrail.org` |

---

## Тарифные уровни (0.05x–0.55x от официальной цены)

| Уровень | Примеры моделей | Стоимость |
|---|---|---|
| `gpt-plus (0.05x)` | `gpt-6.2-sol` | `$0.10 / $0.50` за 1M токенов |
| `gpt-pro (0.10x)` | `gpt-6.2-sol` (серверный Fast уже включён) | `$0.20 / $1.00` за 1M токенов |
| `claude-eco (0.15x)` | `claude-sonnet-5-5` / `claude-opus-5-5` | `$0.30/$1.50` · `$0.60/$3.00` за 1M |
| `claude-pro (0.22x)` | `claude-sonnet-5-5` / `claude-opus-5-5` (Extended Thinking) | `$0.44/$2.20` · `$0.88/$4.40` за 1M |
| `per-call (0.50x)` | `gemini-4-hydrogen` / `neon` / `carbon-percall` (до 1M ctx) | **Фикс `$0.018` / `$0.022` / `$0.028` за запрос** |
| `image-studio (0.50x)` | `gpt-image-2.6`, 4K генерация и видео | Генерация изображений и видео |

- **Оплата от `$0.50`** без зарубежной карты через Telegram **`@CryptoBot`** (USDT/TON/BTC без комиссии сети) и **NOWPayments** (350+ монет).
- **`$0.10` на тест** сразу после подтверждения почты.
- **0% списаний** при ошибках или пустых ответах благодаря автоматическому фэйловеру на сервере.

---

## Готовые файлы в репозитории

- [`claude-code/settings.json`](claude-code/settings.json) — нативный Anthropic `/v1/messages` с Prompt Caching
- [`codex/config.toml`](codex/config.toml) — конфиг для `@openai/codex`
- [`cline-roo-code/README.md`](cline-roo-code/README.md) — настройка Cline и Roo Code
- [`cursor/README.md`](cursor/README.md) — подключение в Cursor IDE
- [`opencode/opencode.json`](opencode/opencode.json) — конфиг OpenCode
- [`sillytavern/TokenRail-AntiTruncation-Preset.json`](sillytavern/TokenRail-AntiTruncation-Preset.json) — анти-обрыв пресет для SillyTavern (`per-call` без переплаты за длинный контекст)
