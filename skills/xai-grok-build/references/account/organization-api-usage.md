---
source: https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api
---

# Organization API: usage

Report on usage across every team linked to your organization: pooled usage, usage events, daily usage data, and spend. Enterprise only; Organization API key with the `usage:*` scope (`admin:*` also works).

## Signature / Usage

`POST /organizations/pooled-usage`:

```bash
curl -X POST https://api.cursor.com/organizations/pooled-usage \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "organizationId": "org_abc123"
  }'
```

Response:

```json
{
  "pool": {
    "limitCents": 5000000,
    "usedCents": 1862340,
    "remainingCents": 3137660,
    "contractStartDate": "2026-01-01T00:00:00.000Z",
    "contractEndDate": "2026-12-31T23:59:59.999Z"
  },
  "teams": [
    {
      "teamId": 7,
      "usedCents": 1440100,
      "budgetLimitCents": 2000000
    },
    {
      "teamId": 8,
      "usedCents": 422240
    }
  ]
}
```

`POST /organizations/filtered-usage-events`, Grok Bot spend example:

```bash
curl -X POST https://api.cursor.com/organizations/filtered-usage-events \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "organizationId": "org_abc123",
    "startDate": 1785542400000,
    "endDate": 1788220799999,
    "product": "grok-bot",
    "page": 1,
    "pageSize": 100
  }'
```

`POST /organizations/daily-usage-data`:

```bash
curl -X POST https://api.cursor.com/organizations/daily-usage-data \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "organizationId": "org_abc123",
    "startDate": 1710720000000,
    "endDate": 1710892800000,
    "page": 1,
    "pageSize": 1000
  }'
```

`POST /organizations/spend`:

```bash
curl -X POST https://api.cursor.com/organizations/spend \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "organizationId": "org_abc123",
    "sortBy": "spendCents",
    "sortDirection": "desc",
    "page": 1,
    "pageSize": 25
  }'
```

## Options / Props

### Request body fields

| Name | Type | Description |
| --- | --- | --- |
| `organizationId` | string, required (all routes) | Public organization ID (for example `org_abc123`). Must match the organization of the API key. |
| `teamIds` | number[] | Teams to include. Each must belong to the organization; omitted means all teams in the pool. `daily-usage-data` and `spend`: at most 100 per request. |
| `startDate` | number | Epoch milliseconds, inclusive (`filtered-usage-events`). For `daily-usage-data` defaults to 7 days ago. |
| `endDate` | number | Epoch milliseconds, inclusive. For `daily-usage-data` defaults to now. |
| `userId` | number | `filtered-usage-events`: filter by user ID. |
| `email` | string | `filtered-usage-events`: filter by user email. |
| `serviceAccountId` | string | `filtered-usage-events`: filter by service account ID. |
| `product` | string | `filtered-usage-events`: `grok-bot` or `cursor` (all other usage, including events with no stored product). Omitted or `null` returns every product. An unrecognized value returns `400`; the field name is case-sensitive. |
| `userEmail` | string | `daily-usage-data`: one or more users, single email or comma-separated; `userEmails` is an alias. |
| `sortBy` | string | `spend`: `email` (default), `name`, `spendCents`. |
| `sortDirection` | string | `spend`: `asc` (default), `desc`. |
| `page` | number | Page number (1-indexed), default `1`. |
| `pageSize` | number | `filtered-usage-events` default `10`; `daily-usage-data` 1-1000, default `1000`; `spend` 1-1000, default `100`. |

### Response fields

- `pooled-usage`: `pool` (`limitCents`, `usedCents`, `remainingCents`, `contractStartDate`, `contractEndDate`; `null` dates when no contract dates are set) and `teams[]` (`teamId`, `usedCents`, optional `budgetLimitCents`). Sum of every `usedCents` equals `pool.usedCents`. Monetary fields are in cents.
- `filtered-usage-events`: `totalUsageEventsCount`, `pagination` (`numPages`, `currentPage`, `pageSize`, `hasNextPage`, `hasPreviousPage`), `usageEvents[]` and `period`. Each event: `teamId`, `timestamp` (epoch ms string), `userEmail`, `serviceAccountId`, `serviceAccountName`, `projectId`, `projectName` (only for cloud agent usage in a Project on a covered team; reflects the agent's current Project), `prAuthor`, `repo`, `prNumber` (Bugbot reviews of pull requests), `model`, `kind`, `maxMode`, `requestsCosts`, `isTokenBasedCall`, `isChargeable`, `isHeadless`, `tokenUsage` (`inputTokens`, `outputTokens`, `cacheWriteTokens`, `cacheReadTokens`, `totalCents`, `discountPercentOff`), `chargedCents`, `cursorTokenFee`, `product`.
- `daily-usage-data`: `data[]` rows tagged with `teamId` (same fields as the team daily usage endpoint, e.g. `userId`, `day`, `date`, `email`, `isActive`, `totalLinesAdded`, `totalLinesDeleted`, `acceptedLinesAdded`, `acceptedLinesDeleted`, `totalApplies`, `totalAccepts`, `totalRejects`, `totalTabsShown`, `totalTabsAccepted`, `composerRequests`, `chatRequests`, `agentRequests`, `cmdkUsages`, `subscriptionIncludedReqs`, `apiKeyReqs`, `usageBasedReqs`, `bugbotUsages`, `mostUsedModel`, `applyMostUsedExtension`, `tabMostUsedExtension`, `clientVersion`), plus `pagination` (`page`, `pageSize`, `totalUsers`, `totalPages`, `hasNextPage`, `hasPreviousPage`) and `period`.
- `spend`: `teamMemberSpend[]` (`userId`, `teamId`, `name`, `email`, `role`, `spendCents`), `totalMembers`, `totalPages`, `period` (organization contract window).

## Notes

- Usage data is aggregated hourly; poll at most once per hour. Rate limited to 20 requests per minute.
- `pooled-usage` and `spend` don't split by product; use the `product` filter on `filtered-usage-events` to see Grok Bot and Grok Build usage separately.
- Cost calculation: sum `chargedCents` across events to reconcile with per-team `usedCents`; it includes model cost plus the Grok Build Token Rate when applicable. `cursorTokenFee` is present only for third-party model requests (including when Auto routes to a third-party model); first-party models and request-based enterprise accounts have no fee.
- Grok Bot spend: pass `product: "grok-bot"` and sum `chargedCents`. Usage paid from a credit grant has `kind` of `Credit` and `chargedCents` of `0`. Work Grok Bot delegates to Cloud Agents is billed as Grok Build usage and returns `cursor`. Events before 2026-07-19 have no stored product and return `cursor`. If events can't be read the request fails with `503` or `500`; if a `503` repeats, use a shorter date range.
- `daily-usage-data`: date range cannot exceed 30 days; `subscriptionIncludedReqs`, `usageBasedReqs`, and `apiKeyReqs` count raw usage events, not billable request units in older request-based pricing.
- `spend` is reported over the organization contract window and omits the single-team fields `subscriptionCycleStart`, `overallSpendCents`, `fastPremiumRequests`, `hardLimitOverrideDollars`, and `monthlyLimitDollars` from `/teams/spend`.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api (retrieved 2026-12-24)

## Related

- [Organization API overview](./organization-api-overview.md)
- [Team Admin API](./admin-api.md)
- [Analytics API](./analytics-api.md)
