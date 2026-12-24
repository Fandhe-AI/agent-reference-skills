---
source: https://developers.cloudflare.com/ai-gateway/observability/custom-metadata/
---

# Custom metadata

Tag requests with user IDs, team names, or other identifiers via the `cf-aig-metadata` header (or the binding `metadata` option) for log search and filtering.

## Signature / Usage

```bash
# Run `wrangler whoami` to get your account ID to replace $CLOUDFLARE_ACCOUNT_ID,
# and `wrangler auth token` to get an auth token to replace $CLOUDFLARE_API_TOKEN.
curl -X POST "https://api.cloudflare.com/client/v4/accounts/$CLOUDFLARE_ACCOUNT_ID/ai/v1/chat/completions" \
  --header "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
  --header "Content-Type: application/json" \
  --header 'cf-aig-metadata: {"team": "AI", "user": 12345, "test":true}' \
  --data '{"model": "openai/gpt-4.1", "messages": [{"role": "user", "content": "What should I eat for lunch?"}]}'
```

Adapted (not in the official docs): the official Worker examples return `new Response(aiResp)` / `new Response(e)`, which is not a valid body for an object or error; JSON responses and a generic error response are used instead.

OpenAI SDK in a Worker:

```js
import OpenAI from "openai";

export default {
	async fetch(request, env, ctx) {
		const openai = new OpenAI({
			apiKey: env.CLOUDFLARE_API_TOKEN,
			baseURL: `https://api.cloudflare.com/client/v4/accounts/${env.CLOUDFLARE_ACCOUNT_ID}/ai/v1`,
		});

		try {
			const chatCompletion = await openai.chat.completions.create(
				{
					model: "openai/gpt-4.1",
					messages: [{ role: "user", content: "What should I eat for lunch?" }],
					max_tokens: 50,
				},
				{
					headers: {
						"cf-aig-metadata": JSON.stringify({
							user: "JaneDoe",
							team: 12345,
							test: true,
						}),
					},
				},
			);

			const response = chatCompletion.choices[0].message;
			return Response.json(response);
		} catch (e) {
			console.log(e);
			return new Response("AI request failed", { status: 500 });
		}
	},
};
```

AI binding:

`@cf/mistral/mistral-7b-instruct-v0.1` was deprecated on 2026-05-30 and is not in the model catalog (see Notes).

```javascript
export default {
	async fetch(request, env, ctx) {
		const aiResp = await env.AI.run(
			"@cf/mistral/mistral-7b-instruct-v0.1",
			{ prompt: "What should I eat for lunch?" },
			{
				gateway: {
					id: "gateway_id",
					metadata: { team: "AI", user: 12345, test: true },
				},
			},
		);

		return Response.json(aiResp);
	},
};
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| cf-aig-metadata | JSON object header | — | Up to 10 entries and 12,288 bytes (UTF-8 JSON); values may be string, number, or boolean (no objects) |
| gateway.metadata | object (binding option) | — | Same entries via `env.AI.run()` |
| cf.user_id | reserved key | — | Added by Cloudflare for Access-authenticated requests (Access JWT `sub`) |

## Notes

- Corrected from the official docs: returned `Response.json(...)` rather than passing an object/error to `new Response`.
- Up to 10 custom entries per request with a combined size of up to 12,288 bytes (12 KB, measured as UTF-8 encoded JSON) are saved; with more than 10 entries the first 10 are saved and the rest ignored. Metadata AI Gateway adds (such as `cf.user_id`) counts toward neither limit.
- Keys starting with `cf.` are reserved; AI Gateway removes customer-supplied `cf.*` keys. `cf.user_id` is saved whenever a valid Access user ID exists, on top of your custom entries and without replacing any. Service-token requests get no `cf.user_id`.
- Treat metadata sent from clients as untrusted when using it for authorization or budgets; set identifiers server-side.
- Metadata shows in logs, can drive policies (see features-policies.md), spend limits, dynamic route conditions, and OpenTelemetry span attributes.
- `@cf/mistral/mistral-7b-instruct-v0.1` is kept as the official docs publish it, but it was deprecated on 2026-05-30 and is not in the model catalog (pin 41582ade); use a listed model instead. Of the replacements the announcement recommends, `@cf/zai-org/glm-4.7-flash` and `@cf/google/gemma-4-26b-a4b-it` are still listed. Those two return an OpenAI-style `choices` array; `@cf/meta/llama-3.3-70b-instruct-fp8-fast`, also in the catalog, returns a `response` field like the retired model (response shapes: model schemas in the [catalog](https://developers.cloudflare.com/workers-ai/models/), pin 41582ade). Source: https://developers.cloudflare.com/changelog/post/2026-05-08-planned-model-deprecations/ (fetched 2026-12-24).

## Related

- [features-spend-limits.md](./features-spend-limits.md)
- [features-dynamic-routing.md](./features-dynamic-routing.md)
- [observability-otel-integration.md](./observability-otel-integration.md)
- [configuration-cloudflare-access.md](./configuration-cloudflare-access.md)
