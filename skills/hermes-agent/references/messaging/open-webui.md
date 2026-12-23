# Open WebUI

Use Open WebUI as a web frontend for Hermes Agent through the built-in OpenAI-compatible API server (`POST /v1/chat/completions`, SSE streaming; optional `/v1/responses`).

## Signature / Usage

```bash
hermes config set API_SERVER_ENABLED true
hermes config set API_SERVER_KEY your-secret-key
hermes gateway
curl -s -H "Authorization: Bearer your-secret-key" http://127.0.0.1:8642/v1/models
```

```bash
docker run -d -p 3000:8080 \
  -e OPENAI_API_BASE_URL=http://host.docker.internal:8642/v1 \
  -e OPENAI_API_KEY=your-secret-key \
  -e ENABLE_OLLAMA_API=false \
  --add-host=host.docker.internal:host-gateway \
  -v open-webui:/app/backend/data \
  --name open-webui --restart always \
  ghcr.io/open-webui/open-webui:main
```

## Options / Props

| Variable | Default | Description |
|----------|---------|-------------|
| `API_SERVER_ENABLED` | `false` | Enable the API server |
| `API_SERVER_PORT` | `8642` | HTTP port |
| `API_SERVER_HOST` | `127.0.0.1` | Bind address |
| `API_SERVER_KEY` | required | Bearer token; must match Open WebUI's `OPENAI_API_KEY` |
| `API_SERVER_MODEL_NAME` | agent name | Model name shown in the picker |
| Open WebUI `OPENAI_API_BASE_URL` | — | Hermes API URL, must include `/v1` |
| Open WebUI `OPENAI_API_KEY` | — | Must be non-empty and match `API_SERVER_KEY` |

## Notes

- The API server is a Hermes agent runtime, not an LLM proxy: each request creates a server-side `AIAgent`, and tool calls run on the API-server host (remote host means remote `pwd`, file and browser tools).
- Open WebUI talks server-to-server, so `API_SERVER_CORS_ORIGINS` is not needed.
- Open WebUI env vars apply only on first launch; later change connections in Admin Settings -> Connections (or reset the data volume).
- API Type: Chat Completions (default, recommended) or Responses (experimental, structured `function_call` / `function_call_output` SSE items; Open WebUI still sends full history client-side).
- Multi-user (v1.0.8): one gateway serves every agent on the host. Enable the API server only on the default agent (it owns the listener, port `8642` by default); give each named agent only its own `API_SERVER_KEY` in its `.env` (no `API_SERVER_ENABLED` / `API_SERVER_PORT`). Generate a separate random key per agent (`openssl rand -hex 32`), replace existing variables instead of appending duplicates, and keep the `.env` files private. Then run `hermes gateway restart` from the default agent and add one connection per agent with the URL `http://host.docker.internal:8642/p/<agent>/v1` and that agent's `API_SERVER_KEY`. Each agent appears under its own name in the model dropdown.
- "No models": check the `/v1` suffix and Docker networking (`host.docker.internal`, `--network=host`, or `172.17.0.1` on Linux).
- Adapted: On Linux without Docker Desktop, `host-gateway` resolves to the bridge address, so the default loopback bind (`API_SERVER_HOST=127.0.0.1`) is not reachable from the container. Use the upstream Option 2 (`docker run --network=host -e OPENAI_API_BASE_URL=http://localhost:8642/v1 ...`), or bind `API_SERVER_HOST` to an address the container can reach and restrict access (firewall), keeping `API_SERVER_KEY` set (required for every deployment).
- Source: https://hermesagent.com/docs/user-guide/messaging/open-webui (pinned to v1.0.3, retrieved 2026-12-13; some facts updated to v1.0.8 on 2026-12-23; v1.0.3 -> v1.0.8 differences reviewed 2026-12-24)

## Related

- [Messaging Gateway](./messaging.md)
