---
source: https://geminicli.com/docs/core/gemma-setup
---

# gemini gemma (automated local model routing)

Local model routing uses a local Gemma 3 1B model to classify requests: simple requests (like file reads) go to Gemini Flash and complex requests (like architecture discussions) go to Gemini Pro. Experimental.

## Signature / Usage

```bash
# One command does everything: downloads runtime, pulls model, configures settings, starts server
gemini gemma setup
```

You'll be prompted to accept the Gemma Terms of Use. The model is ~1 GB. After setup, just use the CLI normally; routing happens automatically on every request.

Setup flags:

```bash
gemini gemma setup --port 8080      # custom port
gemini gemma setup --no-start       # don't start server after install
gemini gemma setup --force           # re-download everything
gemini gemma setup --skip-model     # binary only, skip the 1GB model download
```

To disable, set `enabled: false` in settings or run `gemini gemma stop` to turn off the server:

```json
{ "experimental": { "gemmaModelRouter": { "enabled": false } } }
```

### Verifying it works

1. Run `gemini gemma status` — all checks should show green.
2. Open two terminals: Terminal 1 runs `gemini gemma logs` (watch for incoming requests); Terminal 2 uses the CLI normally.
3. You should see classification requests appear in the logs as you interact with the CLI.
4. The `/gemma` slash command inside a session shows a quick status panel.

## Options / Props

| Command | What it does |
| --- | --- |
| `gemini gemma setup` | Full install (binary + model + settings + server start) |
| `gemini gemma status` | Health check — shows what's installed and running |
| `gemini gemma start` | Start the LiteRT server (auto-starts on CLI launch by default) |
| `gemini gemma stop` | Stop the LiteRT server |
| `gemini gemma logs` | Tail the server logs to see routing requests live |
| `/gemma` | In-session status check (type it inside the CLI) |

## Notes

- This saves cloud API costs by using local inference for task classification instead of a cloud-based classifier. It adds a few milliseconds of local latency but can significantly reduce the overall token usage for hosted models.
- Under the hood: local Gemma classifies each request as "simple" or "complex" (~100ms); simple goes to Flash, complex to Pro. If the local server is down, the CLI silently falls back to the cloud classifier with no errors.
- If `gemini gemma setup` cannot automatically download binaries (for example, behind a strict corporate firewall), use the manual setup page.
- Local routing runs a Gemma model locally for Gemini CLI routing only; the Gemini API and Google GenAI SDK are covered by the google-gemini-api skill.
- Source: https://geminicli.com/docs/core/gemma-setup (v0.72.1, retrieved 2026-12-07)

## Related

- [Local model routing (manual setup)](./local-model-routing.md)
- [Model routing](./model-routing.md)
