---
source: https://docs.grok.com/developers/migration/may-15-retirement
---

# Grok model retirement on May 15, 2026

Retired model slugs and where requests to them are redirected.

## Signature / Usage

Snippet taken from https://docs.grok.com/developers/quickstart

```bash
curl https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "input": "Fix this function and explain the bug: function median(a){a.sort();return a[a.length/2]}"
  }'
```

## Options / Props

| Model being retired | Redirect target after May 15 |
| --- | --- |
| `grok-4-1-fast-reasoning` | `grok-4.3` with `low` reasoning effort |
| `grok-4-1-fast-non-reasoning` | `grok-4.3` with `none` reasoning effort |
| `grok-4-fast-reasoning` | `grok-4.3` with `low` reasoning effort |
| `grok-4-fast-non-reasoning` | `grok-4.3` with `none` reasoning effort |
| `grok-4-0709` | `grok-4.3` with `low` reasoning effort |
| `grok-code-fast-1` | `grok-build-0.1` |
| `grok-3` | `grok-4.3` with `none` reasoning effort |
| `grok-imagine-image-pro` | `grok-imagine-image-quality` |

## Notes

- **Effective May 15, 2026 at 12:00 PM PT**, the models above are retired from the xAI API. After that, requests to the retired model slugs automatically redirect to `grok-4.3`. The slugs themselves continue to resolve, so you do not need to change your code to avoid breakage. Grok 4.3 is priced differently than the various models it replaces.
- Redirects: requests to any **reasoning** model in the list are served by **`grok-4.3` with `low` reasoning effort**; requests to any **non-reasoning** model are served by **`grok-4.3` with `none` reasoning effort**. `grok-imagine-image-pro` is redirected to `grok-imagine-image-quality`. On November 2, 2026, `grok-imagine-image-quality` is itself retired in favor of `grok-imagine-image-2.0`; see the November 2 migration guide.
- Pricing impact: if you continue sending requests to a deprecated slug after May 15, you are billed at `grok-4.3` pricing of **$1.25 per 1M input tokens and $2.50 per 1M output tokens** rather than the rates of the original model. To avoid unexpected cost increases, explicitly choose the right replacement model for each workload before May 15. In most cases, migrating is as simple as changing the `"model"` field in your API request.
- Reasoning workloads (`grok-4-1-fast-reasoning`, `grok-4-fast-reasoning`, `grok-4-0709`): migrate to `grok-4.3`. Grok 4.3 includes a 1 million token context window, 4 reasoning effort levels (none, low, medium, and high), priced at $1.25 / 1M input and $2.50 / 1M output. If your workload benefits from deeper reasoning, set `medium` or `high` reasoning effort explicitly.
- Non-reasoning workloads (`grok-4-1-fast-non-reasoning`, `grok-4-fast-non-reasoning`): migrate to `grok-4.3` with `none` reasoning effort. For less latency-sensitive workloads, consider `grok-4.3` with `low` reasoning effort.
- Code workloads: `grok-code-fast-1` is routed to `grok-build-0.1`, which delivers significantly improved agentic coding and web dev capabilities. Release notes record that `grok-build-0.1` reached end of life on November 19, 2026.
- Source inconsistency: this guide says Grok 4.3 has "4 reasoning effort levels (none, low, medium, and high)" and suggests setting `high` explicitly, while the Reasoning page (https://docs.grok.com/developers/model-capabilities/text/reasoning, retrieved 2026-12-07) lists `"none"` / `"low"` (default) / `"medium"` for `grok-4.3` and says `"high"` is available on `grok-4.5` and later and on `grok-4.20-multi-agent`. Check the Reasoning page before sending `high` to `grok-4.3`.
- Need help? Reach out to support@x.ai.
- Source: https://docs.grok.com/developers/migration/may-15-retirement (retrieved 2026-12-07)

## Related

- [Migration: grok-imagine-image-quality retirement](./migration-imagine-image-quality-nov-2.md)
- [Release notes](./release-notes.md)
- [Models](./models.md)
