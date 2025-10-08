# tgchat-core

Telegram-first, text-only chatbot with a tiny FastAPI backend, built in a hexagonal (ports & adapters) style.
- Bot calls `/chat` on the API (multi-turn memory in-memory per user).
- OpenRouter by default; switch to vLLM via env only.

## Quickstart (local, no Docker)

```bash
# 1) Install uv (https://docs.astral.sh/uv/getting-started/installation/)
uv sync

# 2) Secrets
cp .env.example .env
# edit .env with your OPENAI_API_KEY (OpenRouter or vLLM) and TELEGRAM_BOT_TOKEN

# 3) Run API (Terminal 1)
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload

# 4) Run Telegram bot (Terminal 2) — polling, calls the API
python -m app.adapters.telegram_bot
```

Endpoints
	•	GET /healthz → {"ok": true}
	•	POST /reset?user_id=... → {"cleared": true}
	•	POST /chat JSON request:

```
{
  "model": "qwen2.5-7b-instruct",
  "user_id": "123456789",
  "messages": [{"role": "user", "content": "Hello"}]
}
```

Response:

```
{ "content": "Hello!", "usage": { "prompt_tokens": 0, "completion_tokens": 0, "total_tokens": 0 } }
```


Telegram
	•	Send /start to clear your history.
	•	Send any text to chat; the bot replies with the model’s response (trimmed to 4000 chars).

Switch to vLLM (config only)

Set in .env:

```
OPENAI_BASE_URL=http://<vllm-host>:8000/v1
MODEL_NAME=<your-local-model-id>
OPENAI_API_KEY=<token-or-dummy-if-required>
```

Restart both processes. No code changes.

Remote Ubuntu (no Docker)

```
sudo apt-get update
sudo apt-get install -y python3.11 python3.11-venv curl git
# install uv per docs
git clone <YOUR_REPO_URL> && cd tgchat-core
uv sync --frozen
cp .env.example .env  # fill secrets
# Terminal 1:
uvicorn app.main:app --host 0.0.0.0 --port 8000
# Terminal 2:
python -m app.adapters.telegram_bot
```

(Recommended: convert the two commands above into systemd services so they restart on boot/failure.)

Notes
	•	Architecture: controllers (FastAPI, Telegram) → orchestrator (core) → LLM port → OpenAI-compatible adapter → provider.
	•	Memory is in-process (Python dict) and cleared with /reset. For production, persist to a DB or cache if needed.

## Systemd units (optional, remote Ubuntu)

Create two services under `/etc/systemd/system/`.

`/etc/systemd/system/tgchat-api.service`:

```
[Unit]
Description=TGChat Core API
After=network.target

[Service]
Type=simple
WorkingDirectory=%h/tgchat-core
EnvironmentFile=%h/tgchat-core/.env
ExecStart=%h/.local/bin/uv run uvicorn app.main:app --host 0.0.0.0 --port 8000
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
```

`/etc/systemd/system/tgchat-bot.service`:

```
[Unit]
Description=TGChat Telegram Bot
After=network.target

[Service]
Type=simple
WorkingDirectory=%h/tgchat-core
EnvironmentFile=%h/tgchat-core/.env
ExecStart=%h/.local/bin/uv run python -m app.adapters.telegram_bot
Restart=always
RestartSec=3

[Install]
WantedBy=multi-user.target
```

Enable and follow logs:

```
sudo systemctl daemon-reload
sudo systemctl enable --now tgchat-api.service
sudo systemctl enable --now tgchat-bot.service
journalctl -u tgchat-api -f
journalctl -u tgchat-bot -f
```
