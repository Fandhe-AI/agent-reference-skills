# api

| Name | Description | Path |
| --- | --- | --- |
| API Overview | API keys (personal / service account), permissions, revocation | [overview.md](./overview.md) |
| Model list API | Console model list (`/console/api/v1/models`) and inference model lists, fields, errors | [models.md](./models.md) |
| Inference API | OpenAI / Anthropic / Gemini-compatible endpoints at `/inference`, System One, Embeddings, cost reporting | [inference.md](./inference.md) |
| Batch API | Discounted asynchronous batches via `/inference/v1/batches` | [batches.md](./batches.md) |
| AI SDK provider | `@opencode/ai-sdk-provider` for the Vercel AI SDK | [ai-sdk.md](./ai-sdk.md) |
| Providers API | Call workspace-connected providers via `/inference/custom/<connection_id>` | [providers.md](./providers.md) |
| Usage export API | Export workspace usage as CSV via `/console/api/v2/usage/export` | [usage-export.md](./usage-export.md) |
