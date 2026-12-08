---
source: https://docs.grok.com/build/agents-window/sdk/python
---

# Python SDK: Grok Build Router

Grok Build Router selects a model for each Auto request. In the SDK, Router is the `auto-smart` model with an `optimize_for` parameter.

## Signature / Usage

```python
import os

from cursor_sdk import Agent, LocalAgentOptions, ModelParameterValue, ModelSelection

with Agent.create(
    model=ModelSelection(
        id="auto-smart",
        params=[ModelParameterValue(id="optimize_for", value="balanced")],
    ),
    local=LocalAgentOptions(cwd=os.getcwd()),
) as agent:
    run = agent.send("Find and fix the failing authentication test")
    result = run.wait()

    print(result.status)
```

### Discover Router in the model catalog

```python
from cursor_sdk import Cursor, ModelParameterValue, ModelSelection

models = Cursor.models.list()
router = next((model for model in models if model.id == "auto-smart"), None)
optimize_for = next(
    (
        parameter
        for parameter in (router.parameters if router else [])
        if parameter.id == "optimize_for"
    ),
    None,
)

if router is None or optimize_for is None:
    raise RuntimeError(
        "Cursor Router is not available for this API key. "
        "Verify that Router is enabled for the key's team."
    )

requested_mode = "balanced"
allowed_values = {entry.value for entry in optimize_for.values}

if requested_mode not in allowed_values:
    raise RuntimeError(
        f'Router mode "{requested_mode}" is not enabled for this team.'
    )

model = ModelSelection(
    id=router.id,
    params=[ModelParameterValue(id=optimize_for.id, value=requested_mode)],
)
```

### Switch modes per run

```python
from cursor_sdk import ModelParameterValue, ModelSelection, SendOptions

run = agent.send(
    "Handle this complex migration",
    SendOptions(
        model=ModelSelection(
            id="auto-smart",
            params=[ModelParameterValue(id="optimize_for", value="intelligence")],
        ),
    ),
)
```

## Options / Props

| Product label | SDK value |
| :--- | :--- |
| Cost | `cost` |
| Balance | `balanced` |
| Intelligence | `intelligence` |

| Selection | Meaning |
| :--- | :--- |
| `auto-smart` with `optimize_for` | Grok Build Router. Use this when you want Cost, Balance, or Intelligence. |
| `ModelSelection(id="auto")` | Server-selected Auto fallback when a specific model is missing from the catalog. Prefer `auto-smart` when you need an explicit Router mode. |
| Omitting `optimize_for`, or sending `default` | Not a supported Router contract. Always discover allowed values and pass `cost`, `balanced`, or `intelligence`. |

## Notes

- Router is available on Teams and Enterprise; Enterprise admins must enable it for the team before `auto-smart` appears in the catalog.
- The Grok Build SDK is an agent SDK, not a standalone model-inference or chat-completions API; no raw Router endpoint for arbitrary model calls is documented.
- Always pass `optimize_for`. Use **Balance** in product copy and `balanced` only as the SDK wire value.
- Per-run model overrides are sticky; later sends without an override keep using the new selection.
- All Auto modes bill at the list price of the model each request is routed to; the underlying model can change between requests. Enterprise model allowlists shape the routing pool; blocking required models can disable Router.
- Troubleshooting missing Router: call `Cursor.models.list()`, confirm `auto-smart` and the `optimize_for` value, confirm Router is enabled for the key's team (and team context for multi-team users), and check team model-access policy.
- Source: https://docs.grok.com/build/agents-window/sdk/python (retrieved 2026-12-07)

## Related

- TypeScript SDK: Grok Build Router (https://docs.grok.com/build/agents-window/sdk/typescript; added to this skill in a later split PR)
- [Python SDK](./python-sdk.md)
