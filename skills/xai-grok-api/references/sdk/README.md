# sdk

| Name | Description | Path |
| --- | --- | --- |
| TypeScript SDK overview | `@grok/sdk` requirements, installation and quick start; a typed ESM client with no runtime dependencies. | [overview.md](./overview.md) |
| Client configuration | Options accepted by the `Grok` constructor; all are optional. | [client-configuration.md](./client-configuration.md) |
| Retries, timeouts, cancellation, pagination | Default timeouts and retry limits on the client, per-request overrides, and auto-fetching of subsequent pages. | [retries-timeouts-pagination.md](./retries-timeouts-pagination.md) |
| Errors and debugging | SDK errors extend `APIError`; status-specific subclasses are exported for common failures. | [errors-and-debugging.md](./errors-and-debugging.md) |
| Streaming responses | Set `stream: true` to receive output as the model generates it. | [streaming.md](./streaming.md) |
| Multi-turn conversations and compaction | Carry model output, including encrypted reasoning, into the next turn with `response.toInput()`. | [multi-turn-conversations.md](./multi-turn-conversations.md) |
| Image input | Pass a public image URL with text via an `input_image` part, or a `Blob` / `File` for local images. | [image-input.md](./image-input.md) |
| Working with responses | Helpers and typed output items exposed on every completed `ModelResponse`. | [working-with-responses.md](./working-with-responses.md) |
| Response storage and priority processing | Default `store: false` on `responses.create()`; `store: true` to retrieve, continue or delete by ID; `service_tier` selects priority processing. | [response-storage.md](./response-storage.md) |
| Structured outputs | Pass a JSON Schema in `text.format` and call `response.toJson()` to parse the completed output. | [structured-outputs.md](./structured-outputs.md) |
| Streaming structured output | With a JSON Schema in `text.format`, the `json` event delivers the parsed value so far as deltas arrive. | [streaming-structured-output.md](./streaming-structured-output.md) |
| Function calling and tool call loop | Describe custom functions with JSON Schema, run them in your application, and send results back to the model. | [function-calling.md](./function-calling.md) |
| Shell tool | The model generates shell commands and your application executes them. | [shell-tool.md](./shell-tool.md) |
| Built-in tools (web search, X search, code execution, collections) | Server-side built-in tools created with typed helpers from `@grok/sdk/tools`. | [built-in-tools.md](./built-in-tools.md) |
| Remote MCP tool | Connect the model to a remote MCP server that is called during generation. | [remote-mcp-tool.md](./remote-mcp-tool.md) |
| Image generation tool | Use `imageGeneration()` to let the model create or edit images as part of a response. | [image-generation-tool.md](./image-generation-tool.md) |
| Image generation | Generate images from text prompts with `client.images.generate()`. | [image-generation.md](./image-generation.md) |
| Image editing | Pass a source image with your prompt to `client.images.edit()`. | [image-editing.md](./image-editing.md) |
| Video generation | Asynchronous generation: `client.videos.generate()` starts the job and `client.videos.wait()` polls until completion. | [video-generation.md](./video-generation.md) |
| Files | Upload a document, image or video once with `client.files.upload()` and reference it by ID. | [files.md](./files.md) |
| Batch API | Process large request volumes asynchronously at reduced cost using `client.batches`; most complete within 24 hours. | [batch-api.md](./batch-api.md) |
| Text to speech | Synthesize speech with `client.voice.speak()`, returning MP3 unless `output_format` specifies another codec. | [text-to-speech.md](./text-to-speech.md) |
| Speech to text | Transcribe audio with `client.voice.transcribe()` from a `Blob`, `File`, or URL. | [speech-to-text.md](./speech-to-text.md) |
| Custom voices | Clone a voice from a reference clip of up to 120 seconds with `client.voice.custom.create()`. | [custom-voices.md](./custom-voices.md) |
| Realtime client secrets | Short-lived ephemeral client secrets minted on your server for browser-based realtime voice sessions. | [realtime-client-secrets.md](./realtime-client-secrets.md) |
| Tokenization | Encode text with a model's tokenizer via `client.tokenizer.encode()` to inspect token counts and splits. | [tokenization.md](./tokenization.md) |
| Models | Pass model IDs as strings and query the model catalogs. | [models.md](./models.md) |
| Account | Inspect the active API key's name, permissions and status with `client.account.apiKey()`. | [account.md](./account.md) |
