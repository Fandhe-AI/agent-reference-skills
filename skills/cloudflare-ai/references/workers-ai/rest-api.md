---
source: https://developers.cloudflare.com/workers-ai/get-started/rest-api/
---

# REST API

Run Workers AI models over HTTP with the Execute AI model endpoint, authenticated by an API token.

## Signature / Usage

```bash
curl https://api.cloudflare.com/client/v4/accounts/{ACCOUNT_ID}/ai/run/@cf/google/gemma-4-26b-a4b-it \
  -H 'Authorization: Bearer {API_TOKEN}' \
  -d '{ "prompt": "Where did the phrase Hello World come from" }'
```

Response shape:

```json
{
	"result": {
		"id": "<generated id>",
		"object": "chat.completion",
		"created": 0,
		"model": "@cf/google/gemma-4-26b-a4b-it",
		"choices": [
			{
				"index": 0,
				"message": {
					"role": "assistant",
					"content": "Hello, World first appeared in 1974 at Bell Labs when Brian Kernighan included it in the C programming language example. It became widely used as a basic test program due to simplicity and clarity. It represents an inviting greeting from a program to the world.",
					"refusal": null
				},
				"finish_reason": "stop",
				"logprobs": null
			}
		]
	},
	"success": true,
	"errors": [],
	"messages": []
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| ACCOUNT_ID | string | — | Account ID, copied from the Workers AI dashboard page (**Use REST API**). |
| API_TOKEN | string | — | Workers AI API token. A custom token needs `Workers AI - Read` and `Workers AI - Edit`. |
| model | string | — | Model path segment after `/ai/run/`. Any model in the catalog can be used. |

## Notes

- Get the token: dashboard Workers AI page, **Use REST API**, **Create a Workers AI API Token**, copy it and save it (it is shown on your profile afterwards).
- Reference for the endpoint: https://developers.cloudflare.com/api/resources/ai/methods/run/
- Embedded function calling is not supported over the REST API; it needs Workers.
- Treat the API token as a secret: do not commit it; prefer an environment variable over typing it inline in shell history.
- OpenAI-compatible paths (`/ai/v1/...`) are on a separate page.
- `cf` CLI: after `cf auth login`, `cf ai run @cf/google/gemma-4-26b-a4b-it --body '{ "prompt": "Where did the phrase Hello World come from" }'`; `cf ai models list` browses models and `cf ai run <MODEL> --help` shows a model's input flags. The API token needs `Workers AI - Read` and `Workers AI - Edit`. Source: https://developers.cloudflare.com/workers-ai/get-started/rest-api/ (cloudflare-docs production f49b5fc50, retrieved 2026-12-26).

## Related

- [Binding and env.AI.run()](./bindings-and-run.md)
- [OpenAI compatibility](./openai-compatibility.md)
- [Batch API](./batch-api.md)
- [Markdown conversion REST API](./markdown-conversion-rest-api.md)
