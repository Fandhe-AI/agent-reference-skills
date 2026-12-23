# getting-started

| Name | Description | Path |
| --- | --- | --- |
| Client setup | Point the OpenAI SDK at the Meta Model API base URL and pass the key explicitly. | [client-setup.md](./client-setup.md) |
| Models seen in the cookbook | Model IDs from three cookbook READMEs; this is neither every ID in the cookbook nor the list of models the API serves. | [models-seen.md](./models-seen.md) |
| OpenAI compatibility | Where Model API differs from OpenAI Chat Completions, as far as the recipes state it. | [openai-compatibility.md](./openai-compatibility.md) |
| Errors and retry | Errors use an OpenAI-style envelope `{"error": {"message", "type", "param", "code"}}`; retry only the transient classes. | [errors-and-retry.md](./errors-and-retry.md) |
| Rate limit headers | Every response carries the current rate limit budget in `x-ratelimit-*` headers. | [rate-limit-headers.md](./rate-limit-headers.md) |
| OpenCode provider | `opencode.json` that registers the Meta Model API as an OpenAI-compatible provider in OpenCode. | [opencode-provider.md](./opencode-provider.md) |
| List models | Check that a key works and which models it can use with `client.models.list()`. | [list-models.md](./list-models.md) |
