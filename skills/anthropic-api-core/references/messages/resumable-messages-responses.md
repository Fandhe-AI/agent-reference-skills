<!-- source: https://platform.claude.com/docs/en/build-with-claude/resumption-responses / last verified: 2026-12-23 -->

# Resumable Messages responses and streams (beta)

Response fields, stream events, tools / threads / batches rules, refusals, and errors for requests that enable Resumable Messages.

## Signature / Usage

The paused stream ends with these events (the token is in `message_delta`):

```sse
event: content_block_delta
data: {"type": "content_block_delta", "index": 1, "replayed": false, "delta": {"type": "text_delta", "text": "An ind"}}

event: content_block_stop
data: {"type": "content_block_stop", "index": 1, "incomplete": true}

event: message_delta
data: {"type": "message_delta", "delta": {"stop_reason": "max_tokens", "stop_sequence": null, "stop_details": {"type": "max_tokens", "resumption": {"type": "available", "token": "Er0BCkYIBxgC..."}}}, "usage": {"output_tokens": 32768}}

event: message_stop
data: {"type": "message_stop"}
```

The stream of the resuming request sends the incomplete block again from its start:

```sse
event: content_block_start
data: {"type": "content_block_start", "index": 0, "content_block": {"type": "text", "text": ""}}

event: content_block_delta
data: {"type": "content_block_delta", "index": 0, "replayed": true, "delta": {"type": "text_delta", "text": "An ind"}}

event: content_block_delta
data: {"type": "content_block_delta", "index": 0, "replayed": false, "delta": {"type": "text_delta", "text": "ex speeds up"}}
```

## Options / Props

| Field / event | Meaning |
|---|---|
| `content` | Complete blocks (empty when no block completed) |
| `incomplete_content` | The incomplete block from its start; item type `incomplete_text`, `incomplete_thinking`, `incomplete_connector_text`, `incomplete_tool_use`, `incomplete_server_tool_use`, `incomplete_mcp_tool_use` (new types can be added). Information only |
| `stop_details.resumption` | `available` (with `token`), `unavailable`, or at a refusal `available_on_other_model`. Check for `available` |
| `incomplete` on `content_block_stop` | `true`: leave that block out of `content` |
| `replayed` on `content_block_delta` | `true`: the paused response already returned this output; skip it in the display if already shown |

| `stop_reason` without an `available` token | Handling |
|---|---|
| `end_turn` and similar | The turn ends |
| `tool_use` | Run the calls from every response of the turn (except skipped calls), then send one `tool_result` each; leave the token out |
| `refusal` | Don't run the response's tool calls; see "Refusals" below |
| `schema_enforcement_failed` | Discard the response; don't run its tool calls |
| `model_context_window_exceeded`, or `max_tokens` / `server_timeout` / `pause_turn` with `unavailable` | Continue without a token |

## Notes

- Each response starts at `index` 0; build each response's blocks separately, from every delta.
- A turn can pause inside a tool call. Don't parse or run an incomplete call.

### Tools, threads, batches

- While the turn pauses, send each complete `tool_use` block back without a `tool_result`.
- A `pause_turn` response is resumed with its token; the API runs server tool calls that have no result. Send the latest `container` ID on each resuming request.
- Without automatic resuming, a tool runner stops at `max_tokens` or the server timeout. Automatic resuming doesn't apply to token counting, the Message Batches API, or requests that set `thread` without the thread helper, and doesn't work with the fallback middleware.
- On a message thread, send both `message-threads-2026-08-12` and `resumption-2026-10-08` on every request; resume with a continue request with empty `messages` and the token, without `system` / `tools`.
- Not available in Message Batches: a batch request that enables it runs without it; one that sends a token fails with `resumption_token_unusable`.

### Refusals

- `available_on_other_model`: resend within 5 minutes with `resumption.token`, a model that a fallback credit retry allows, and no `fallbacks`. If `messages` ends in all complete blocks of the turn, the other model takes over (the response opens with a `fallback` block); otherwise it starts again.
- The type is always `unavailable` when Claude refuses a request that resumes a turn paused at `max_tokens` or the server timeout.
- With server-side fallback: keep `model` and `fallbacks` the same to resume; a resuming request doesn't fall back. The API skips tool calls with no result that come before a `fallback` block — don't run them.

### Errors

| `error.details.error_code` (400) | Cause |
|---|---|
| `resumption_request_changed` | A field, beta header, user profile, or block differs from what the token allows, or `max_tokens` is too low |
| `resumption_token_invalid` | Malformed, or not issued by Anthropic |
| `resumption_token_unusable` | Expired, outside the token's scope, or unusable |
| `resumption_token_required` | No token although `messages` ends in a server tool call/result or incomplete `thinking` block (or thread continue with empty `messages`); or a fallback credit token sent with no resumption token |

- A resuming request that fails with 429, 5xx, a stream `error` event, or 529 `resumption_token_check_unavailable` can be sent again with the same token (retries that are served are billed).
- With no usable token: retry an earlier resuming request, start again, or ask Claude to continue with a new `user` message after the complete blocks. Before that message: (1) put a `tool_result` for each `tool_use` block at the start of the `user` message, apart from skipped calls (after a refusal, send error results and don't run the calls); (2) remove each `server_tool_use` / `mcp_tool_use` block that has no result and isn't skipped; (3) remove each `connector_text` block that no tool call or `fallback` block follows; (4) to let Claude see the incomplete text, copy it into a `text` block at the end of the `assistant` message.
- Source: https://platform.claude.com/docs/en/build-with-claude/resumption-responses (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/build-with-claude/resumption-special-cases (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/build-with-claude/resumption-refusals (retrieved 2026-12-23)
- Source: https://platform.claude.com/docs/en/build-with-claude/resumption-troubleshooting (retrieved 2026-12-23)

## Related

- [Resumable Messages](./resumable-messages.md)
- [Refusals and fallback](./refusals-and-fallback.md)
- [Message threads](./message-threads.md)
