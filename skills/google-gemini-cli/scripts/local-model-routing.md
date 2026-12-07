---
source: https://geminicli.com/docs/core/gemma-setup/
---

# Local Model Routing (gemini gemma)

Commands for the experimental local Gemma model router.

## Signature / Usage

### Set up

```bash
# One command does everything: downloads runtime, pulls model, configures settings, starts server
gemini gemma setup
```

### Setup flags

```bash
gemini gemma setup --port 8080      # custom port
gemini gemma setup --no-start       # don't start server after install
gemini gemma setup --force           # re-download everything
gemini gemma setup --skip-model     # binary only, skip the 1GB model download
```

### Status, start, stop, logs

- `gemini gemma status`
- `gemini gemma start`
- `gemini gemma stop`
- `gemini gemma logs`
- In session: `/gemma`

## Notes

- Experimental. Setup downloads a runtime and a model of about 1 GB, and prompts you to accept the Gemma Terms of Use.
- If the local server is down, the CLI falls back to the cloud classifier.
- Source: https://geminicli.com/docs/core/gemma-setup/ (v0.72.1)

## Related

- [cli-flags.md](./cli-flags.md)
