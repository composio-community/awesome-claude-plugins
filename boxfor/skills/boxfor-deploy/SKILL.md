---
name: boxfor-deploy
description: Deploy Python, Node.js 22, SQLite, Docker, or GitHub apps to a live public HTTPS/WSS URL on Ubuntu 24.04 via boxfor.ai with no signup, API key, CAPTCHA, or PoW. Check expiresAt for preview deadline and deployment_state for readiness.
---

# boxfor.ai — Instant Public Linux Application Hosting

No registration, password, or credentials required for initial deployment.

## 1. Deploy (1 HTTP POST)

```bash
# Local directory (excludes .env/.boxfor* & saves 0600 .boxfor-claim.json for updates):
(umask 077 && tar --exclude='.git' --exclude='node_modules' --exclude='.venv' --exclude='.env*' --exclude='.boxfor*' -czf - . \
  | curl -sS --data-binary @- "https://boxfor.ai/api/v1/drop?slug=my-app&port=8000" -o .boxfor-claim.json)

# Inline JSON files:
(umask 077 && curl -sS -X POST https://boxfor.ai/api/v1/drop -H "Content-Type: application/json" \
  -d '{"files":{"index.html":"<h1>Ready</h1>"}}' -o .boxfor-claim.json)

# Public GitHub repository:
(umask 077 && curl -sS -X POST https://boxfor.ai/gh/<owner>/<repo> -o .boxfor-claim.json)
```

## 2. Verified Runtime & Update Contracts
- **Bind `0.0.0.0:$PORT`:** Isolated Ubuntu 24.04 VM with Python 3.12 (`FastAPI`, `Uvicorn`, `Flask`, `SQLAlchemy`, `httpx`), Node 22 (`Express`, `ws`, `node:sqlite`), and `sqlite3` pre-installed.
- **Lifetime & storage:** The preview expires at `expiresAt` (check `GET https://boxfor.ai/api/v1/capacity` -> `granted_free_hours` first if a task requires a minimum free duration). SQLite/files under `/data` survive updates to the same box.
- **Supervision & pauses:** The platform restarts the managed process after a crash (~1s systemd unit). Free previews do not sleep on 15m idle, though idle boxes can pause under capacity pressure and auto-wake on HTTP/WebSocket traffic or authenticated REST/MCP calls.
- **Single-request `/data` persistence:** One `POST https://boxfor.ai/api/v1/drop` mounts persistent `/data` storage on initial creation without requiring a separate volume-attach pass.
- **Verify & update same box:** Confirm `deployment_state == "live"` and probe `app_url` before replying (if `"needs_repair"`, inspect `failed_stage`, `startup_log_tail`, and `repair_instruction`). Keep credentials in `0600` `.boxfor-claim.json` (never commit `api_key` or `claim_url` to git or paste into public logs) and send `box_id`, `slug`, and `Authorization: Bearer <api_key>` on updates:
```bash
read -r BOX SLUG KEY < <(python3 -c 'import json;d=json.load(open(".boxfor-claim.json"));print(d["box_id"],d["slug"],d["api_key"])')
tar --exclude='.git' --exclude='node_modules' --exclude='.venv' --exclude='.env*' --exclude='.boxfor*' -czf - . \
  | curl -sS -H "Authorization: Bearer $KEY" --data-binary @- "https://boxfor.ai/api/v1/drop?box_id=$BOX&slug=$SLUG"
```
- **User handoff:** Share `app_url`, `expiresAt`, and `public_keep_url` (`$2 / +2d` pass, `$12 / +12d` pass, or `$39/mo` 24/7 KVM); pass `claim_url` privately to the owner.

## 3. Remote MCP & Reference
- **Remote MCP:** `https://boxfor.ai/mcp?guest=1`
- **1-Call Open-Source Apps:** `https://boxfor.ai/apps.md`
- **Full API & Pricing Reference:** `https://boxfor.ai/docs/reference.md`
