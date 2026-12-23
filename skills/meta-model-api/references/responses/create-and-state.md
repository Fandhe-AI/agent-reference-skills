---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/06_reasoning_tokens.ipynb
---

# Create and state

`client.responses.create()` (`POST /v1/responses`); the server can keep state through `previous_response_id`.

## Signature / Usage

```python
first = client.responses.create(
    model="muse-spark-1.3",
    input="I'm planning a 3-day trip to Lisbon. Suggest one neighborhood to stay in.",
)
print("Turn 1:", first.output_text[:100], "...")

followup = client.responses.create(
    model="muse-spark-1.3",
    input="Why that one over the alternatives?",
    previous_response_id=first.id,
)
print("Turn 2:", followup.output_text[:160])
```

With role-tagged input items and an output cap:

```python
def call_muse(system, user, max_tokens=4096):
    resp = client.responses.create(
        model=MODEL,
        max_output_tokens=max_tokens,
        input=[
            {"role": "system", "content": [{"type": "input_text", "text": system}]},
            {"role": "user", "content": [{"type": "input_text", "text": user}]},
        ],
    )
    return resp.output_text
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Description |
| --- | --- |
| `input` | String, or a list of items with `role` and `content` (`input_text` parts) |
| `previous_response_id` | Continue from a stored response; the server replays history and reasoning |
| `store` | `False` keeps the conversation on the client side |
| `reasoning.effort` | `low`, `medium`, or `high` per `metacua` `llm.py`; the Responses examples set `low` or `high` |
| `max_output_tokens` | Output cap |
| `output_text` | SDK accessor for the text output |

## Notes

- `demo.py` sends a `system` role item; the Chat recipes recommend `developer`. Both are recorded as written.
- For structured output on this endpoint the parameter is `text.format`; see [Document input](../files/document-input.md) for a `json_object` example.
- Retrieving, cancelling, or deleting a response is not shown in the cookbook.
- With `store=False`, how reasoning items can be replayed depends on the request; see [Reasoning replay](./reasoning-replay.md).
- `metacua`'s `llm.py` describes the API's accepted values as `low`, `medium`, and `high`, and its `api_reasoning_effort` maps the CLI's other effort levels onto these three before sending. No Responses example in the cookbook sets `medium` literally.
- `MODEL` and `client` in the second example are set up outside the excerpt.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/06_reasoning_tokens.ipynb (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/02_agent_patterns/05_alert_fatigue_copilot/alert_demo/demo.py (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/03_use_cases/13_macos_cua/python/metacua/llm.py (commit a734562; retrieved 2026-12-23)

## Related

- [Reasoning replay](./reasoning-replay.md)
- [Streaming](./streaming.md)
- [Web search](./web-search.md)
