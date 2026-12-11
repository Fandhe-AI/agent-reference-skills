<!-- source: https://platform.claude.com/docs/en/manage-claude/data-residency / last verified: 2026-12-10 -->

# Data residency

Manage where model inference runs and where data is stored, through two independent settings: `inference_geo` (per-request) and workspace geo (at-rest storage, set at workspace creation).

## Signature / Usage

```bash
curl https://api.anthropic.com/v1/messages \
  -H "x-api-key: $ANTHROPIC_API_KEY" \
  -H "anthropic-version: 2026-10-21" \
  -H "content-type: application/json" \
  -d '{
    "model": "claude-opus-5-5",
    "max_tokens": 1024,
    "inference_geo": "us",
    "messages": [{"role": "user", "content": "Summarize the key points of this document."}]
  }'
```

Response `usage.inference_geo` reports where inference actually ran.

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `inference_geo` | `"global"` \| `"us"` | Request parameter on `POST /v1/messages`. Default `"global"` |
| `allowed_inference_geos` | workspace setting | Restricts which geos a workspace can use; a request with a geo not in the list returns 400 |
| `default_inference_geo` | workspace setting | Fallback geo when `inference_geo` omitted; must be one of the allowed geos |
| Workspace geo | `"us"` (only option) | Set once at workspace creation; controls at-rest storage and endpoint processing |

## Notes

- `inference_geo` requires Claude 4.6+ models; earlier models return 400. Available on the Claude API, Claude Platform on AWS, and Claude Models on Google Cloud (Anthropic managed). Not applicable on Amazon Bedrock or Claude Models on Google Cloud (Google managed) (region set by endpoint/inference profile), Microsoft Foundry (use US Data Zone Standard deployment instead), or the OpenAI SDK compatibility endpoint.
- Claude Managed Agents: pin `inference_geo` in the agent's model configuration, with a per-session override at session create; agents without a pin follow the workspace default inference geo. Managed Agents also respects Workspace geo. With self-hosted sandboxes, tool execution and the sandbox filesystem stay on your infrastructure; attached memory stores remain stored by Anthropic and are copied to the sandbox for the session. US pinning is priced at 1.1x.
- Set `allowed_inference_geos` / `default_inference_geo` in Console (Data residency page, `platform.claude.com/data-controls/residency`) or inside the `data_residency` object of Admin API Create/Update Workspace (omitted fields keep their value).
- Claude Platform on AWS: workspace geo is not configurable; Managed Agents sessions run with effective workspace geo `"us"`. Claude Models on Google Cloud (Anthropic managed): every workspace allows all inference geos with default `"global"` (read-only in Console, use `inference_geo: "us"` per request) and workspace geo is `"us"`, not configurable.
- Supported on the Batch API per-request.
- Pricing: `inference_geo: "us"` on Claude 4.6+ is 1.1x standard rate across all token categories (on Claude Haiku 5.5 also the higher prices for prompts over 100,000 tokens; also affects Priority Tier TPM burndown, 1.1 tokens drawn per token); `"global"` and older models use standard pricing.
- Legacy global-routing opt-outs were auto-migrated to `allowed_inference_geos: ["us"]` and `default_inference_geo: "us"`; no code changes required.
- Current limitations: rate limits shared across geos; only `"us"`/`"global"` inference geos exist; only `"us"` workspace geo exists and it cannot change after creation.

- Source: https://platform.claude.com/docs/en/manage-claude/data-residency (retrieved 2026-12-10)

## Related

- [api-and-data-retention.md](./api-and-data-retention.md)
