---
source: https://developers.cloudflare.com/ai-gateway/features/prompt-caching/
---

# Prompt caching

Lets the model provider reuse the processed start of a prompt so requests that share a long prefix cost less and return faster. Different from response caching (see features-caching.md): the model still generates a new response.

## Signature / Usage

Set `prompt_cache_options.mode` to `implicit` to cache on OpenAI and Anthropic models with one request body (change `model` to switch provider):

```bash
# Run `wrangler whoami` to get your account ID to replace $CLOUDFLARE_ACCOUNT_ID,
# and `wrangler auth token` to get an auth token to replace $CLOUDFLARE_API_TOKEN.
curl -X POST "https://api.cloudflare.com/client/v4/accounts/$CLOUDFLARE_ACCOUNT_ID/ai/v1/chat/completions" \
  --header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
  --header "Content-Type: application/json" \
  --data '{
    "model": "anthropic/claude-sonnet-5",
    "messages": [
      {
        "role": "system",
        "content": "<SYSTEM_PROMPT>"
      },
      {
        "role": "user",
        "content": "What is Cloudflare?"
      }
    ],
    "prompt_cache_options": {
      "mode": "implicit"
    }
  }'
```

Place your own breakpoint (with `mode: explicit` to use only your breakpoints):

```json
{
	"model": "anthropic/claude-sonnet-5",
	"messages": [
		{
			"role": "system",
			"content": [
				{
					"type": "text",
					"text": "<SYSTEM_PROMPT>",
					"prompt_cache_breakpoint": {}
				}
			]
		},
		{
			"role": "user",
			"content": "What is Cloudflare?"
		}
	],
	"prompt_cache_options": {
		"mode": "explicit"
	}
}
```

## Options / Props

OpenAI-format fields that AI Gateway converts to Anthropic `cache_control` breakpoints (OpenAI models receive them unchanged):

| Field | Valid values | Effect on Anthropic models |
|-------|--------------|----------------------------|
| `prompt_cache_options.mode` | `implicit`, `explicit` | `implicit`: AI Gateway adds breakpoints on every request. `explicit`: never adds; only parts with `prompt_cache_breakpoint`. Not set: added only when the request shows reuse |
| `prompt_cache_options.ttl` | `30m`, `12h` | Lifetime of every breakpoint: `30m` = 5 minutes, `12h` = 1 hour. Without a value Anthropic uses 5 minutes |
| `prompt_cache_breakpoint` | Object with optional `ttl` | Breakpoint on the text part or tool that carries it |
| `prompt_cache_key` | String | Signals that later requests reuse the prefix |

Response usage fields:

| Value | Chat Completions | Responses |
|-------|------------------|-----------|
| Tokens read from cache | `usage.prompt_tokens_details.cached_tokens` | `usage.input_tokens_details.cached_tokens` |
| Tokens written to cache | `usage.prompt_tokens_details.cache_write_tokens` | `usage.input_tokens_details.cache_write_tokens` |
| Written with 1-hour lifetime | `usage.prompt_tokens_details.cache_write_1h_tokens` | n/a |

## Notes

- Source: https://developers.cloudflare.com/ai-gateway/features/prompt-caching/ (cloudflare-docs production e254aca, retrieved 2026-12-10).
- The conversion applies to `/ai/v1/chat/completions` and `/ai/v1/responses` of the REST API and to `/compat/chat/completions` of the Unified API. For Anthropic prompt caching with no conversion use `/ai/v1/messages`.
- With no mode, breakpoints are added only if a reuse signal exists: `prompt_cache_key`, a `cf-aig-session-id` or `x-session-affinity` header, a session header from an agent tool (OpenCode, OpenAI Codex, LiteLLM), or an earlier assistant message or tool result.
- Breakpoints AI Gateway adds: end of the system prompt (skipped if empty or if a tool or the system prompt already has one) and end of the prompt (skipped if the last part has one). Anthropic accepts at most four breakpoints per request (extras removed, oldest message first); images, files, and audio cannot carry a breakpoint; 1-hour breakpoints must precede 5-minute ones (a later 1-hour breakpoint is shortened). A longer lifetime costs more to write.
- If any part has an Anthropic `cache_control` marker, those are sent as written and the OpenAI caching fields are ignored; do not mix the two styles. Anthropic does not cache prompts shorter than its per-model minimum (the request still succeeds).
- Workers AI uses automatic prefix caching without breakpoints and ignores the OpenAI fields. Send `x-session-affinity` with a session ID to raise hit rates (`cf-aig-session-id` does not set Workers AI session affinity). Workers AI reports `usage.prompt_tokens_details.cached_tokens`; see prompt-caching.md in references/workers-ai.
- Cache write fields appear only when greater than zero; the input token count includes cache read and write tokens.

## Related

- [features-caching.md](./features-caching.md)
- [features-auto-router.md](./features-auto-router.md)
- [usage-rest-api.md](./usage-rest-api.md)
