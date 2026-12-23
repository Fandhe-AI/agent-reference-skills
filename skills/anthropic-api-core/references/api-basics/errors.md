<!-- source: https://platform.claude.com/docs/en/api/errors / last verified: 2026-12-23 -->

# Claude API errors

HTTP status codes, error response shape, request IDs, and typed SDK exceptions returned by the Claude API.

## Signature / Usage

```json
{
  "type": "error",
  "error": { "type": "not_found_error", "message": "The requested resource could not be found." },
  "request_id": "req_011CSHoEeqs5C35K2UUqR7Fy"
}
```

## Options / Props

| Status | Error type | Meaning |
|---|---|---|
| 400 | `invalid_request_error` | Malformed/invalid request (also used for other unlisted 4XX) |
| 401 | `authentication_error` | API key issue (malformed, revoked, expired) or AWS SigV4 problem on Claude Platform on AWS |
| 402 | `billing_error` | Billing/payment issue |
| 403 | `permission_error` | API key lacks permission for the resource |
| 404 | `not_found_error` | Resource not found |
| 409 | `conflict_error` | Concurrent modification or uniqueness conflict |
| 413 | `request_too_large` | Exceeds max request size |
| 429 | `rate_limit_error` | Rate limit hit |
| 500 | `api_error` | Internal error; retry with exponential backoff |
| 504 | `timeout_error` | Request timed out; consider streaming |
| 529 | `overloaded_error` | API temporarily overloaded |

## Notes

- SDKs auto-retry transient failures (connection errors, rate limits, 5xx) twice by default with exponential backoff, honoring `retry-after`; configurable per client.
- SDKs raise typed exceptions per language (e.g. `anthropic.NotFoundError` in Python, `Anthropic::Errors::NotFoundError` in Ruby, `com.anthropic.errors.NotFoundException` in Java, a single `*anthropic.Error` in Go) — catch these instead of string-matching, most-specific first.
- Every response has a `request-id` header, mirrored as `request_id` in error bodies; include it when contacting support. On Claude Platform on AWS, responses also carry `x-amzn-requestid` (primary for CloudTrail).
- Mid-stream SSE errors after a 200 response don't follow these standard mechanisms — see streaming error events.
- For requests over ~10 minutes, use the streaming Messages API or Message Batches API rather than a large non-streaming `max_tokens`, since idle connections may be dropped; SDKs validate this and set TCP keep-alive.
- Common validation errors: assistant-message prefill unsupported on Claude 4.6+/Mythos models; edited/reordered `thinking`/`redacted_thinking` blocks in the latest assistant message are rejected; `thinking.type.enabled` unsupported on Claude 4.7+ (use `adaptive` + `output_config.effort`); `thinking.type.adaptive` unsupported on Claude 4.5 and earlier (use `enabled` + `budget_tokens`); `thinking.type.disabled` rejected on models with thinking always on, including Claude Opus 5.6 and Claude Sonnet 5.6 (omit the field and lower effort); Claude Sonnet 5.5 also rejects `disabled` but accepts `between_tools`, which only that model accepts.
- Forced tool use (`tool_choice` `any` / `tool`) returns 400 on Fable 5.2 / 5.1, Mythos 5.2 / 5.1, Opus 5.6 / 5.5, and Sonnet 5.6 / 5.5, including on token counting; use `auto` / `none`, strict tool use, or structured outputs.
- Data retention required: calling a model that requires 30-day retention under an arrangement that doesn't cover it returns 400 `invalid_request_error` (404 `not_found_error` for Claude Mythos models).
- A `schema_enforcement_failed` response has a 200 status (see messages/handling-stop-reasons.md). On any model, 429 can carry `schema_compilation_rate_limit_exceeded` (529 on Google Cloud Google managed and Amazon Bedrock). On models later than Claude 5.5, 529 can also mean the JSON output schema can't be compiled right now. Retry later.
- With Resumable Messages (beta) enabled, a request that reaches the server timeout ends in a 200 with `stop_reason: "server_timeout"` instead of `timeout_error`.
- Thinking block no longer matches the conversation: on models with preserved thinking (Fable 5.2 / 5.1, Mythos 5.2 / 5.1, Opus 5.6 / 5.5, Sonnet 5.6 / 5.5, Haiku 5.5), a replayed thinking block is accepted only while the `system` prompt, `tools`, and preceding messages are unchanged. With `thinking.block_binding.prefix_mismatch_behavior` unset, a replayed block whose earlier history changed returns 400 `invalid_request_error` on Fable 5.2, Mythos 5.2, Mythos 5.1, Opus 5.6, and Sonnet 5.6, and can return it on Fable 5.1, Opus 5.5, Sonnet 5.5, and Haiku 5.5 (otherwise the block reaches the model and is billed; see thinking/preserved-thinking.md). `"error"` always returns the 400; with `"drop_block"` the block is dropped and the request succeeds. Message: `messages.{i}.content.{j}: Invalid `signature` in `thinking` block. The block is bound to a different conversation. Remove the block, or set `thinking.block_binding.prefix_mismatch_behavior` to "drop_block".` Without the `thinking-binding-controls-2026-08-01` beta header the message also names that header. Keep history append-only, or use `"drop_block"`. A block from a model the target model can't read is dropped, not rejected.
- Sending `thinking.block_binding` without the `thinking-binding-controls-2026-08-01` beta header returns 400 `invalid_request_error` whose message ends in `block_binding: Extra inputs are not permitted`. Add the header or remove the field.
- Error codes (2026-11-04): some errors also carry a code in `error.details.error_code`; one `type` can cover several causes. Example: hitting your monthly spend cap returns 429 `rate_limit_error` with `"details": { "error_code": "enforced_spend_limit_reached" }` on the Messages API (Managed Agents and other APIs omit the code). A spend-cap 429 keeps failing until access resumes, so limit retries after a 429. The set of codes can grow: if an error has no code or an unknown one, handle it by `type` / HTTP status. Full list: `ErrorDetails` in the API reference.
- SDK error types (latest SDK versions): each error code has its own class (in Go, a constant), a subclass of the status-class. Python: `anthropic.EnforcedSpendLimitReachedError` (subclass of `RateLimitError`); statuses map to `BadRequestError` (400), `AuthenticationError` (401), `PermissionDeniedError` (403), `NotFoundError` (404), `ConflictError` (409), `ContentTooLargeError` (413), `UnprocessableEntityError` (422), `RateLimitError` (429), `GatewayTimeoutError` (504), `OverloadedError` (529), `InternalServerError` (every 5xx), `APIStatusError` (every error response and stream error events), `APITimeoutError`, `APIConnectionError`; catch the narrower class first. For a status without a row (e.g. 402) catch `APIStatusError` and compare `status_code`. Other languages: see the official "SDK error types" tabs.
### TLS handshake errors

- The certificates for `api.anthropic.com`, `platform.claude.com`, and `claude.ai` are changing to P-384 keys (announced 2026-12-18). Most clients need no changes.
- Check that your client or proxy supports P-384: request `https://code.claude.com/docs` with the same client, proxy, and TLS settings. If the handshake fails (e.g. `wrong curve`), enable TLS 1.3 (recommended) or the P-384 curve (`secp384r1`); keep existing TLS versions and curves enabled. The Claude API will require TLS 1.3 in the future.
- Remove any leaf or intermediate certificate pins.
- Source: https://platform.claude.com/docs/en/api/errors, https://platform.claude.com/docs/en/api/handle-errors, https://platform.claude.com/docs/en/release-notes/overview (retrieved 2026-12-23)

## Related

- [beta-headers](./beta-headers.md)
- [rate-limits](./rate-limits.md)
- [versioning](./versioning.md)
