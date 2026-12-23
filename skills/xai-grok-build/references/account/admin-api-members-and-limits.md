---
source: https://docs.grok.com/build/agents-window/account/teams/admin-api
---

# Team Admin API: spend limits, member removal, repo blocklists, member sessions, IP allowlist, pool access

Admin API routes for setting per-user spend limits, removing members, managing repository blocklists, and listing or revoking member sessions. Basic Authentication with a Team API key; also reading and replacing the team ingress IP allowlist and private worker pool access.

## Signature / Usage

```bash
curl -X POST https://api.cursor.com/teams/user-spend-limit \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "userEmail": "developer@company.com",
    "spendLimitDollars": 100
  }'
```

Bulk (preview):

```bash
curl -X POST https://api.cursor.com/teams/user-spend-limits \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "updates": [
      {
        "userEmail": "developer@company.com",
        "spendLimitDollars": 100
      },
      {
        "userEmail": "contractor@company.com",
        "spendLimitDollars": null
      },
      {
        "userEmail": "former-employee@company.com",
        "spendLimitDollars": 50
      }
    ]
  }'
```

Remove a member:

```bash
curl -X POST https://api.cursor.com/teams/remove-member \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "email": "developer@company.com"
  }'
```

Repo blocklists:

```bash
curl -X POST https://api.cursor.com/settings/repo-blocklists/repos/upsert \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "repos": [
      {
        "url": "https://github.com/company/sensitive-repo",
        "patterns": ["*.env", "config/*", "secrets/**"]
      },
      {
        "url": "https://github.com/company/internal-tools",
        "patterns": ["*"]
      }
    ]
  }'
```

Member sessions:

```bash
curl -X GET "https://api.cursor.com/teams/members/user_PDSPmvukpYgZEDXsoNirw3CFhy/sessions?limit=50" \
  -u YOUR_API_KEY:
```

```bash
curl -X POST https://api.cursor.com/teams/members/user_PDSPmvukpYgZEDXsoNirw3CFhy/sessions/revoke \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "sessionId": "sess_web_8f2c41",
    "type": "web"
  }'
```

```bash
curl -X POST https://api.cursor.com/teams/members/user_PDSPmvukpYgZEDXsoNirw3CFhy/sessions/revoke \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "allSessions": true
  }'
```

## Options / Props

| Method | Path | Description | Rate limit |
| --- | --- | --- | --- |
| POST | `/teams/user-spend-limit` | Set one member's spend limit (`userEmail`, `spendLimitDollars` integer or `null` to remove; Enterprise only) | 250/min per team |
| POST | `/teams/user-spend-limits` | Set up to 100 limits (`updates[]`); returns `requestedCount`, `updatedCount`, `unchangedCount`, `failedCount`, `results[]` (`updated`, `unchanged`, `failed`) | 20/min per team |
| POST | `/teams/remove-member` | Remove a member (`userId` or `email`, not both; Enterprise only) | 50/min per team |
| GET | `/settings/repo-blocklists/repos` | List repository blocklists | |
| POST | `/settings/repo-blocklists/repos/upsert` | Replace patterns for the provided repos only (`repos[]` with `url` and `patterns`) | |
| DELETE | `/settings/repo-blocklists/repos/:repoId` | Delete a blocklist (204 No Content) | |
| GET | `/teams/members/:userId/sessions` | List sessions, newest first (`limit` 1-100 default 50, `cursor`) | 20/min per team |
| POST | `/teams/members/:userId/sessions/revoke` | Revoke one session (`sessionId` + `type`) or all (`allSessions: true`); returns `revokedCount` | 20/min per team |
| GET | `/settings/ip-allowlist` | Team ingress IP allowlist: `enabled`, `mode` (`shadow` records off-list requests, `enforce` refuses them while enabled with entries), `entries[]` (`cidr`, `description`), `organizationPolicyApplied` | 20/min per team |
| PUT | `/settings/ip-allowlist` | Replace the whole list; `enabled`, `mode`, `entries` (up to 1,000) all required; unknown fields, `/0` ranges, and duplicates return `400`, as do an enforcing list that excludes the caller's IP and any update while an organization IP policy applies | 20/min per team |
| GET | `/teams/private-workers/pools/access` | One pool's access (`poolName` query): `mode` (`team_default`, `everyone`, `restricted`), `effectiveMode`, `entries[]`, `stateToken` | 60/min per team |
| PUT | `/teams/private-workers/pools/access` | Replace one pool's mode and whole list (`entries[]`: `role` `can_run` or `pool_admin` with one of `email`/`userId`, `groupId` (`team_group_...`), or `serviceAccountId`) | 60/min per team |

### Session fields

| Field | Description |
| --- | --- |
| `sessionId` | Session identifier; pass with `type` to revoke |
| `type` | `client`, `web`, `mobile`, `grok_bot_mobile`, or `unknown` |
| `createdAt`, `expiresAt` | ISO 8601 |
| `lastActiveAt`, `lastIp`, `lastLocation`, `clientType` | Omitted when no activity is recorded; `clientType` such as Web, Desktop IDE, Desktop app, TUI, Mobile app, Grok Bot |

### Session route errors

| Status | When |
| --- | --- |
| `400` | Malformed `userId`, `limit`, `cursor`, or request body |
| `401` | Invalid key or missing permission or scope |
| `404` | Not a current team member (`Team member not found`), or the session doesn't exist or already ended (`Session not found`) |
| `429` | Rate limit exceeded (`Retry-After: 60`) |

## Notes

- Spend limits: the user must already be a member; integers only; `0` sets the limit to $0; `null` clears it. The bulk route is in preview and may change; teams not yet enabled get `403`; a missing member yields a `failed` result without blocking others; invalid fields, duplicate emails, or over 100 updates return `400` with nothing applied; repeating a successful update returns `unchanged` and creates no audit event.
- Remove member: at least one paid member and at least one admin (owner or free-owner) must remain. Errors include `User is not a member of this team`, `Either userId or email must be provided`, and `Only one of userId or email should be provided, not both`. Success returns `success`, `userId`, and `hasBillingCycleUsage`.
- Repo blocklist patterns: `*` blocks the entire repository, `*.env` all `.env` files, `config/*` a directory, `**/*.secret` any subdirectory, `src/api/keys.ts` a specific file.
- Member sessions need the View member sign-ins permission (list) or Sign members out (revoke); a legacy key needs `admin:*`; a `read:*` key returns `401`. `:userId` takes the `user_...` ID or the numeric user ID; free-owner members return `404`. Revoking all sessions ends the member's sessions for every team, organization, and personal use (the member stays on the team). Every revoke is audited with your API key's name as the actor.
- IP allowlist: `shadow` allows off-list requests and records them as would-deny; `enforce` refuses them while `enabled` is `true` and `entries` isn't empty. While an organization IP policy applies, `PUT` returns `400`.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/teams/admin-api (retrieved 2026-12-24)

## Related

- [Admin API: members, audit logs, usage, spend, and billing items](./admin-api.md)
- [Session management](../security/sessions.md)
- [API keys and service tokens](../security/api-keys.md)
