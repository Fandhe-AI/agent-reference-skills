---
source: https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api
---

# Organization API: members and sessions

Read organization membership, list the linked teams, move members between the teams linked to your organization, and manage members' sign-in sessions. Enterprise only; Organization API key (Basic auth).

## Signature / Usage

`GET /organizations/members` (paginated), returns each member's organization role plus every linked-team assignment:

```bash
curl -X GET "https://api.cursor.com/organizations/members?page=1&pageSize=50" \
  -u YOUR_ORGANIZATION_API_KEY:
```

Response:

```json
{
  "members": [
    {
      "id": 12345,
      "email": "developer@company.com",
      "name": "Alex",
      "organizationRole": "member",
      "teams": [
        { "teamId": 7, "teamName": "Platform", "teamSlug": "platform", "teamRole": "member" },
        { "teamId": 8, "teamName": "Mobile", "teamSlug": "", "teamRole": "owner" }
      ]
    },
    {
      "id": 12346,
      "email": "admin@company.com",
      "name": "Sam",
      "organizationRole": "admin",
      "teams": [
        { "teamId": 7, "teamName": "Platform", "teamSlug": "platform", "teamRole": "owner" }
      ]
    }
  ],
  "pagination": {
    "page": 1,
    "pageSize": 50,
    "totalCount": 2,
    "totalPages": 1,
    "hasNextPage": false,
    "hasPreviousPage": false
  }
}
```

`GET /organizations/teams` (paginated), lists every linked team:

```bash
curl -X GET "https://api.cursor.com/organizations/teams?page=1&pageSize=50" \
  -u YOUR_ORGANIZATION_API_KEY:
```

`POST /organizations/team-memberships/sync`:

```bash
curl -X POST https://api.cursor.com/organizations/team-memberships/sync \
  -u YOUR_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "organizationId": "org_abc123",
    "users": [
      { "userId": 12345, "teamIds": [7, 8] },
      { "userId": "user_abc123", "destinationTeamId": 8 }
    ]
  }'
```

Response:

```json
{
  "results": [
    {
      "userId": 12345,
      "teamIds": [7, 8],
      "status": "success"
    },
    {
      "userId": "user_abc123",
      "teamIds": [8],
      "destinationTeamId": 8,
      "status": "success"
    }
  ],
  "successCount": 2,
  "errorCount": 0
}
```

`GET /organizations/members/:userId/sessions`:

```bash
curl -X GET "https://api.cursor.com/organizations/members/12345/sessions?limit=50" \
  -u YOUR_ORGANIZATION_API_KEY:
```

`POST /organizations/members/:userId/sessions/revoke` (one session):

```bash
curl -X POST https://api.cursor.com/organizations/members/12345/sessions/revoke \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "sessionId": "sess_web_8f2c41",
    "type": "web"
  }'
```

Revoke all sessions (signs the member out everywhere):

```bash
curl -X POST https://api.cursor.com/organizations/members/12345/sessions/revoke \
  -u YOUR_ORGANIZATION_API_KEY: \
  -H "Content-Type: application/json" \
  -d '{
    "allSessions": true
  }'
```

## Options / Props

### Endpoints

| Method | Path | Scope |
| --- | --- | --- |
| GET | `/organizations/members` | `members:read` (or `members:*`, `admin:*`) |
| GET | `/organizations/teams` | `organization.teams.read` (or legacy `members:read`, `members:*`, `admin:*`) |
| POST | `/organizations/team-memberships/sync` | `members:*` |
| GET | `/organizations/members/:userId/sessions` | `members:*` (View member sign-ins permission) |
| POST | `/organizations/members/:userId/sessions/revoke` | `members:*` (Sign members out permission) |

### List members: query parameters

| Name | Type | Description |
| --- | --- | --- |
| `page` | number | Page number (1-indexed). Defaults to the first page. |
| `pageSize` | number | Members per page. Capped at 200; larger values are clamped to 200. |
| `teamId` | number | Return only members of this team. A team that isn't linked to the organization returns an empty page. |
| `userId` | number \| string | Return only this user. Accepts the numeric user ID or the encoded `user_…` ID that `GET /teams/members` returns. |

Response fields: `members[]` with `id` (number; the team `GET /teams/members` endpoint returns the same user as an encoded `user_…` ID, so the two don't match as strings), `email`, `name`, `organizationRole` (`admin` or `member`, distinct from each team's `teamRole`), `teams[]` (`teamId`, `teamName`, `teamSlug` (empty string when the team has no slug), `teamRole`, e.g. `member`, `owner`); and `pagination` (`page`, `pageSize`, `totalCount`, `totalPages`, `hasNextPage`, `hasPreviousPage`).

### List teams

`page` (default `1`) and `pageSize` (default `50`, capped at 200). Response: `teams[]` (`teamId`, `teamName`, `teamSlug`), sorted by name then ID, plus `pagination` like the member list. Rate limit 20 requests per minute per organization. Pass the returned `teamId` wherever an Organization API route takes a team ID.

### Sync: request body

| Name | Type | Description |
| --- | --- | --- |
| `organizationId` | string, required | Public organization ID (for example `org_abc123`). Must match the organization of the API key. |
| `users` | array, required | Non-empty list, at most 500 entries per request. Each entry has a user ID and exactly one team field. |
| `users[].userId` | number \| string | Numeric user ID as a JSON integer (`12345`) or encoded `user_…` ID string (`"user_abc123"`). |
| `users[].teamIds` | number[] | The complete set of org-linked team IDs the user should belong to afterwards; reconciled to exactly this set (teams not listed are removed). At most 100 teams per entry. |
| `users[].destinationTeamId` | number | Single team; same as `teamIds: [NNN]`. Must be linked to the organization. |

Response: `results[]` (one per entry, in order: `userId`, resolved `teamIds`, `status` of `success` or `error` with `errorMessage`; entries sent with `destinationTeamId` also echo it), `successCount`, `errorCount`.

### Sessions

| Name | Type | Description |
| --- | --- | --- |
| `userId` (path) | number \| string, required | Numeric user ID or encoded `user_…` ID. |
| `limit` (query) | number | Sessions per page, 1 to 100; defaults to `50`. Outside that range returns `400`. |
| `cursor` (query) | string | `nextCursor` from the previous page; omit to start from the newest session. |
| `sessionId` (body) | string | Session to revoke; required with `type`. |
| `type` (body) | string | `client`, `web`, `mobile`, or `grok_bot_mobile`; required with `sessionId`. |
| `allSessions` (body) | boolean | `true` revokes every session; send on its own. |

List response: `sessions[]` (`sessionId`, `type` (or `unknown`), `createdAt`, `expiresAt`, `lastActiveAt`, `lastIp`, `lastLocation`, `clientType` such as `Web`, `Desktop IDE`, `Desktop app`, `TUI`, `Mobile app`, `Grok Bot`; the last-activity fields are omitted when no activity is recorded) and `nextCursor` (`null` on the last page). Revoke response: `revokedCount`.

### Member session errors

| Status | When |
|--------|------|
| `400` | Malformed `userId`, `limit`, `cursor`, or request body |
| `401` | Invalid API key, or the key is missing the permission or scope the route needs |
| `404` | The user isn't a current member of your organization (`Organization member not found`), or the session to revoke doesn't exist or has already ended (`Session not found`) |
| `429` | Rate limit exceeded. The response includes a `Retry-After: 60` header |

## Notes

- Sync: provide exactly one of `teamIds` or `destinationTeamId` per entry. The user must already be an organization member and every team must be linked to the organization. One entry failing doesn't fail the others: check each result's `status`. To keep a user on a current team while adding another, list both (for example `[oldTeamId, newTeamId]`). Per-row failure messages include `Invalid userId`, `Invalid destinationTeamId`, `Team is not linked to this organization`, `User is not a member of this organization`, `User not found` (HTTP 200).
- Request-level errors use HTTP 401, 403, or 400 with `{ "code": "error", "message": "…" }` (for example `Invalid Organization API Key`, `Organization API key missing required scope: members:*`, `Not authorized` when `organizationId` isn't the key's organization, `Request body is required`, `organizationId is required`, `users must be a non-empty array`, `users must not contain more than 500 moves`). A missing organization returns 404 `{ "error": "Organization not found" }`.
- Revoking all sessions signs the member out everywhere (their whole Grok Build account, every team and organization and personal use); they keep organization membership and can sign in again. Mixing the two revoke forms, adding other fields, or sending `allSessions: false` returns `400`.
- Session routes are rate limited to 20 requests per minute per organization; every revoke is recorded in the audit log with the API key's name as the actor. The list route is cursor-based.
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Source: https://docs.grok.com/build/agents-window/account/organizations/organization-admin-api (retrieved 2026-12-24)

## Related

- [Organization API overview](./organization-api-overview.md)
- [Organization API: groups](./organization-api-groups.md)
- [Team Admin API](./admin-api.md)
