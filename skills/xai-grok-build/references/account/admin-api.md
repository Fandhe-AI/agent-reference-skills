---
source: https://docs.grok.com/build/agents-window/account/teams/admin-api
---

# Team Admin API: members, audit logs, usage, spend, and billing items

The Admin API lets you programmatically access your team's data: members, usage metrics, spending, Team directory groups, model access, and Grok Bot. It uses Basic Authentication with your API key as the username. For org-wide actions across teams see the Organization API. This page covers the read endpoints; related pages cover limits and removal, groups, model access, and Grok Bot.

## Signature / Usage

```bash
curl -X GET https://api.cursor.com/teams/members \
  -u YOUR_API_KEY:
```

Response:

```json
{
  "teamMembers": [
    {
      "id": "user_PDSPmvukpYgZEDXsoNirw3CFhy",
      "name": "Alex",
      "email": "developer@company.com",
      "role": "member",
      "isRemoved": false
    },
    {
      "id": "user_kljUvI0ASZORvSEXf9hV0ydcso",
      "name": "Sam",
      "email": "admin@company.com",
      "role": "owner",
      "isRemoved": false
    }
  ]
}
```

Audit logs:

```bash
curl -X GET "https://api.cursor.com/teams/audit-logs?users=admin@company.com,developer@company.com&eventTypes=login,add_user" \
  -u YOUR_API_KEY:
```

Daily usage (all members when `page` and `pageSize` are given):

```bash
curl -X POST https://api.cursor.com/teams/daily-usage-data \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "startDate": 1710720000000,
    "endDate": 1710892800000,
    "page": 1,
    "pageSize": 1000
  }'
```

Spending data (historical UTC window; omit `startDate` / `endDate` for the current billing cycle):

```bash
curl -X POST https://api.cursor.com/teams/spend \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "startDate": "2026-10-01T00:00:00Z",
    "endDate": "2026-11-01T00:00:00Z",
    "sortBy": "spendCents",
    "sortDirection": "desc",
    "page": 1,
    "pageSize": 25
  }'
```

Billing items:

```bash
curl -X GET "https://api.cursor.com/v2/teams/billing-items?startTime=2026-10-01T00:00:00Z&endTime=2026-10-08T00:00:00Z&product=grok-bot&pageSize=2" \
  -u YOUR_API_KEY:
```

## Options / Props

### Endpoints

| Method | Path | Description | Rate limit |
| --- | --- | --- | --- |
| GET | `/teams/members` | All team members (`id` is always the `user_...` form; also `email`, `name`, `role`, `isRemoved`); a fine-grained key needs View members, otherwise `401` or `403` | |
| GET | `/teams/audit-logs` | Audit events with filtering | 20/min per team |
| POST | `/teams/daily-usage-data` | Daily usage metrics aggregated hourly (poll at most hourly) | 20/min per team |
| POST | `/teams/spend` | Per-member spend for the current billing cycle, a historical UTC month, or a custom window; search, directory group filter, sort, pagination | |
| POST | `/teams/filtered-usage-events` | Detailed usage events (API calls, models, tokens, cost) | 60/min per team |
| GET | `/v2/teams/billing-items` | Usage events, credits, and adjustments, newest first | 60/min per team |

### Audit logs: parameters

| Name | Type | Description |
| --- | --- | --- |
| `startTime` | string \| number | Start (default 7 days ago); shortcuts (`now`, `today`, `yesterday`, `7d`, `5h`, `300s`), ISO 8601, `YYYY-MM-DD`, Unix seconds or milliseconds |
| `endTime` | string \| number | End (default now) |
| `eventTypes` | string | Comma-separated `event_type` values (for example `login,add_user`) |
| `search` | string | Case-insensitive substring against `user_email`, `event_type`, `event_id`; not `event_data` |
| `page` | number | 1-indexed, default 1 |
| `pageSize` | number | 1-500, default 100 |
| `users` | string | Emails (exact, case-sensitive) and `user_...` IDs, mixable; at most `pageSize` users |

### Daily usage: parameters

| Name | Type | Description |
| --- | --- | --- |
| `startDate` | number, required | Epoch milliseconds |
| `endDate` | number, required | Epoch milliseconds |
| `page` / `pageSize` | number | Together enable pagination and return all members with a membership in the range (with `isActive`); without them only active users are returned |

Response fields per record include `userId`, `day`, `date`, `email`, `isActive`, line counts (`totalLinesAdded`, `acceptedLinesAdded`, ...), `totalApplies`, `totalAccepts`, `totalRejects`, `totalTabsShown`, `totalTabsAccepted`, request counts (`composerRequests`, `chatRequests`, `agentRequests`, `cmdkUsages`, `subscriptionIncludedReqs`, `apiKeyReqs`, `usageBasedReqs`, `bugbotUsages`), `mostUsedModel`, `applyMostUsedExtension`, `tabMostUsedExtension`, `clientVersion`.

### Spend: parameters and fields

| Name | Type | Description |
| --- | --- | --- |
| `startDate` | number \| string | Window start, UTC (epoch ms, 10-digit seconds, or ISO 8601); inclusive; on or after `2025-08-01T00:00:00Z`. Alone it must be the 1st of a UTC month (`00:00:00.000Z`) and covers one month (pooled Enterprise and Stripe-anchored teams resolve some fields to their contract or billing cycle) |
| `endDate` | number \| string | Window end, exclusive; requires `startDate`; at most 31 days. A date-only `"2026-10-31"` excludes October 31 |
| `searchTerm` | string | Search names and emails |
| `directoryGroupIdpId` | string | Filter to members of a Team directory group by its identity provider group ID |
| `sortBy` | string | `email` (default), `role`, `spendCents`, `includedSpendCents`, `overallSpendCents`, `autoPercentUsed`, `apiPercentUsed`, `includedPercentUsed`, `fastPremiumRequests`, `name`, `hardLimitOverrideDollars`, `monthlyLimitDollars`, `limitProximity` |
| `sortDirection` | string | `asc` (default) or `desc` |
| `page`, `pageSize` | number | Pagination (`page` default 1) |

Each `teamMemberSpend` entry has `userId`, `name`, `email`, `role`, `spendCents` (on-demand), `includedSpendCents` (non-pooled teams), `overallSpendCents` (on-demand plus included, pooled teams), `fastPremiumRequests`, `hardLimitOverrideDollars` (`0` = no override), `monthlyLimitDollars`, and `effectivePerUserLimitDollars`; the response adds `period`, `subscriptionCycleStart`, `totalMembers`, `totalPages`, `limitedUsersCount`, `maxUserSpendCents`. Live percentage fields (`autoPercentUsed`, etc.) are omitted on historical and custom windows; member limit fields always reflect current settings.

### Usage events: parameters

| Name | Type | Description |
| --- | --- | --- |
| `startDate`, `endDate` | number | Epoch milliseconds, both inclusive |
| `userId`, `email`, `serviceAccountId` | number / string | Filters |
| `cloudAgentId`, `automationId` | string | A specific id, or `*` for all runs / automations |
| `hostingType` | string | `CLOUD`, `SELF_HOSTED`, `SELF_HOSTED_POOL`, `SELF_HOSTED_MACHINE`; unknown value returns `400` |
| `product` | string | `grok-bot` or `cursor`; unknown value returns `400` (field names are case-sensitive) |
| `page`, `pageSize` | number | Default 1 and 100, max 1000 |

Filters combine with AND. Events include `timestamp`, `userEmail`, `serviceAccountId`, `serviceAccountName`, `projectId`, `projectName` (cloud agent usage in a Project on the key's team; the agent's current Project), `cloudAgentId`, `automationId`, `conversationId`, `prAuthor`, `product`, `kind`, `chargedCents`, and `cursorTokenFee` (the Grok Build Token Rate, only when it applies).

### Usage events: additional response fields

| Field | Type | Description |
| --- | --- | --- |
| `repo` | string \| undefined | Repository a Bugbot review ran on, in `host/owner/repo` form; omitted outside Bugbot reviews of pull requests |
| `prNumber` | number \| undefined | Pull or merge request number of the Bugbot review; omitted outside Bugbot reviews |
| `model` | string | AI model used for the request |
| `maxMode` | boolean | Whether the request used max mode |
| `requestsCosts` | number | Cost in request units |
| `isTokenBasedCall` | boolean | Whether the request was billed by token usage |
| `isChargeable` | boolean | Whether this event incurs a charge |
| `isHeadless` | boolean | Whether the request was made without a connected client (for example background agents) |
| `tokenUsage` | object \| undefined | Present when `isTokenBasedCall` is `true`: `inputTokens`, `outputTokens`, `cacheWriteTokens`, `cacheReadTokens`, `totalCents`, optional `discountPercentOff` |
| `chargedCents` | number | Total charged in cents; for third-party models includes model cost plus the Grok Build Token Rate; use to reconcile with `/teams/spend` |
| `product` | string | `grok-bot` for Grok Bot, `cursor` for all other usage; older events return `cursor` |

Grok Bot spend example:

```bash
curl -X POST https://api.cursor.com/teams/filtered-usage-events \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "startDate": 1785542400000,
    "endDate": 1788220799999,
    "product": "grok-bot",
    "page": 1,
    "pageSize": 100
  }'
```

Each matching event has `product` set to `grok-bot`. Sum `chargedCents` across the events to calculate Grok Bot spend for the period.

### Billing items: query parameters

| Name | Type | Description |
| --- | --- | --- |
| `startTime` (required) | string | RFC 3339 date-time with offset; inclusive |
| `endTime` (required) | string | Same format; exclusive; range at most 31 days |
| `pageSize` | number | 1-500, default 100 |
| `cursor` | string | `pagination.nextCursor` from the previous response with all other parameters unchanged |
| `product` | string | Exact, case-sensitive (`cursor`, `grok-bot`, `grok-api`) |
| `usageType` | string | `included`, `on_demand`, `credits`, `free` |
| `chargeCategory` | string | `usage`, `credit`, or `adjustment` |
| `model` | string | As in `displayExtras.model`; returns only `cursor` and `grok-api` items |
| `principalType` / `principalId` | string | `user`, `service_account`, `api_key`, `team`; id as in `principal.id` |

Billing item fields: `billingItemId`, `eventTime`, `product`, `chargeCategory`, `usageType`, `principal` (`type`, `id`), `usage` (meters such as `prompt-text-tokens`, `cached-prompt-text-tokens`, `cache-write-text-tokens`, `completion-text-tokens`, `requests`, as strings), `pricing` (`currency` USD, `contracted`, `contractedByComponent`), `displayExtras` (`model`, `userEmail`, `displayLabel`, `discountPercentOff`); `pagination` has `hasMore` and `nextCursor`.

### Billing items errors

| Status | When |
| --- | --- |
| `400` | Unknown parameter, bad or missing times, range over 31 days, `pageSize` out of range, value outside accepted values, comma-separated list, more than 100 values, bad `user_` principalId, mismatched cursor |
| `401` | Invalid key, or missing `read:*` / `admin:*` scope |
| `403` | A `sa_...` principalId not on your team |
| `429` | Rate limit exceeded (`Retry-After: 60`) |
| `500` | Server error, including queries over 10 seconds |

## Notes

- Date ranges for audit logs and daily usage cannot exceed 30 days. Events are returned oldest first; each carries `application_type` (`grok_bot`, `cursor`, or empty). `old_value` / `new_value` are parsed into JSON when valid. Routine rows identify the Bot with `event_data.sand_agent_id`.
- In `daily-usage-data`, `subscriptionIncludedReqs`, `usageBasedReqs`, and `apiKeyReqs` count raw usage events, not billable request units; sum `requestsCosts` from the filtered usage events endpoint for billable counts.
- `/teams/spend` doesn't split spend by product; use `product` on filtered usage events. On 2026-06-04 more precision was added to `spendCents` and `overallSpendCents`.
- Reconcile event costs with spend by summing `chargedCents` (includes the Grok Build Token Rate when applicable). Bugbot events carry `prAuthor`, `repo`, and `prNumber`. Grok Bot spend: `product: "grok-bot"`; credit-grant usage has `kind` `Credit` and `chargedCents` 0; Cloud Agent work delegated by Grok Bot returns `cursor`; events before 2026-07-19 have no stored product and return `cursor`. A `503` that repeats calls for a shorter date range.
- Billing items: the path starts with `/v2/teams`; use a Team API key with `read:*` or `admin:*`. For non-Enterprise teams `pricing.contracted` is `"0.0000000000"` on `included` items (and most `credits` usage). Items with `chargeCategory` `credit` or `adjustment`, and `api_key` / `team` principals, start at `2026-09-01T00:00:00Z`. Fields with no value are omitted; there is no total count.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/teams/admin-api (retrieved 2026-12-24)

## Related

- [Admin API: spend limits, member removal, repo blocklists, sessions](./admin-api-members-and-limits.md)
- [Admin API: directory groups and billing groups](./admin-api-groups.md)
- [Admin API: model access](./admin-api-model-access.md)
- [Admin API: Grok Bot](./admin-api-grok-bot.md)
- [Audit log event types](../enterprise/audit-log-event-types.md)
- [Organization API overview](./organization-api-overview.md)
