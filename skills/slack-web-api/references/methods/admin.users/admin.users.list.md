---
source: https://docs.slack.dev/reference/methods/admin.users.list
---

# admin.users.list

Returns the users of a workspace.

## Signature / Usage

```http
POST https://slack.com/api/admin.users.list
```

| Client | Call |
| --- | --- |
| Slack CLI | `slack api admin.users.list` |
| JavaScript (Bolt) | `app.client.admin.users.list` |
| Python (Bolt) | `app.client.admin_users_list` |
| Java (Bolt) | `app.client().adminUsersList` |

Example success response:

```json
{
  "ok": true,
  "users": [
    {
      "id": "W0L3P31SP",
      "email": "john.doe@slack.com",
      "is_admin": false,
      "is_owner": false,
      "is_primary_owner": false,
      "is_restricted": false,
      "is_ultra_restricted": false,
      "is_bot": false,
      "username": "john_doe",
      "full_name": "John Doe",
      "is_active": true,
      "date_created": 1566922090,
      "deactivated_ts": 1678435283,
      "expiration_ts": 0,
      "workspaces": [
        "T123"
      ],
      "has_2fa": false,
      "has_sso": false
    }
  ]
}
```

## Options / Props

### Access

| Item | Value |
| --- | --- |
| Bot token scopes | — |
| User token scopes | `admin.users:read` |
| Plan | Enterprise plan only |
| Content types | `application/x-www-form-urlencoded`, `application/json` |
| Rate limit | Tier 4: 100+ per minute |

### Arguments

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `token` | string | yes | — | Token carrying the required scopes, sent preferably in the `Authorization` HTTP header, or else as a POST parameter. Example: `xxxx-xxxxxxxxx-xxxx`. |
| `team_id` | — | no | — | Workspace ID (`T1234`) used to limit results to that workspace. |
| `cursor` | string | no | — | Pass the previous call's `next_cursor` here to get the next page. Example: `5c3e53d5`. |
| `is_active` | boolean | no | — | `true` (default) returns active users only; `false` returns deactivated users only. |
| `include_deactivated_user_workspaces` | boolean | no | — | Applies only with an org token and no `team_id`. `true` includes in `workspaces` those where the user may be deactivated; `false` (default) lists only those where the user is active. |
| `only_guests` | boolean | no | — | Return only guests belonging to `team_id`, along with their expiration dates. |
| `include_admins` | boolean | no | — | Return only admins, without owners; add `include_owners` to get both. Not allowed with `only_guests`. |
| `include_owners` | boolean | no | — | Return only owners. Not allowed with `only_guests`. |
| `limit` | integer | no | `100` | Maximum number of users per page, up to 100. Example: `50`. |

### Method-specific errors

| Code | Meaning |
| --- | --- |
| `feature_not_enabled` | Admin APIs are not enabled for this team. |
| `include_deactivated_user_workspaces_invalid` | `include_deactivated_user_workspaces` works only with an org token and no `team_id`. |
| `invalid_arguments` | Invalid arguments were passed. |
| `invalid_auth` | Authorization for this request failed. |
| `invalid_cursor` | Slack failed to validate the cursor. |
| `team_not_found` | No team was found for `team_id`. |

## Notes

- Admin API: the `admin.*` scope comes through OAuth V2, and an Enterprise admin or Owner must install the app on the entire organization, not on a single workspace. Such tokens act across the whole organization.
- An installing Org Admin or Owner needs the Channel Management role with access to both Public channels and Private channels; otherwise installation fails with `not_allowed`.
- Install setup: handle the OAuth 2 flow, add the scope under OAuth & Permissions, activate public distribution, then open the sharable URL and choose the organization in the upper-right dropdown.
- Team-or-org admin role IDs: Analytics `Rl0L`, Audit Logs `Rl0C`, Channel Admin `Rl01`, Channel Manager `Rl0A`, Conversation `Rl05`, Role `Rl02`, Slack Platform Developer `Rl0B`, User `Rl03`. These roles are assigned by Org Owners and Org Admins on Enterprise plans.
- Org-only role IDs: DLP `Rl09`, Exports `Rl0F`, Integrations Manager `Rl0D`, Legal Holds `Rl04`, Message Activity Manager `Rl0E`, Sales `Rl0G`, Security `Rl0J`, Workflow `Rl0K`.
- Fields of each returned entry are described in the user object reference.
- A `—` in the Type column means the official page lists no type.
- Also returns the shared codes in [common errors](../../basics/common-errors.md).

## Related

- [admin.users methods](./README.md)
- [Scopes](../../scopes/README.md)
