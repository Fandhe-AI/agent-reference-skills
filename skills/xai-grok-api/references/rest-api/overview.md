---
source: https://docs.grok.com/developers/rest-api-reference/inference
---

# REST API reference overview

The Grok API is compatible with the OpenAI REST API. The reference is generated from the OpenAPI specification and organised by resource.

## Signature / Usage

```
Authorization: Bearer <API key>
```

## Options / Props

### Base URLs and authentication

| API | Base URL | Authenticate with |
| --- | --- | --- |
| Inference (responses, chat completions, images, videos, voice, files, batches, models) | `https://api.x.ai` | `Authorization: Bearer <API key>` |
| Collections management | `https://management-api.x.ai` | `Authorization: Bearer <Management API key>` |
| Collections search | `https://api.x.ai` | `Authorization: Bearer <API key>` |
| Management (API keys, teams, billing, audit) | `https://management-api.x.ai` | `Authorization: Bearer <Management API key>` |

### Sections and pages in this directory

| Section | Pages |
| --- | --- |
| Responses | [responses-create.md](./responses-create.md), [responses-get.md](./responses-get.md), [responses-delete.md](./responses-delete.md), [responses-compact.md](./responses-compact.md) |
| Chat Completions | [chat-completions-create.md](./chat-completions-create.md), [chat-completions-deferred-get.md](./chat-completions-deferred-get.md) |
| Images | [images-generations-create.md](./images-generations-create.md), [images-edits-create.md](./images-edits-create.md), [images-deferred-get.md](./images-deferred-get.md) |
| Videos | [videos-generations-create.md](./videos-generations-create.md), [videos-edits-create.md](./videos-edits-create.md), [videos-extensions-create.md](./videos-extensions-create.md), [videos-get.md](./videos-get.md) |
| Voice | [realtime-client-secrets-create.md](./realtime-client-secrets-create.md), [tts-create.md](./tts-create.md), [stt-create.md](./stt-create.md), [custom-voices-create.md](./custom-voices-create.md) |
| Files | [files-overview.md](./files-overview.md) |
| Batches | [batches-create.md](./batches-create.md), [batches-list.md](./batches-list.md) |
| Models | [models-list.md](./models-list.md), [language-models-list.md](./language-models-list.md) |
| Account | [api-key-get.md](./api-key-get.md), [tokenize-text.md](./tokenize-text.md) |
| Legacy and deprecated | [completions-legacy-create.md](./completions-legacy-create.md), [messages-anthropic-create.md](./messages-anthropic-create.md), [complete-anthropic-create.md](./complete-anthropic-create.md) |
| Collections API (management key) | [collections-overview.md](./collections-overview.md) |
| Management API (management key) | [management-overview.md](./management-overview.md) |

## Notes

- As of 2026-12-23 the examples on the official page use `https://api.grok.com` (the Management API host `management-api.x.ai` is unchanged). This skill keeps `api.x.ai`: no official announcement of a host change, switch date or status of the old host was found in the release notes. Source: https://docs.grok.com/developers/rest-api-reference/inference.md
- API keys are created on the API Keys page of the Grok Console. Management keys are created on the Management Keys page; see [management-api-guide.md](./management-api-guide.md).
- For status codes and their likely causes, the official docs point to the Debugging Errors page.
- This is the xAI Grok API (`https://api.x.ai`), not the Groq inference service.
- Source: https://docs.grok.com/developers/rest-api-reference/inference (retrieved 2026-12-07)

## Related

- [files-overview.md](./files-overview.md)
- [collections-overview.md](./collections-overview.md)
- [management-overview.md](./management-overview.md)
