<!-- source: https://platform.claude.com/docs/en/api/beta/user_profiles/create, https://platform.claude.com/docs/en/api/beta/user_profiles/list, https://platform.claude.com/docs/en/api/beta/user_profiles/retrieve, https://platform.claude.com/docs/en/api/beta/user_profiles/update, https://platform.claude.com/docs/en/api/beta/user_profiles/delete, https://platform.claude.com/docs/en/api/beta/user_profiles/create_enrollment_url, https://platform.claude.com/docs/en/api/beta/user_profiles/action_urls/create / last verified: 2026-12-10 -->

# User Profiles API (beta)

Create, list, retrieve, update and delete user profiles (records of end-users or reselled companies that a platform serves through the API), and create enrollment / action URLs for a profile. These endpoints live under `/v1/user_profiles` (not `/v1/organizations`). A profile `id` (prefixed `uprof_`) is sent in the `anthropic-user-profile-id` header to attribute Messages, Message Batches or token counting requests.

## Signature / Usage

| Method | Path | Description |
|--------|------|-------------|
| GET | `/v1/user_profiles` | List User Profiles |
| POST | `/v1/user_profiles` | Create User Profile |
| GET | `/v1/user_profiles/{user_profile_id}` | Retrieve User Profile |
| POST | `/v1/user_profiles/{user_profile_id}` | Update User Profile |
| DELETE | `/v1/user_profiles/{user_profile_id}` | Delete User Profile |
| POST | `/v1/user_profiles/{user_profile_id}/enrollment_url` | Create Enrollment URL |
| POST | `/v1/user_profiles/{user_profile_id}/action_urls` | Create Action URL |

```bash
curl https://api.anthropic.com/v1/user_profiles \
    -H 'Content-Type: application/json' \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY" \
    -d '{
          "external_user_details": {
            "account_status": "active",
            "country": "US",
            "entity_type": "business",
            "onboarded_at": "2024-11-02T08:15:00Z",
            "reference_id": "user_12345"
          },
          "metadata": {},
          "name": "Example User"
        }'
```

Response (200):

```json
{
  "id": "uprof_011CZkZCu8hGbp5mYRQgUmz9",
  "access_type": "application",
  "created_at": "2026-03-15T10:00:00Z",
  "enforcement_actions": [],
  "enforcement_status": "unrestricted",
  "external_user_details": {
    "account_status": "active",
    "country": "US",
    "email_hash": null,
    "entity_type": "business",
    "name_hash": null,
    "onboarded_at": "2024-11-02T08:15:00Z",
    "reference_id": "user_12345"
  },
  "metadata": {},
  "name": "Example User",
  "policy_attestations": {},
  "programs": {
    "cyber": {
      "requirements": null,
      "status": "active",
      "tiers": {
        "a": {
          "status": "inactive"
        },
        "b": {
          "status": "inactive"
        },
        "c": {
          "status": "inactive"
        }
      }
    },
    "efs": null
  },
  "type": "user_profile",
  "updated_at": "2026-03-15T10:00:00Z"
}
```

Create Action URL:

Adapted (not in the official docs): the URL is double-quoted and variables use `${VAR}` form so an ID containing whitespace cannot add URLs or options.

```bash
curl "https://api.anthropic.com/v1/user_profiles/${USER_PROFILE_ID}/action_urls" \
    -H 'Content-Type: application/json' \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY" \
    -d '{
          "action": {
            "type": "enroll_end_user"
          }
        }'
```

Response (200):

```json
{
  "expires_at": "2026-03-15T10:15:00Z",
  "type": "user_profile_action_url",
  "url": "https://platform.claude.com/user-profiles/enrollment/M3J0bGJxZ2ppMnptbnB1"
}
```

## Options / Props

### Headers (all endpoints)

| Name | Type | Description |
|------|------|-------------|
| anthropic-version | optional string | Claude API version |
| anthropic-beta | optional array of AnthropicBeta | Beta version(s). User profile values: `user-profiles-2026-03-24`, `user-profiles-2026-08-18`, `user-profiles-2026-09-04` (legacy; send none for the current shape); `platform-efs-attestation-2026-11-05` (read or send `policy_attestations`); `user-profiles-billing-2026-10-01` (Linked billing) |
| anthropic-workspace-id | optional string | Selects the Workspace (for example `wrkspc_011CZkZaBF1tNoB5wlCeusgy`); only needed for credentials that can act on more than one Workspace; if sent for a Workspace-scoped credential it must match |

### List query parameters

| Name | Type | Description |
|------|------|-------------|
| limit | optional number (int32) | 1 to 100, default 20 |
| enforcement_status[] | optional array of `"unrestricted"` \| `"pending"` \| `"restricted"` \| `"banned"` | Only profiles with these enforcement statuses (for example, those with an open restriction or ban) |
| order | optional `"asc"` \| `"desc"` | Sort direction for the `order_by` field, default `desc` |
| order_by | optional `"created_at"` \| `"name"` | Sort field, default `created_at`; `name` ignores ASCII letter case and profiles without a name come last in either direction |
| page | optional string | Cursor from `next_page` of a previous response; omit for the first page |

List response: `data` (array of user profile) and `next_page` (string or null).

### Create / Update body parameters

| Name | Type | Description |
|------|------|-------------|
| access_type | optional `"application"` \| `"passthrough"` (update also accepts null) | `application` (default): an individual end-user; `passthrough`: a company the platform resells Claude access to. On update, replaces the stored value; omit to leave unchanged |
| name | optional string or null, 1 to 255 chars | Real-world name of the entity; for `passthrough` the company's name where known. On update replaces the stored name |
| metadata | optional map[string] | Max 16 keys, keys up to 64 chars, values up to 512 chars, values non-empty strings on create. On update: merged; keys provided overwrite, an empty string removes a key, other keys unchanged |
| external_user_details | optional object | Details as the platform states them; see below. On update each field sent replaces the stored value; once set a value cannot be cleared and `null` is rejected |
| policy_attestations | optional map of attestation key (for example `efs_edc_20261119`) to `{ type: "list", eligibility_list_id }` (`elst_...`) \| `{ type: "policy" }` | Records how the platform established an attestation; `null` for a key records nothing; only Anthropic-published keys and only platforms Anthropic approved for this; needs `platform-efs-attestation-2026-11-05`. Create and Update |
| external_id | optional string or null, 1 to 255 chars | Legacy; accepted only under `user-profiles-2026-03-24` and `user-profiles-2026-08-18`; otherwise send `external_user_details.reference_id` |
| external_user_onboarded_at | optional string (date-time) | Legacy; accepted only under `user-profiles-2026-08-18`; otherwise send `external_user_details.onboarded_at` |

`external_user_details` fields (all optional; not accepted under the legacy `user-profiles-2026-03-24` and `user-profiles-2026-08-18` headers):

| Name | Type | Description |
|------|------|-------------|
| account_status | `"active"` \| `"suspended"` \| `"blocked"` \| null | Status of the entity's account on the platform |
| country | string or null, pattern `^[A-Z]{2}$` | Country of the entity (not the platform), ISO 3166-1 alpha-2 upper case; only the form is checked |
| email_hash | string or null, 1 to 255 chars | Platform-computed hash of the email; opaque to Anthropic |
| entity_type | `"individual"` \| `"business"` \| `"non_profit"` \| `"government"` \| null | Kind of entity |
| name_hash | string or null, 1 to 255 chars | Platform-computed hash of the name; opaque to Anthropic |
| onboarded_at | string (date-time) | RFC 3339; complete timestamp no more than 1 minute in the future |
| reference_id | string or null, 1 to 255 chars | Platform's own reference; not interpreted, not enforced unique |

### User profile object (response)

| Name | Type | Description |
|------|------|-------------|
| type | `"user_profile"` | Object type |
| id | string | Prefixed `uprof_` |
| created_at | string (date-time) | RFC 3339 |
| updated_at | string (date-time) | Last modified; read the status itself rather than watching this timestamp for approvals |
| name | string or null | `null` until supplied |
| metadata | map[string] | Max 16 pairs, keys up to 64 chars, values up to 512 chars |
| enforcement_status | `"unrestricted"` \| `"pending"` \| `"restricted"` \| `"banned"` | From open enforcement actions and any identity check under review (`banned` while any open action is a ban; `pending` while a restriction an identity check can clear is open and the check is under review). Absent under `user-profiles-2026-09-04` and earlier headers |
| enforcement_actions | array | Open actions: `{ type: "restriction", id (enac_...), action ("verify" or null), expires_at, opened_at, reason }` or `{ type: "ban", id, action: null, expires_at: null, opened_at, reason }`; `reason`: `unsupported_region`, `fraud_or_abuse`, `high_harm`, `usage_policy_violation`, `account_compromise`, `unspecified`. Absent under `user-profiles-2026-09-04` and earlier headers |
| programs | object | Standing in Anthropic programs: `cyber` (`status` `active`/`pending`/`rejected`, `requirements` `{ data_retention, human_review }` or null, `tiers` `a` / `b` / `c` each `{ status: "active" \| "inactive" }`; only a retrieve gives the full answer) and `efs` (Enterprise Frontier Safeguards; `status`, `features` `data_retention_exemption` / `cmek` / `storage`; `null` in list responses). Present when no user-profiles beta header is sent |
| policy_attestations | map | Recorded attestations keyed by attestation key; send `platform-efs-attestation-2026-11-05` to read them, otherwise can be `{}` |
| trust_grants | map of `{ status: "active" \| "pending" \| "rejected" }` | Legacy: served under `user-profiles-2026-09-04` and earlier headers instead of `programs` |
| access_type | optional `"application"` \| `"passthrough"` | Absent under legacy `user-profiles-2026-03-24` |
| external_user_details | optional object | Every field present, `null` until supplied (fields as above); absent under the legacy headers |
| external_id | optional string or null | Legacy (`user-profiles-2026-03-24` / `user-profiles-2026-08-18`) |
| external_user_onboarded_at | optional string or null | Legacy (`user-profiles-2026-08-18`) |

### Other response objects

| Endpoint | Object | Fields |
|----------|--------|--------|
| Delete | `BetaDeletedUserProfile` | `type`: `"user_profile_deleted"`, `id`: string prefixed `uprof_` |
| Create Enrollment URL | `BetaUserProfileEnrollmentURL` | `type`: `"enrollment_url"`, `expires_at` (date-time), `url` (string, valid until `expires_at`) |
| Create Action URL | `BetaUserProfileActionURL` | `type`: `"user_profile_action_url"`, `expires_at` (date-time), `url` (string; anyone who holds it can open it until `expires_at`) |

Create Action URL body: `action` (required) = `{ "type": "enroll_end_user" }` (`BetaUserProfileEnrollEndUserAction`: the end-user the profile represents enrolls in a program). Path parameter `user_profile_id` (`uprof_...`) on retrieve, update, delete, enrollment_url and action_urls. Retrieve, Delete and Create Enrollment URL take no body.

## Notes

- Beta: these pages are under `/docs/en/api/beta/user_profiles/`. The official examples now send no `anthropic-beta` header and use `Authorization: Bearer $ANTHROPIC_API_KEY`; the guide examples (see the admin-api user-profiles guide) use `x-api-key`.
- Under the legacy `user-profiles-2026-03-24` / `user-profiles-2026-08-18` headers the response carries top-level `external_id` (and `external_user_onboarded_at` under `2026-08-18`) instead of `external_user_details`; without a legacy header the values live in `external_user_details.reference_id` / `.onboarded_at`.
- Without a user-profiles beta header the response carries `programs`, `enforcement_status`, `enforcement_actions`, and `policy_attestations`; under `user-profiles-2026-09-04` and earlier it carries `trust_grants` instead. A list or update response can show `programs.cyber` as `null` or not `active` for a profile that reads `active` when retrieved; `programs.efs` is `null` in lists. `updated_at` does not always move when a program status changes, so read the status itself.
- Create Enrollment URL (`/enrollment_url`) is the Claude Platform on AWS variant (guide: send `anthropic-beta: user-profiles-2026-08-18`, no body); `/action_urls` is the Claude API variant.
- Source: https://platform.claude.com/docs/en/api/beta/user_profiles/create and sibling pages listed above (retrieved 2026-12-10)

## Related

- [organizations.md](./organizations.md)
