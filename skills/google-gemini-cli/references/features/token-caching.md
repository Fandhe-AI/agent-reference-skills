---
source: https://geminicli.com/docs/cli/token-caching
---

# Token caching and cost optimization

Gemini CLI optimizes API costs through token caching when using API key authentication, reusing previous system instructions and context to reduce the tokens processed in subsequent requests.

## Signature / Usage

View token usage and cached token savings with the `/stats` command; cached tokens are displayed when available:

```text
/stats
```

## Options / Props

| Authentication | Token caching |
| --- | --- |
| API key users (Gemini API key) | Available |
| Vertex AI users (with project and location setup) | Available |
| OAuth users (Google Personal/Enterprise accounts) | Not available (the Code Assist API does not support cached content creation at this time) |

## Notes

- Gemini CLI token caching is distinct from the prompt caching of the Claude API (anthropic-api-core) and OpenAI API (openai-api-core).
- Source: https://geminicli.com/docs/cli/token-caching (v0.72.1, retrieved 2026-12-07)

## Related

- [Telemetry](./telemetry.md)
