---
source: https://github.com/meta-models/legal-agent-workshop/blob/0e32178548680a2ec8c78b883c1d501afc33cdef/agent/scripts/preflight.py
---

# List models

Check that a key works and which models it can use with `client.models.list()`.

## Signature / Usage

```python
    try:
        models = {m.id for m in client.models.list().data}
    except openai.APIError as error:
        raise RuntimeError(
            f"Model API unreachable: {error}. Check MODEL_API_KEY in agent/.env."
        ) from None
    missing = [m for m in (settings.model(), settings.sam_model()) if m not in models]
    if missing:
        raise RuntimeError(f"MODEL_API_KEY works but cannot use: {', '.join(missing)}")
```

The client used above:

```python
DEFAULT_BASE_URL = "https://api.meta.ai/v1"
MAX_RETRIES = 4
TIMEOUT_SECONDS = 180
```

```python
def make_client() -> OpenAI:
    """An OpenAI client for the Meta Model API, from MODEL_API_KEY and MODEL_API_BASE_URL."""
    key = os.environ.get("MODEL_API_KEY", "")
    if not key:
        raise MissingKeyError("MODEL_API_KEY is not set: add it to agent/.env")
    return OpenAI(
        api_key=key,
        base_url=os.environ.get("MODEL_API_BASE_URL") or DEFAULT_BASE_URL,
        max_retries=MAX_RETRIES,
        timeout=TIMEOUT_SECONDS,
    )
```

## Options / Props

Parameters shown in legal-agent-workshop at 0e32178; not an exhaustive list.

| Name | Description |
| --- | --- |
| `client.models.list().data` | Model entries; the source reads only `id` from each |
| `max_retries` | `4` in the workshop client |
| `timeout` | `180` seconds in the workshop client |
| `MODEL_API_BASE_URL` | Optional base URL override read by the workshop client |

## Notes

- Other response fields are not shown in the source and are not documented here.
- The workshop client's docstring says the SDK retries rate limits (429) and overloads (503) on its own, waiting as long as the API asks.
- `settings`, `MissingKeyError`, and `logger` are defined by the workshop project.
- Source: https://github.com/meta-models/legal-agent-workshop/blob/0e32178548680a2ec8c78b883c1d501afc33cdef/agent/scripts/preflight.py (commit 0e32178; retrieved 2026-12-23)
- Source: https://github.com/meta-models/legal-agent-workshop/blob/0e32178548680a2ec8c78b883c1d501afc33cdef/agent/agent_kit/client.py (commit 0e32178; retrieved 2026-12-23)

## Related

- [Models seen in the cookbook](./models-seen.md)
- [Errors and retry](./errors-and-retry.md)
