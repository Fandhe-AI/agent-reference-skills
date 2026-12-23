# Persistent reasoning

Beta Responses API mode that gives GPT-6.3 Astra more time on a single task than it would typically spend even at `max` reasoning effort: it can question its assumptions and reuse what it learns from each attempt, working for up to 24 hours. The API may change.

## Signature / Usage

```python
from openai import OpenAI

client = OpenAI()
response = client.responses.create(
    model="gpt-6.3-astra",
    background=True,
    input=(
        "Schedule an 11-week soccer season for 12 teams. Each team plays once a week "
        "and faces every other team once. Balance home and away games and check for conflicts."
    ),
    tools=[{"type": "clock"}],
    reasoning={"experimental": {"persistent": {"deadline": "24h"}}},
)
```

```bash
curl -fsS https://api.openai.com/v1/responses \
  -H "Authorization: Bearer $OPENAI_API_KEY" \
  --json '{
    "model": "gpt-6.3-astra",
    "input": "Fix `year % 4 == 0` to detect leap years. Check 1900, 2000, and 2024.",
    "background": true,
    "reasoning": { "experimental": { "persistent": { "deadline": "24h" } } },
    "tools": [{ "type": "clock" }]
  }'
```

Steer a running task over WebSocket (steering does not extend the deadline):

```python
from openai import OpenAI

client = OpenAI()
with client.responses.connect() as ws:
    ws.response.create(
        model="gpt-6.3-astra",
        store=False,
        reasoning={"experimental": {"persistent": {"deadline": "24h"}}},
        tools=[{"type": "clock"}],
        input=(
            "Schedule an 11-week soccer season for 12 teams. Each team plays once "
            "a week and faces every other team once. Balance home and away games "
            "and check for conflicts. End with a brief check of each constraint."
        ),
    )
    original_id = None
    for event in ws:
        if event.type == "response.created" and original_id is None:
            original_id = event.response.id
            ws.response.steer(
                previous_response_id=original_id,
                input="Make sure no team plays three consecutive away games.",
            )
        elif event.type == "response.completed" and event.response.id != original_id:
            print(event.response.output_text)
            break
```

Renew the deadline for 24 hours during the current turn by appending this item to `input` after the tool result (keep the original tools, including `clock`):

```json
{
  "type": "configuration_update",
  "reasoning": { "experimental": { "persistent": { "deadline": "24h" } } }
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `reasoning.experimental.persistent.deadline` | string | — | `"24h"` is the only supported value |
| `tools: [{"type": "clock"}]` | hosted tool | — | Include it with persistent reasoning; you do not send a tool result for `clock_call` |
| `reasoning.effort` | — | leave unset | A fixed effort and persistent reasoning cannot be used in the same request |

## Notes

### Timing items

The response carries `reasoning_deadline` (absolute UTC cutoff), `current_time_reminder`, and `clock_call` / `clock_call_output` (same `call_id`) items. Compare each new `reasoning_deadline` with the previous cutoff; with no new item the previous deadline still applies.

| Event | Deadline | Reason |
| --- | --- | --- |
| You enable persistent reasoning | Starts a 24-hour window | `activated` |
| A user starts a new turn after the model's final answer | Renews for 24 hours | `turn_start` |
| You explicitly set persistent reasoning again with `configuration_update` | Renews for 24 hours | `updated` |
| You return a tool result or add instructions while the model is working | Keeps the current cutoff | No new item |
| The model resumes after context compaction | Keeps the current cutoff | `activated` |

### Expired deadline

- Time spent waiting for tools and time queued in background mode count toward the deadline. A step already in progress can finish after the cutoff.
- If time runs out before the next step, the response `status` is `incomplete` with `incomplete_details.reason: reasoning_deadline_exceeded` (streaming: `response.incomplete`).
- If you return a tool result after the deadline, the API rejects the request with HTTP 400. Setting `"24h"` again in the top-level reasoning settings does not renew it: send the tool result followed by the `configuration_update` item in the same `input` array.

### Continuing across requests

- Repeat the original `reasoning` settings and `tools` (including `clock`) on each continuation.
- Stored response: set `previous_response_id`, send only new input, and repeat any top-level `instructions` you still need.
- Stateless HTTP: set `store: false`, add `reasoning.encrypted_content` to `include` from the first request, wait for each response to finish, and append every `response.output` item (timing items, encrypted reasoning, assistant `phase`, tool calls and results) before the new input.
- WebSocket with `store: false`: the latest ID on the active connection works; after a reconnect or `previous_response_not_found`, omit `previous_response_id` and replay the history.
- Send a current access token in an authenticated remote MCP tool's `authorization` field on every request; the deadline does not extend the token's lifetime.
- Before running a function that changes an external system, check that approval covers the current arguments and record the operation and `call_id` durably; on recovery reuse the saved result, and if no result was saved check the outcome in the external system before retrying.

### Limits and cost

- Not supported with the Conversations API, the `truncation` parameter, or multi-agent.
- Persistent reasoning can increase token usage and cost; compare quality and usage against a fixed reasoning effort.
- SDK minimums stated for the mid-turn steering example: `openai` 7.73.0 (TypeScript), openai-go v4.6.0, openai-java 5.1.0.
- Source: https://developers.openai.com/api/docs/guides/persistent-reasoning (Markdown twin, retrieved 2026-12-23; changelog entry Dec 11, 2026).

## Related

- [reasoning](./reasoning.md)
- [background](./background.md)
- [steering](../structured-streaming/steering.md)
- [conversation-state](./conversation-state.md)
