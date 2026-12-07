# sdk

| Name | Description | Path |
| --- | --- | --- |
| Client configuration | Options accepted by the `Grok` constructor; all are optional. | [client-configuration.md](./client-configuration.md) |
| Errors and debugging | SDK errors extend `APIError`; status-specific subclasses are exported for common failures. | [errors-and-debugging.md](./errors-and-debugging.md) |
| Built-in tools (web search, X search, code execution, collections) | Server-side built-in tools created with typed helpers from `@grok/sdk/tools`. | [built-in-tools.md](./built-in-tools.md) |
| Batch API | Process large request volumes asynchronously at reduced cost using `client.batches`; most complete within 24 hours. | [batch-api.md](./batch-api.md) |
| Custom voices | Clone a voice from a reference clip of up to 120 seconds with `client.voice.custom.create()`. | [custom-voices.md](./custom-voices.md) |
| Account | Inspect the active API key's name, permissions and status with `client.account.apiKey()`. | [account.md](./account.md) |
