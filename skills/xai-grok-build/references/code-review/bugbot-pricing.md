---
source: https://docs.grok.com/build/agents-window/bugbot
---

# Bugbot pricing

Bugbot uses usage-based billing.

## Signature / Usage

Pricing changed with the May 2026 pricing update; legacy plan details are under Legacy pricing in Notes. Current rates are on https://grok.com/pricing.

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
- Bugbot pricing changed with the May 2026 pricing update (see the announcement blog post https://cursor.com/blog/may-2026-bugbot-changes). If you're still on the old seat-based plan, see Legacy pricing below.
- When you use all included Bugbot usage, additional Bugbot reviews bill from your prepaid credit, or from on-demand spend on a legacy Grok Build plan.
- Distinct from Claude Code and OpenAI Codex billing.
- Source: https://docs.grok.com/build/agents-window/bugbot (retrieved 2026-12-07)

### Legacy pricing

Bugbot pricing before the May 2026 pricing update (https://cursor.com/blog/may-2026-bugbot-changes).

| Plan | Legacy pricing |
| :--- | :------------- |
| Individuals | Flat rate: $40 per month for Bugbot reviews on up to 200 PRs per month across all repositories. Subscriptions were managed through account settings. |
| Teams | Per-user billing: Teams paid $40 per user per month for reviews. A user is someone who authored PRs reviewed by Bugbot in a month. |

- Legacy included reviews: On Teams and Individual Grok Build plans, every user received a limited number of included PR reviews each month. For teams, each team member received their own included reviews. When you reached the limit, reviews paused until your next billing cycle.
- All licenses were relinquished at the start of each billing cycle and assigned on a first-come, first-served basis. If a user didn't author any PRs reviewed by Bugbot in a month, the seat could be used by another user.
- Seat limits: Team admins could set maximum Bugbot seats per month to control costs.
- Abuse guardrails: To prevent abuse, Bugbot has a pooled cap of 200 pull requests per month for every Bugbot license. If you need more than 200 pull requests per month, reach out through the help center (https://docs.grok.com/build/agents-window/help/ai-features/bugbot) to increase it. For example, if your team has 100 users, your organization will initially be able to review 20,000 pull requests per month. If you reach that limit naturally, reach out to Grok Build to increase the limit.
- Source: https://docs.grok.com/build/agents-window/bugbot/legacy-pricing (retrieved 2026-12-07)

## Related

- [bugbot-overview.md](./bugbot-overview.md)
