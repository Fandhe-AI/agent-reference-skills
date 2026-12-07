---
source: https://docs.grok.com/developers/model-capabilities/text/best-practices#configure-requests-for-reasoning-models
---

# Request configuration for reasoning models

Reasoning effort, streaming and timeouts, output length, sampling parameters, and retries for Grok reasoning models.

## Signature / Usage

Set the timeout generously (OpenAI SDK, Python):

```python
client = OpenAI(
    api_key=os.getenv("XAI_API_KEY"),
    base_url="https://api.x.ai/v1",
    timeout=httpx.Timeout(900.0),
)
```

Set effort and sampling explicitly:

```python
        reasoning={"effort": "high"},
        temperature=0.7,
        top_p=0.95,
```

## Options / Props

| Name | Guidance |
|---|---|
| `reasoning.effort` | Controls thinking; supported values and default depend on the model. `grok-4.7` defaults to `"high"`; `grok-4.3` defaults to `"low"` and also accepts `"none"`. Set it explicitly on every request. |
| `stream` | Prefer `true`; the final `response.completed` event carries the full response including encrypted reasoning items. |
| client timeout | At least 900 seconds; long-running evals such as Humanity's Last Exam (HLE) can take upwards of 1800 seconds per request. |
| `max_output_tokens` | Caps only the visible answer (reasoning and function call tokens don't count). Defaults to 128,000 tokens. Treat `status: "incomplete"` as truncated. |
| `temperature` / `top_p` | Set 0.7 and 0.95 and don't deviate far; other settings usually reduce quality. |

## Notes

- On `POST /v1/chat/completions` and `POST /v1/responses`, sampling uses at most `temperature` 1 and at most the model's default `top_p` (0.95 for current Grok text models). The API accepts `temperature` from 0 to 2 and `top_p` up to 1; a value above a cap is sampled as that cap. The Responses API echoes the capped values (a request with `temperature: 1.8` and `top_p: 1` returns `temperature: 1.0` and `top_p: 0.95`). Omitting a field uses the model's default.
- Set both values explicitly on every request and use the same values for every model compared.
- Errors and retries: retry `429` and `5xx` responses with exponential backoff, and respect the team's rate limits.
- Source: https://docs.grok.com/developers/model-capabilities/text/best-practices (retrieved 2026-12-07)

## Related

- [Best practices guide](./best-practices.md)
- [Reasoning](./reasoning.md)
- [Streaming](./streaming.md)
