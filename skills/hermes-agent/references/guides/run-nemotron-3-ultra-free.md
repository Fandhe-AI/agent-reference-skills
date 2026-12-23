# Run Nemotron 3 Ultra in Hermes Agent

Use NVIDIA Nemotron 3 Ultra in Hermes Agent through OpenRouter's free variant or NVIDIA Build. The Nous Portal free promotion (June 4-18, 2026) has ended.

## Signature / Usage

OpenRouter (free variant): add the key with `hermes model` (choose **OpenRouter**) or in `~/.hermes/.env`:

```bash
OPENROUTER_API_KEY=sk-or-...
```

Then pick this ID in `hermes model` and run `hermes`:

```text
nvidia/nemotron-3-ultra-550b-a55b:free
```

NVIDIA Build: add the key to `~/.hermes/.env`, then start a chat:

```bash
NVIDIA_API_KEY=nvapi-...
```

```bash
hermes chat --provider nvidia --model nvidia/nemotron-3-ultra-550b-a55b
```

Switching later, inside a session:

```text
/model nvidia/nemotron-3-ultra-550b-a55b:free --provider openrouter
```

## Options / Props

| Route | Provider | Model ID | Cost |
|---|---|---|---|
| OpenRouter | `openrouter` | `nvidia/nemotron-3-ultra-550b-a55b:free` | Free variant (OpenRouter's free-tier limits apply) |
| NVIDIA Build | `nvidia` | `nvidia/nemotron-3-ultra-550b-a55b` | NVIDIA Build API key; see NVIDIA's pricing and limits |

## Notes

- The `:free` suffix selects OpenRouter's no-cost variant; without it you use the paid listing. The `:free` variant is not part of the Nous Portal model list.
- To make the NVIDIA route the default, run `hermes model`, choose **NVIDIA NIM**, and select the model.
- If the model is missing from the list, check that `OPENROUTER_API_KEY` or `NVIDIA_API_KEY` is set, then run `hermes model` again.
- Installation steps are in the Installation page.
- Source: https://hermesagent.com/docs/guides/run-nemotron-3-ultra-free (v1.0.8, retrieved 2026-12-23)

## Related

- [Quickstart](../getting-started/quickstart.md)
- [Installation](../getting-started/installation.md)
