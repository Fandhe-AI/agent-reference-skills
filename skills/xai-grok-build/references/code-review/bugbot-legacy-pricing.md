---
source: https://docs.grok.com/build/agents-window/bugbot/legacy-pricing
---

# Bugbot legacy pricing

Bugbot pricing before the May 2026 pricing update (https://cursor.com/blog/may-2026-bugbot-changes).

## Signature / Usage

The source page contains no code. Snippet taken from https://docs.grok.com/build/agents-window/bugbot (Review analytics; `cost_cents` attributes Bugbot spend per review)

```bash
curl --get https://api.cursor.com/analytics/team/bugbot-reviews \
  -u YOUR_API_KEY: \
  --data-urlencode 'dryRun=true' \
  --data-urlencode 'repo=github.com/your-org/your-repo' \
  --data-urlencode 'prNumber=42'
```

## Options / Props

| Plan | Legacy pricing |
| :--- | :------------- |
| Individuals | Flat rate: $40 per month for Bugbot reviews on up to 200 PRs per month across all repositories. Subscriptions were managed through account settings. |
| Teams | Per-user billing: $40 per user per month. A user is someone who authored PRs reviewed by Bugbot in a month. |

## Notes

- Legacy included reviews: on Teams and Individual Grok Build plans, every user received a limited number of included PR reviews each month. For teams, each team member received their own included reviews. When you reached the limit, reviews paused until your next billing cycle.
- Team licenses were all relinquished at the start of each billing cycle and assigned on a first-come, first-served basis. If a user didn't author any PRs reviewed by Bugbot in a month, the seat could be used by another user.
- Seat limits: team admins could set maximum Bugbot seats per month to control costs.
- Abuse guardrails: Bugbot has a pooled cap of 200 pull requests per month for every Bugbot license. If you need more, reach out through the help center. Example: a team of 100 users can initially review 20,000 pull requests per month.
- Source: https://docs.grok.com/build/agents-window/bugbot/legacy-pricing (retrieved 2026-12-07)

## Related

- [bugbot-pricing.md](./bugbot-pricing.md)
