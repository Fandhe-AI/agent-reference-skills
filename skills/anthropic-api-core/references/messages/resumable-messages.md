<!-- source: https://platform.claude.com/docs/en/build-with-claude/resumption / last verified: 2026-12-23 -->

# Resumable Messages (beta)

Let one assistant turn span several requests. A response that stops at `max_tokens`, at the server timeout, or with `pause_turn` can return a resumption token; send the complete blocks back with the token and Claude continues from where it stopped. Beta header: `resumption-2026-10-08`.

## Signature / Usage

Resume automatically with the SDK middleware:

```python
from anthropic import Anthropic, BetaAutoResumeMiddleware

client = Anthropic(middleware=[BetaAutoResumeMiddleware(max_resumes=3)])

with client.beta.messages.stream(
    model="claude-opus-5-6",
    max_tokens=32768,
    messages=[{"role": "user", "content": "Write a 30,000-word guide to SQL indexes."}],
) as stream:
    response = stream.get_final_message()

print(response.stop_details)
```

Send the first request yourself (stream it; the token is in the `message_delta` event):

```bash
# The API returns the stream events. The token is in the message_delta event.
curl https://api.anthropic.com/v1/messages \
  -H "Authorization: Bearer $(ant auth print-credentials --access-token)" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: resumption-2026-10-08" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-opus-5-6",
    "max_tokens": 32768,
    "stream": true,
    "messages": [
      {"role": "user", "content": "Write a 30,000-word guide to SQL indexes."}
    ],
    "resumption": {"type": "enabled"}
  }'
```

Send the token back:

```python
from anthropic.types.beta import BetaMessageParam

client = anthropic.Anthropic()

messages: list[BetaMessageParam] = [
    {"role": "user", "content": "Write a 30,000-word guide to SQL indexes."}
]

with client.beta.messages.stream(
    model="claude-opus-5-6",
    max_tokens=32768,
    messages=messages,
    resumption={"type": "enabled"},
    betas=["resumption-2026-10-08"],
) as stream:
    paused = stream.get_final_message()

resumption = None
if details := paused.stop_details:
    match details.type:
        case "max_tokens" | "server_timeout" | "pause_turn":
            resumption = details.resumption

if resumption and resumption.type == "available":
    # Add the complete blocks, if any
    if paused.content:
        messages.append({"role": "assistant", "content": paused.content})

    # Send the same request with the token
    with client.beta.messages.stream(
        model="claude-opus-5-6",
        max_tokens=32768,
        messages=messages,
        resumption={"type": "enabled", "token": resumption.token},
        betas=["resumption-2026-10-08"],
    ) as stream:
        resumed = stream.get_final_message()
    print(resumed.stop_details)
```

## Options / Props

| Item | Value |
|---|---|
| Enable | `anthropic-beta: resumption-2026-10-08` and top-level `"resumption": {"type": "enabled"}` (no token on the first request) |
| Resume | `resumption.token` = token of the paused response; put its `content` in one trailing `assistant` message (same message for every response of the turn) |
| Fields that can change | `max_tokens`, `stream`, `server_timeout_minutes`, `service_tier`, `thread`, `cache_control` (except the top-level value on a thread continue request), `thinking.block_binding`, `mcp_servers` authorization tokens. Keep everything else, including beta headers and JSON key order in `tools` / `output_config`, the same |
| Token lifetime | 24 hours; an `available_on_other_model` token expires after 5 minutes |
| Token scope | Only the organization and workspace that received it (`available_on_other_model` is also bound to the platform) |
| `server_timeout_minutes` | Integer 15 to 60 (default 60 minutes); needs the beta header. The stop is `stop_reason: "server_timeout"` |

## Notes

- Do not send `incomplete_content` items back in `messages`; the API replays incomplete blocks when you resume.
- A turn can take several resuming requests. Set your own limit for the turn: each request is billed, retries included.
- On the Claude API, Claude Opus 4.8 and Claude 5 and later models support it; earlier models accept the request but can pause only directly after a server tool call or result.

### Stops with no token

`stop_details.resumption` is `unavailable`, and these requests can pause only directly after a server tool call or result: requests to a model that can't continue an incomplete block, requests with a strict tool or an output format, and some requests with `stop_sequences`. A compaction request never gets a token; a short response might not get one.

### Cloud platforms

| Platform | Differences |
|---|---|
| Amazon Bedrock (`bedrock-mantle` / `bedrock-runtime`) | AWS account takes the place of organization and workspace in the token scope; `bedrock-runtime` supports InvokeModel only (not Converse); no token in batch inference; message threads not available; not available in AWS GovCloud |
| Claude Models on Google Cloud (Anthropic managed) | A request can end after 30 minutes with no token; set `server_timeout_minutes` to 15–29 |
| Claude Models on Google Cloud (Google managed) | Use streaming for every request; put `resumption` after `messages`; Google Cloud project is the token scope; no token in batch prediction; message threads not available |

### Billing

- Each request of the turn is billed. On a resuming request the earlier output the model sees is billed as input; no output counts toward `output_tokens` twice (except text another model starts again after a refusal).
- A 5-minute prompt cache can expire during a long response; earlier output can trigger long context pricing.
- Resumable Messages are eligible for zero data retention; a model's own data retention requirements still apply.
- Source: https://platform.claude.com/docs/en/build-with-claude/resumption (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/build-with-claude/resumption-requests (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/build-with-claude/resumption-pricing (retrieved 2026-12-23)

## Related

- [Resumable Messages responses and streams](./resumable-messages-responses.md)
- [Handling stop reasons](./handling-stop-reasons.md)
- [Streaming](./streaming.md)
