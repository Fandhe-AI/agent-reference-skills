# text

| Name | Description | Path |
| --- | --- | --- |
| Generate text | Text generation with the Responses API (`POST /v1/responses`), the preferred way to call Grok models, with optional stored conversation state. | [generate-text.md](./generate-text.md) |
| Conversation state | Chain, retrieve, delete, or opt out of server-side storage of Responses API conversations. | [conversation-state.md](./conversation-state.md) |
| Reasoning | The `reasoning_effort` parameter, per-model behavior, and summarized reasoning content for reasoning models. | [reasoning.md](./reasoning.md) |
| Encrypted reasoning content | Reasoning is encrypted by xAI and can be returned and sent back to give more context to a previous conversation. | [encrypted-reasoning.md](./encrypted-reasoning.md) |
| Streaming | Server-Sent Events (SSE) streaming of model output with `stream: true`. | [streaming.md](./streaming.md) |
| Structured outputs | Return responses in a specific format, such as a JSON object matching a schema you define. | [structured-outputs.md](./structured-outputs.md) |
| JSON schema support | Subset of JSON Schema accepted for structured outputs and tool schemas, including rejected schemas and `pattern` regex support. | [json-schema-support.md](./json-schema-support.md) |
| Structured outputs with tools | Combine structured outputs with server-side agentic tools or client-side function calling. | [structured-outputs-with-tools.md](./structured-outputs-with-tools.md) |
| Multi agent | Realtime Multi-agent Research (beta) with `grok-4.20-multi-agent`, orchestrating agents for deep multi-step research. | [multi-agent.md](./multi-agent.md) |
| Best practices guide | Practices for text and reasoning models: API choice, carrying encrypted reasoning across turns, prompt caching, and starting settings. | [best-practices.md](./best-practices.md) |
| Request configuration for reasoning models | Reasoning effort, streaming and timeouts, output length, sampling parameters, and retries. | [request-configuration.md](./request-configuration.md) |
| Evaluating Grok models | Practices for designing, running and comparing evaluations of Grok models on your workload. | [evaluation.md](./evaluation.md) |
| Migrating to the Responses API | Comparison with the legacy Chat Completions API, with parameter mapping and per-SDK migration steps. | [comparison.md](./comparison.md) |
| Chat Completions (legacy) | Deprecated text-in, text-out endpoint `POST /v1/chat/completions`; the Responses API is preferred. | [chat-completions-legacy.md](./chat-completions-legacy.md) |
| Image understanding (Chat Completions) | Sending images as input through the legacy Chat Completions message format. | [image-understanding-legacy.md](./image-understanding-legacy.md) |
| Chat with files | Attach files by public URL or uploaded file ID; document search is enabled automatically. | [chat-with-files.md](./chat-with-files.md) |
