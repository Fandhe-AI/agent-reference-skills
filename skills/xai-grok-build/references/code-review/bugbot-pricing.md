---
source: https://docs.grok.com/build/agents-window/bugbot
---

# Bugbot pricing

Bugbot uses usage-based billing.

## Signature / Usage

Pricing changed with the May 2026 pricing update; legacy plan details are on a separate page. Current rates are on https://grok.com/pricing.

Snippet taken from https://docs.grok.com/build/agents-window/bugbot (Review analytics; `cost_cents` in the response attributes Bugbot spend per review)

```bash
curl --get https://api.cursor.com/analytics/team/bugbot-reviews \
  -u YOUR_API_KEY: \
  --data-urlencode 'startDate=2026-06-01' \
  --data-urlencode 'endDate=2026-06-29' \
  --data-urlencode 'repo=github.com/your-org/your-repo' \
  --data-urlencode 'prNumber=42' \
  --data-urlencode 'page=1' \
  --data-urlencode 'pageSize=100'
```

## Options / Props

| Plan | Includes | Billing |
| :--- | :------- | :------ |
| Individuals | Reviews on all PRs across your repositories; access to Bugbot rules; the ability to set the effort level Bugbot uses for reviews. | Bugbot first consumes your included usage, then bills additional reviews from your prepaid credit, or from on-demand spend on a legacy Grok Build plan. Subscribe through your account settings. |
| Teams | Code reviews on all PRs; analytics and reporting; the ability to set the effort level; advanced rules and settings. | Bugbot Teams bills from the team's prepaid credit, or from on-demand spend on a legacy Teams plan. Subscribe through your team dashboard to enable billing. |

## Notes

- Each review is billed once, to the team or personal account that has Bugbot turned on for the repository. The team the PR author belongs to doesn't change who's billed. Rule learning runs also use Bugbot usage.
- Bugbot pricing changed with the May 2026 pricing update (see the announcement blog post https://cursor.com/blog/may-2026-bugbot-changes). If you're still on the old seat-based plan, see legacy Bugbot pricing.
- When you use all included Bugbot usage, additional Bugbot reviews bill from your prepaid credit, or from on-demand spend on a legacy Grok Build plan.
- Distinct from Claude Code and OpenAI Codex billing.
- Source: https://docs.grok.com/build/agents-window/bugbot (retrieved 2026-12-07)

## Related

- [bugbot-legacy-pricing.md](./bugbot-legacy-pricing.md)
- [bugbot-overview.md](./bugbot-overview.md)
