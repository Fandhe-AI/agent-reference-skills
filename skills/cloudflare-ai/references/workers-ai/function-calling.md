---
source: https://developers.cloudflare.com/workers-ai/features/function-calling/, https://developers.cloudflare.com/workers-ai/features/function-calling/traditional/
---

# Function calling

Define `tools` for a model that supports function calling; the model returns the tool name and arguments, and you execute the function yourself (traditional) or let `@cloudflare/ai-utils` do it (embedded).

## Signature / Usage

Adapted (not in the official docs): the official handler returns the caught `Error` object (not a `Response`) and interpolates the model-provided username into the URL unencoded; this version returns a `Response` and encodes the path segment.

```js
export default {
	async fetch(request, env, ctx) {
		const response = await env.AI.run(
			"@cf/google/gemma-4-26b-a4b-it",
			{
				messages: [{ role: "user", content: "Who is Cloudflare on GitHub?" }],
				tools: [
					{
						type: "function",
						function: {
							name: "getGithubUser",
							description:
								"Provides publicly available information about someone with a GitHub account.",
							parameters: {
								type: "object",
								properties: {
									username: {
										type: "string",
										description: "The handle for the GitHub user account.",
									},
								},
								required: ["username"],
							},
						},
					},
				],
			},
		);

		const selected_tool = response.choices[0].message.tool_calls?.[0];
		if (!selected_tool) {
			return Response.json(response);
		}
		let res;

		if (selected_tool.function.name === "getGithubUser") {
			try {
				const { username } = JSON.parse(selected_tool.function.arguments);
				const url = `https://api.github.com/users/${encodeURIComponent(username)}`;
				res = await fetch(url, {
					headers: {
						// GitHub API requires a User-Agent header
						"User-Agent": "cf-fn-calling-example-app",
					},
				}).then((res) => res.json());
			} catch (error) {
				return new Response(String(error), { status: 500 });
			}
		}

		const finalResponse = await env.AI.run(
			"@cf/google/gemma-4-26b-a4b-it",
			{
				messages: [
					{
						role: "user",
						content: "Who is Cloudflare on GitHub?",
					},
					{
						role: "assistant",
						tool_calls: [selected_tool],
					},
					{
						role: "tool",
						tool_call_id: selected_tool.id,
						content: JSON.stringify(res),
					},
				],
				tools: [
					{
						type: "function",
						function: {
							name: "getGithubUser",
							description:
								"Provides publicly available information about someone with a GitHub account.",
							parameters: {
								type: "object",
								properties: {
									username: {
										type: "string",
										description: "The handle for the GitHub user account.",
									},
								},
								required: ["username"],
							},
						},
					},
				],
			},
		);
		return new Response(JSON.stringify(finalResponse));
	},
};
```

For a `getWeather` tool, `response.choices[0].message.tool_calls` looks like this (`arguments` is a JSON string):

```json
[
	{
		"id": "call_abc123",
		"type": "function",
		"function": {
			"name": "getWeather",
			"arguments": "{\"latitude\":\"51.5074\",\"longitude\":\"-0.1278\"}"
		}
	}
]
```

## Options / Props

Each entry of `tools`:

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| type | `"function"` | — | Tool type. |
| function.name | string | — | Tool name. |
| function.description | string | — | What the tool does. |
| function.parameters | object | — | JSON Schema (`type: "object"`, `properties`, `required`) for the arguments. |

Response field (`response.choices[0].message`):

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| tool_calls | array | — | Each item has `id`, `type` and `function` (`name`, `arguments` as a JSON string). Return the result in a `role: "tool"` message with `tool_call_id`. |

## Notes

- Adapted from the official docs: the example sends a browser-style `User-Agent` string to the GitHub API; an application name (`cf-fn-calling-example-app`) is used here.
- Treat tool arguments as untrusted model output: validate or encode them before using them in URLs or queries.
- Look for models with the function calling property in the model catalog, for example `@cf/google/gemma-4-26b-a4b-it`. Embedded function calling with `@cloudflare/ai-utils` needs a model that returns the top-level `tool_calls` output shape, such as `@cf/ibm-granite/granite-4.0-h-micro`.
- Embedded function calling (execute function code alongside inference) is Workers-only and described separately. A demo app: https://github.com/craigsdennis/lightbulb-moment-tool-calling/blob/main/src/index.ts
- Vercel AI SDK tool calling API: vercel-ai-sdk; OpenAI / Anthropic function-calling formats: openai-api-core / anthropic-api-tools-mcp.
- Source: https://developers.cloudflare.com/workers-ai/features/function-calling/ and https://developers.cloudflare.com/workers-ai/features/function-calling/traditional/ (cloudflare-docs production f49b5fc50, fetched 2026-12-26).

## Related

- [Embedded function calling](./embedded-function-calling.md)
- [Embedded function calling examples](./embedded-function-calling-examples.md)
- [JSON Mode](./json-mode.md)
