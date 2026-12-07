---
source: https://geminicli.com/docs/cli/model-routing
---

# Model routing and fallback

Model routing automatically switches to a fallback model when the selected model fails; it is enabled by default and also defines the model selection precedence.

## Signature / Usage

Model routing is managed by the `ModelAvailabilityService`, which monitors model health and automatically routes requests to available models based on defined policies.

1. **Model failure:** If the currently selected model fails (for example, due to quota or server errors), the CLI will initiate the fallback process.
2. **User consent:** Depending on the failure and the model's policy, the CLI may prompt you to switch to a fallback model (by default always prompts you). Some internal utility calls (such as prompt completion and classification) use a silent fallback chain for `gemini-2.5-flash-lite` and will fall back to `gemini-2.5-flash` and `gemini-2.5-pro` without prompting or changing the configured model.
3. **Model switch:** If approved, or if the policy allows for silent fallback, the CLI will use an available fallback model for the current turn or the remainder of the session.

### Local model routing (experimental)

Gemini CLI supports using a local model for routing decisions. When configured, a locally-running Gemma model makes routing decisions instead of a hosted model. The easiest way to set this up is the automated `gemini gemma setup` command.

Snippet taken from https://geminicli.com/docs/core/gemma-setup:

```bash
# One command does everything: downloads runtime, pulls model, configures settings, starts server
gemini gemma setup
```

## Options / Props

### Model selection precedence

| Order | Source | Description |
| --- | --- | --- |
| 1 | `--model` command-line flag | A model specified with the `--model` flag when launching the CLI will always be used. |
| 2 | `GEMINI_MODEL` environment variable | Used if the `--model` flag is not used. |
| 3 | `model.name` in `settings.json` | Used if neither of the above are set. |
| 4 | Local model (experimental) | If the Gemma local model router is enabled in your `settings.json` file, the CLI will use the local Gemma model (instead of Gemini models) to route the request to an appropriate model. |
| 5 | Default model | If none of the above are set, the default model will be used. The default model is `auto`. |

## Notes

- If you are using the default "pro" model and the CLI detects that you are being rate-limited, it automatically switches to the "flash" model for the current session (from the Gemini CLI core overview).
- Local model routing can help reduce costs associated with hosted model usage while offering similar routing decision latency and quality.
- The Gemini API and Google GenAI SDK are covered by the google-gemini-api skill; this page covers only Gemini CLI routing.
- Source: https://geminicli.com/docs/cli/model-routing (v0.72.1, retrieved 2026-12-07)

## Related

- [Model selection](./model-selection.md)
- [Gemma setup (automated)](./gemma-setup.md)
- [Local model routing (manual setup)](./local-model-routing.md)
- [Core overview](./core-overview.md)
