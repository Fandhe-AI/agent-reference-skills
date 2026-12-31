---
source:
  - https://docs.slack.dev/admins/legal-holds-api
  - https://docs.slack.dev/reference/legal-holds-api-reference
---

# Legal Holds API

Methods to create, edit and release legal holds and manage custodians in an Enterprise org, without access to the preserved content.

## Signature / Usage

`POST https://slack.com/api/<method>`; send arguments as `application/x-www-form-urlencoded`. Argument values for `admin.legalHold.entities.add` (shown as JSON):

```json
{
  "token": "xxxx-xxxxxxxxx-xxxx",
  "policy_id": "H01RR4604RZ",
  "entities": [
    {
      "entity_type": "USER",
      "entity_id": "W8V90M2U9"
    }
  ]
}
```

Policy object returned by the policy methods:

```json
{
  "ok": true,
  "policy": {
    "id": "H01RR4604RZ",
    "team_id": "E81A4BN3H",
    "creator_id": "WKUNKUXSL",
    "name": "First Policy",
    "description": "",
    "restrictions": [
      "NO_RESTRICTION"
    ],
    "status": "RELEASED",
    "date_created": 1616084896,
    "date_updated": 1616518337,
    "date_released": 1616518337,
    "date_policy_start": 0,
    "date_policy_end": 0
  }
}
```

## Options / Props

| Method | Scope | Arguments besides `token` |
| --- | --- | --- |
| `admin.legalHold.policies.create` | `admin.legal_holds:write` | `name` (required, unique), `description`, `policy_start_date`, `policy_end_date`, `restrictions` |
| `admin.legalHold.policies.set` | `admin.legal_holds:write` | `policy_id` (required), `name`, `description` |
| `admin.legalHold.policies.info` | `admin.legal_holds:read` | `policy_id` (required) |
| `admin.legalHold.policies.list` | `admin.legal_holds:read` | `cursor`, `limit` (default and max `1000`), `status` (`ACTIVE`, `RELEASED`) |
| `admin.legalHold.policies.release` | `admin.legal_holds:write` | `policy_id` (required) |
| `admin.legalHold.policies.activate` | `admin.legal_holds:write` | `policy_id` (required) |
| `admin.legalHold.entities.add` | `admin.legal_holds:write` | `policy_id`, `entities` (both required) |
| `admin.legalHold.entities.list` | `admin.legal_holds:read` | `policy_id` (required), `cursor`, `limit` (default and max `1000`), `include_deleted` (default `false`) |
| `admin.legalHold.entities.remove` | `admin.legal_holds:write` | `policy_id`, `ids` (both required) |

| Value | Meaning |
| --- | --- |
| `restrictions`: `NO_RESTRICTION` | Holds all relevant conversations (omit the argument to get this) |
| `restrictions`: `ONLY_DMS` | Direct message channels only |
| `entity_type`: `USER` | Data the user wrote or could see, including conversations since left |

Response fields: policy `date_policy_start` / `date_policy_end`; list `policies`, `policy_total_count`, `response_metadata.next_cursor`; add `created_entities`, `failed_entities`; entity `id` (`He...`), `entity_type`, `entity_id`, `date_created`, `date_deleted`; remove `failed_ids`.

| Error | Cause |
| --- | --- |
| `invalid_cursor` | Use only a returned `next_cursor` |
| `legal_hold_not_found` | Unknown policy ID |
| `released_policy_edit_not_allowed` | Released policies are read-only |
| `too_many_entities` | Too many in one request |
| `max_active_entities_reached` | Policy limit of 1000 entities |
| `unknown_method` | Also seen when the token lacks the legal holds scopes |

## Notes

- Enterprise plan; install at the org level with an Owner account, ideally a dedicated one. The token is revoked if the installer is deactivated or stops being an Org Owner.
- Third-party apps with these scopes need Slack Marketplace distribution approval before customers can install them. Partners ship one app; on-prem deployments also use one app (add redirect URIs per instance for hybrid setups).
- Scopes are granted at enterprise level; changing scopes requires reinstalling. Have the Org Owner sign in to the org in the browser before OAuth.
- New policies are `ACTIVE`. `policy_start_date` / `policy_end_date` (Unix time) cannot be changed later; omit them to hold all history and until release.
- `set`, `entities.add` and `entities.remove` apply only to active policies. Released policies stop holding data; `activate` restores them.
- At most 100 entities per add or remove call, 1000 active entities per policy. `ids` are entity IDs from `entities.list`.
- Slack Connect channels are not supported; their messages follow the sender org's retention.
- Source inconsistencies: the scope table spells methods `admin.legalHolds.*` but method sections and URLs use `admin.legalHold.*`; the error text cites `admin.legalHolds:*` scopes; `policies.info` describes `policy_id` as the policy to activate.

## Related

- [Legal hold audit actions](./audit-actions-apps-content.md)
