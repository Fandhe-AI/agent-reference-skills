<!-- source: https://platform.claude.com/docs/en/api/beta-headers / last verified: 2026-12-23 -->

# Beta headers

Access experimental features and new model capabilities before general availability via the `anthropic-beta` header (or the SDKs' `betas` parameter).

## Signature / Usage

```bash
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: context-management-2025-06-27" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-opus-5-6",
    "max_tokens": 1024,
    "messages": [
      {"role": "user", "content": "Hello, Claude"}
    ]
  }'
```

```python
client = Anthropic()

response = client.beta.messages.create(
    model="claude-opus-5-6",
    max_tokens=1024,
    messages=[{"role": "user", "content": "Hello, Claude"}],
    betas=["context-management-2025-06-27"],
)

print(response.content)
```

CLI:

```bash
ant beta:messages create \
  --beta context-management-2025-06-27 \
  --model claude-opus-5-6 \
  --max-tokens 1024 \
  --message '{role: user, content: "Hello, Claude"}'
```

Multiple beta features: comma-separate in the header (`anthropic-beta: feature1,feature2,feature3`), send the `anthropic-beta` header more than once (the Claude API reads every one, equivalent to the comma-separated form), or pass a list to `betas=[...]` in the SDKs. With the CLI, pass one `--beta feature1,feature2` or repeat `--beta feature1 --beta feature2`.

## Options / Props

**Endpoint-specific beta headers** (required on every request to these endpoints):

| Endpoints | Beta header |
|---|---|
| `/v1/agents`, `/v1/sessions`, `/v1/environments` | `managed-agents-2026-04-01` |
| `/v1/tunnels` | `mcp-tunnels-2026-06-22` |
| `/v1/memory_stores` and sub-resources | `agent-memory-2026-07-22` |

`agent-memory-2026-07-22` and `managed-agents-2026-04-01` cannot both be sent to memory-store endpoints — the memory-specific header replaces the managed-agents one; sending both returns 400.

## Notes

- **Beta features on other platforms:** beta names are the same on every platform that accepts them, but not every platform accepts every beta. Claude Platform on AWS, Microsoft Foundry, and Google Cloud take beta names in the `anthropic-beta` header; to send several, put them in one comma-separated header — Google Cloud reads only one `anthropic-beta` header and ignores the rest. Claude in Amazon Bedrock (`bedrock-mantle` endpoints) takes them in the `anthropic-beta` header; the InvokeModel API reads them from the request body's `anthropic_beta` array (e.g. `"anthropic_beta": ["feature1", "feature2"]`).
- SDKs expose a `beta` namespace that sends the header for you automatically; add endpoint-specific headers yourself only for raw HTTP requests.
- Beta feature names follow `feature-name-YYYY-MM-DD`; use the exact documented name.
- Invalid/inaccessible beta name → 400 `invalid_request_error`.
- Beta headers added around 2026-12: `resumption-2026-10-08` (Resumable Messages), `thinking-display-titles-2026-12-01` (thinking titles), `mcp-client-2026-11-21` (images from MCP tools; see the tools / MCP skill).
- Beta features may have breaking changes, be deprecated/removed, have different rate limits/pricing, or be region-restricted.

- Source: https://platform.claude.com/docs/en/api/beta-headers, https://platform.claude.com/docs/en/release-notes/overview (retrieved 2026-12-23)

## Related

- [overview](./overview.md)
- [errors](./errors.md)
- [beta](./beta.md)
