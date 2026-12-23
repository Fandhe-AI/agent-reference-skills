# api

| Name | Description | Path |
| --- | --- | --- |
| API Overview | Endpoint list, discovery URLs, API keys (personal / service account), permissions, revocation | [overview.md](./overview.md) |
| Model list API | Console model list (`/console/api/v1/models`) and inference model lists, fields, errors | [models.md](./models.md) |
| Inference API | OpenAI / Anthropic / Gemini-compatible endpoints at `/inference`, System One, Embeddings, speech to text, text to speech, cost reporting | [inference.md](./inference.md) |
| Responses WebSocket | OpenAI Responses turns over one WebSocket: frames, `previous_response_id`, interrupt, limits | [responses-websocket.md](./responses-websocket.md) |
| Images API | Generate, edit and stream images (OpenAI, Gemini, xAI, MiniMax, OpenRouter / Seedream) | [images.md](./images.md) |
| Videos API | Create, poll, download and cancel video jobs (xAI, MiniMax, OpenRouter, Google Omni) | [videos.md](./videos.md) |
| Batch API | Discounted asynchronous batches via `/inference/v1/batches` | [batches.md](./batches.md) |
| AI SDK provider | `@opencode/ai-sdk-provider` for the Vercel AI SDK | [ai-sdk.md](./ai-sdk.md) |
| Providers API | Call workspace-connected providers via `/inference/custom/<connection_id>` | [providers.md](./providers.md) |
| Usage export API | Export workspace usage as CSV via `/console/api/v2/usage/export` | [usage-export.md](./usage-export.md) |
| Budget policies API | List, create, replace and delete spend limits via `/console/api/v2/budget-policies` | [budget-policies.md](./budget-policies.md) |
| Management API | Members, tags, roles and invitations via `/console/api/v2` | [management.md](./management.md) |
