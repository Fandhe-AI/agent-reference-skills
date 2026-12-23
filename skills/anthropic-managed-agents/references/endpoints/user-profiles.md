<!-- source: https://platform.claude.com/docs/en/api/beta/user_profiles/create , https://platform.claude.com/docs/en/api/beta/user_profiles/list , https://platform.claude.com/docs/en/api/beta/user_profiles/retrieve , https://platform.claude.com/docs/en/api/beta/user_profiles/update , https://platform.claude.com/docs/en/api/beta/user_profiles/delete , https://platform.claude.com/docs/en/api/beta/user_profiles/create_enrollment_url , https://platform.claude.com/docs/en/api/beta/user_profiles/action_urls/create , https://platform.claude.com/docs/en/api/beta/user_profiles/eligibility_lists/list , https://platform.claude.com/docs/en/api/beta/user_profiles/eligibility_lists/retrieve , https://platform.claude.com/docs/en/api/beta/user_profiles/eligibility_lists/download , https://platform.claude.com/docs/en/api/beta/user_profiles/providers / last verified: 2026-12-23 -->

# User Profiles API

A `user_profile` represents the end customer behind a platform's API usage (for trust, verification, and policy attestations).

## Signature / Usage

| Method | Path | Description |
|--------|------|-------------|
| POST | `/v1/user_profiles` | Create User Profile |
| GET | `/v1/user_profiles` | List User Profiles |
| GET | `/v1/user_profiles/{user_profile_id}` | Get User Profile |
| POST | `/v1/user_profiles/{user_profile_id}` | Update User Profile |
| DELETE | `/v1/user_profiles/{user_profile_id}` | Delete User Profile (stop sending its ID first) |
| POST | `/v1/user_profiles/{user_profile_id}/action_urls` | Create an action URL to the Verification Portal (Claude API) |
| POST | `/v1/user_profiles/{user_profile_id}/enrollment_url` | Create Enrollment URL (for Claude Platform on AWS; on the Claude API use an action URL) |
| GET | `/v1/user_profiles/eligibility_lists` | List versions of the eligibility list named by `policy` |
| GET | `/v1/user_profiles/eligibility_lists/{eligibility_list_id}` | Get one version |
| GET | `/v1/user_profiles/eligibility_lists/{eligibility_list_id}/content` | Download the version's file |
| GET | `/v1/user_profiles/{user_profile_id}/providers/google/data_controls` | Get Google-managed data controls |
| POST | `/v1/user_profiles/{user_profile_id}/providers/google/data_controls` | Update Google-managed data controls |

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

Action URL for enrollment:

Adapted (not in the official docs): the URL is quoted so that the shell does not split or expand the variable's value.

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

## Options / Props

### Body parameters (Create)

| Name | Type | Description |
|------|------|-------------|
| `access_type` | `optional "application" \| "passthrough"` | `application` (default): an individual end user of the platform's product. `passthrough`: a company the platform resells Claude access to. |
| `external_user_details` | `optional object` | `account_status` (`active` / `suspended` / `blocked`), `country`, `email_hash`, `entity_type` (`individual` / `business` / `non_profit` / `government`), `name_hash`, `onboarded_at`, `reference_id`. Stated by the platform; not verified by Anthropic. |
| `metadata` | `optional map[string]` | Max 16 keys (≤64 chars), values ≤512 chars and non-empty. |
| `name` | `optional string \| null` (1-255) | Real-world name of the entity (for `passthrough`, the company's name where known). |
| `policy_attestations` | `optional map` | Keyed by an attestation key that Anthropic has published (for example `efs_edc_20261119`); any other key is rejected. Each entry is `{"type": "list", "eligibility_list_id": "elst_..."}` or `{"type": "policy"}` (only platforms approved to apply the definition themselves). Needs the `platform-efs-attestation-2026-11-05` beta header, and only platforms that Anthropic has approved can send it. |

### Query parameters (List)

| Name | Type | Description |
|------|------|-------------|
| `enforcement_status[]` | `optional array` (`unrestricted` / `pending` / `restricted` / `banned`) | Return only profiles with one of these statuses; repeat to match any. A page may then hold fewer than `limit` profiles, or none, and still carry `next_page`: only a null `next_page` means the listing is complete. Rejected under the `user-profiles-2026-09-04` and earlier beta headers. |
| `limit` | `optional number` | Page size. |
| `order` | `optional "asc" \| "desc"` | Sort direction for `order_by`. Defaults to `desc`. |
| `order_by` | `optional "created_at" \| "name"` | Sort field. Defaults to `created_at`. |
| `page` | `optional string` | Page cursor. |

### Body parameters (Update)

`POST /v1/user_profiles/{user_profile_id}` changes only what you send. `access_type`, `name`, and each field of `external_user_details` replace the stored value when present (a set `external_user_details` value cannot be cleared). `policy_attestations` needs the same beta header and approval as on Create; its entries replace the stored value whole, a key sent with `null` is withdrawn, and keys not provided are left unchanged. `metadata` is merged into the stored map: provided keys overwrite existing values, a key set to an empty string is removed, and keys not provided are left unchanged (maximum 16 keys, keys up to 64 characters, values up to 512 characters).

### Response object `BetaUserProfile`

`id` (`uprof_`), `type` (`user_profile`), `access_type`, `name`, `metadata`, `external_user_details`, `policy_attestations`, `programs`, `enforcement_status`, `enforcement_actions`, `created_at`, `updated_at`. Without the `platform-efs-attestation-2026-11-05` beta header, `policy_attestations` can be `{}` whatever the profile holds.

### URL objects

Action URL (`user_profile_action_url`) and enrollment URL (`enrollment_url`) return `url` and `expires_at`. Anyone who holds an action URL can open it until it expires.

### Eligibility lists

Only platforms that Anthropic has approved can call these; send `anthropic-beta: platform-efs-attestation-2026-11-05`. Each version is complete, is one file, and never changes. Compare a downloaded file's length and SHA-256 with `file.size_bytes` and `file.sha256`. A retired file returns `eligibility_list_file_retired` (404): list again and download the newest.

## Notes

- Adapted from the official docs: URLs that contain a shell variable are quoted (the official examples leave them unquoted).
- With `anthropic-version: 2026-10-21`, the official examples send no user-profiles beta header. They send the API key as `Authorization: Bearer`, where most other examples in this skill use `X-Api-Key`.
- The `user-profiles-2026-03-24` and `user-profiles-2026-08-18` beta headers are legacy: they take a top-level `external_id` (and, under the second, `external_user_onboarded_at`) instead of `external_user_details`.
- Google-managed data controls (encryption keys and storage buckets for Claude on Google Cloud's Agent Platform, with each region's status) are in beta and require `google-managed-data-controls-2026-09-01`.
- Source: the API reference pages listed above (fetched 2026-12-23).

## Related

- [agents.md](./agents.md)
- [deployments.md](./deployments.md)
