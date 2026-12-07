---
source: https://docs.grok.com/developers/faq/general
---

# FAQ - general

Frequently asked questions by customers: live data, sales contact, legal resources.

## Signature / Usage

Snippet taken from https://docs.grok.com/developers/cost-tracking

```bash
curl https://api.x.ai/v1/responses \
  -H "Authorization: Bearer $XAI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{
    "model": "grok-4.7",
    "tools": [{"type": "web_search"}, {"type": "x_search"}],
    "input": "What are people saying about SpaceXSI'\''s latest announcement?"
  }' | jq '{tools_used: .usage.num_server_side_tools_used, cost_in_usd_ticks: .usage.cost_in_usd_ticks}'
```

## Notes

- For product-specific questions, visit FAQ - Grok API (https://docs.grok.com/developers/faq/accounts) or FAQ - Grok Website / Apps (https://docs.grok.com/grok/faq).
- **Does the Grok API provide access to live data?** Yes! With the agentic server-side Web Search (https://docs.grok.com/developers/tools/web-search) and X Search (https://docs.grok.com/developers/tools/x-search) tools.
- **How do I contact sales?** For customers with bespoke needs or to request custom pricing, please fill out the Grok for Business form (https://x.ai/grok/business). A member of the team will reach out with next steps. You can also email sales@x.ai.
- **Where are your terms of service and privacy policy?** Please refer to the Legal Resources (https://x.ai/legal) for the Enterprise Terms of Service and Data Processing Addendum.
- **Does SpaceXSI sell crypto tokens?** SpaceXSI is not affiliated with any cryptocurrency. The source notes several scam websites that unlawfully use the name and logo.
- Source: https://docs.grok.com/developers/faq/general (retrieved 2026-12-07)

## Related

- [FAQ - security](./faq-security.md)
- [Pricing](./pricing.md)
