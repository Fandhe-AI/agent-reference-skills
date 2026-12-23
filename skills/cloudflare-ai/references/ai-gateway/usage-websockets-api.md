---
source: https://developers.cloudflare.com/ai-gateway/usage/websockets-api/, https://developers.cloudflare.com/ai-gateway/usage/websockets-api/non-realtime-api/, https://developers.cloudflare.com/ai-gateway/usage/websockets-api/realtime-api/
---

# WebSockets API

Persistent WebSocket connections through AI Gateway: a non-realtime API (all providers, including those without native WebSockets) and a realtime API (providers with dedicated WebSocket endpoints).

## Signature / Usage

Adapted (not in the official docs): the official non-realtime snippet is wrapped so `send` happens in an `open` handler (the original in the Universal Endpoint page sends before the socket is open), and the token is read from an environment variable.

Non-realtime (`wss://gateway.ai.cloudflare.com/v1/{account_id}/{gateway_id}`):

`@cf/meta/llama-3.1-8b-instruct` was deprecated on 2026-05-30 and is not in the model catalog (see Notes).

```javascript
import WebSocket from "ws";

const ws = new WebSocket(
	"wss://gateway.ai.cloudflare.com/v1/my-account-id/my-gateway/",
	{
		headers: {
			"cf-aig-authorization": `Bearer ${process.env.AI_GATEWAY_TOKEN}`,
		},
	},
);

ws.on("open", () => {
	ws.send(
		JSON.stringify({
			type: "universal.create",
			request: {
				eventId: "my-request",
				provider: "workers-ai",
				endpoint: "@cf/meta/llama-3.1-8b-instruct",
				headers: {
					Authorization: `Bearer ${process.env.WORKERS_AI_TOKEN}`,
					"Content-Type": "application/json",
				},
				query: {
					prompt: "tell me a joke",
				},
			},
		}),
	);
});

ws.on("message", (message) => {
	console.log(message.toString());
});
```

Realtime (OpenAI):

```javascript
import WebSocket from "ws";

const url =
	"wss://gateway.ai.cloudflare.com/v1/<account_id>/<gateway>/openai?model=gpt-realtime-2.1";
const ws = new WebSocket(url, ["realtime"], {
	headers: {
		"cf-aig-authorization": "Bearer " + process.env.CLOUDFLARE_API_TOKEN,
		Authorization: "Bearer " + process.env.OPENAI_API_KEY,
	},
});

ws.on("message", (message) => {
	const event = JSON.parse(message.toString());
	if (event.type === "session.created") {
		ws.send(
			JSON.stringify({
				type: "response.create",
				response: {
					output_modalities: ["text"],
					instructions: "Tell me a joke",
				},
			}),
		);
	}
	if (event.type === "response.output_text.delta") {
		process.stdout.write(event.delta);
	}
	if (event.type === "response.done") {
		ws.close();
	}
});
```

OpenAI Responses API over WebSockets (long-lived connections that send many `response.create` requests, e.g. agentic coding tools); connect to `wss://gateway.ai.cloudflare.com/v1/<account_id>/<gateway>/openai/responses`. This example uses Unified Billing:

```javascript
import WebSocket from "ws";

const ws = new WebSocket(
	"wss://gateway.ai.cloudflare.com/v1/<account_id>/<gateway>/openai/responses",
	{
		headers: {
			"cf-aig-authorization": "Bearer " + process.env.CLOUDFLARE_API_TOKEN,
			// To use your own OpenAI API key instead of Unified Billing:
			// Authorization: "Bearer " + process.env.OPENAI_API_KEY,
		},
	},
);

ws.on("open", () => {
	ws.send(
		JSON.stringify({
			type: "response.create",
			model: "gpt-5",
			input: [
				{
					type: "message",
					role: "user",
					content: [{ type: "input_text", text: "Tell me a joke" }],
				},
			],
		}),
	);
});

ws.on("message", (message) => {
	const event = JSON.parse(message.toString());
	if (event.type === "response.output_text.delta") {
		process.stdout.write(event.delta);
	}
	if (event.type === "response.completed") {
		ws.close();
	}
});
```

Realtime (ElevenLabs, browser-style subprotocol auth):

```javascript
const ws = new WebSocket(
	"wss://gateway.ai.cloudflare.com/v1/<account_id>/<gateway>/elevenlabs?agent_id=<elevenlabs_agent_id>",
	[
		"xi-api-key.<elevenlabs_api_key>",
		"cf-aig-authorization.<cloudflare_token>",
	],
);
```

## Options / Props

### Message types (non-realtime)

| `type` | Direction | Description |
|--------|-----------|-------------|
| universal.create | client to gateway | Request: `eventId`, `provider`, `endpoint`, `headers`, `query` |
| universal.created | gateway to client | Result with `metadata` (`cacheStatus`, `eventId`, `logId`, `step`, `contentType`) and `response` |
| universal.stream | gateway to client | Streaming chunk; metadata carries only `eventId` |
| universal.done | gateway to client | End of stream; repeats full metadata |

### Realtime providers

| Provider | Notes |
|----------|-------|
| OpenAI | `/openai?model=...` with the `realtime` subprotocol; Responses API over WebSockets at `/openai/responses` |
| Google AI Studio | `/google`; setup message with `model` and `generationConfig` |
| Cartesia | `/cartesia?cartesia_version=2024-06-10` |
| ElevenLabs | `/elevenlabs?agent_id=...` |
| Fal AI | `/fal/fal-ai/<model>` (HTTP over WebSocket) |
| Deepgram (Workers AI) | `/workers-ai?model=@cf/deepgram/nova-3` (STT), also `@cf/deepgram/flux`; TTS models |

## Notes

- Authentication: a Cloudflare API token with the AI Gateway Run permission. New gateways require authentication; for an existing gateway with authentication off, turn it on. Use headers in non-browser environments; browsers use the `sec-websocket-protocol` subprotocol list (`cf-aig-authorization.<token>`, `xi-api-key.<key>`, `fal-api-key.<key>`).
- Do not put provider API keys in the URL query string. The official Google AI Studio and Cartesia examples append `?api_key=<...>` to the URL; URLs are commonly logged. Store those keys with BYOK instead (then only `cf-aig-authorization` is required) or use a header/subprotocol where the provider accepts it.
- Provider keys can be configured with BYOK on the gateway; the `cf-aig-authorization` header is still required.
- Non-realtime streaming: an initial `universal.created` (content type `text/event-stream`), then `universal.stream` chunks, then `universal.done`. `eventId` lets you correlate responses on a persistent connection.
- Corrected from the official docs: in the non-realtime snippets, sends happen after the socket opens; the official snippets call `ws.send` immediately after construction. The OpenAI realtime example (updated 2026-12) now waits for `session.created` and passes the `realtime` subprotocol; wait for `session.created` before sending (AI Gateway opens the upstream connection after yours opens, so earlier messages fail).
- OpenAI Responses over WebSockets: `/ai/v1/responses` on `api.cloudflare.com` does not accept WebSocket connections; use `gateway.ai.cloudflare.com` or a custom domain. Supports Unified Billing and standard credential precedence; send your own key in `Authorization`, or in the `openai-insecure-api-key.<openai_api_key>` subprotocol from a browser. A stored BYOK key must use the `default` alias (no `cf-aig-byok-alias` over WebSockets).
- Auto Router does not support the WebSockets API.
- Provider realtime protocols (OpenAI Realtime, Gemini Live) belong to openai-realtime-audio and google-gemini-api.
- `@cf/meta/llama-3.1-8b-instruct` is kept as the official docs publish it, but it was deprecated on 2026-05-30 and is not in the model catalog (pin 41582ade); use a listed model instead. Of the replacements the announcement recommends, `@cf/zai-org/glm-4.7-flash` and `@cf/google/gemma-4-26b-a4b-it` are still listed. Those two return an OpenAI-style `choices` array; `@cf/meta/llama-3.3-70b-instruct-fp8-fast`, also in the catalog, returns a `response` field like the retired model (response shapes: model schemas in the [catalog](https://developers.cloudflare.com/workers-ai/models/), pin 41582ade). Source: https://developers.cloudflare.com/changelog/post/2026-05-08-planned-model-deprecations/ (fetched 2026-12-24).

## Related

- [usage-universal-endpoint.md](./usage-universal-endpoint.md)
- [configuration-bring-your-own-keys.md](./configuration-bring-your-own-keys.md)
- [configuration-authentication.md](./configuration-authentication.md)
