<!-- source: https://platform.claude.com/docs/en/api/organization/workspaces, https://platform.claude.com/docs/en/api/organization/workspaces/list, https://platform.claude.com/docs/en/api/organization/workspaces/retrieve, https://platform.claude.com/docs/en/api/organization/workspaces/create, https://platform.claude.com/docs/en/api/organization/workspaces/update, https://platform.claude.com/docs/en/api/organization/workspaces/archive, https://platform.claude.com/docs/en/api/organization/workspaces/members/add, https://platform.claude.com/docs/en/api/organization/workspaces/members/list, https://platform.claude.com/docs/en/api/organization/workspaces/members/retrieve, https://platform.claude.com/docs/en/api/organization/workspaces/members/update, https://platform.claude.com/docs/en/api/organization/workspaces/members/remove, https://platform.claude.com/docs/en/api/organization/workspaces/rate_limits/list, https://platform.claude.com/docs/en/api/organization/workspaces/service_accounts/list, https://platform.claude.com/docs/en/api/organization/workspaces/service_accounts/retrieve, https://platform.claude.com/docs/en/api/organization/workspaces/service_accounts/add, https://platform.claude.com/docs/en/api/organization/workspaces/service_accounts/update, https://platform.claude.com/docs/en/api/organization/workspaces/service_accounts/remove / last verified: 2026-12-23 -->

# Workspaces Admin API

Manage Workspaces, their Members, workspace-level rate-limit overrides, and Service Account memberships within Workspaces.

## Signature / Usage

| Method | Path | Description |
|--------|------|-------------|
| GET | `/v1/organizations/workspaces` | List Workspaces |
| GET | `/v1/organizations/workspaces/{workspace_id}` | Get Workspace |
| POST | `/v1/organizations/workspaces` | Create Workspace |
| POST | `/v1/organizations/workspaces/{workspace_id}` | Update Workspace |
| POST | `/v1/organizations/workspaces/{workspace_id}/archive` | Archive Workspace |
| POST | `/v1/organizations/workspaces/{workspace_id}/members` | Create Workspace Member |
| GET | `/v1/organizations/workspaces/{workspace_id}/members` | List Workspace Members |
| GET | `/v1/organizations/workspaces/{workspace_id}/members/{user_id}` | Get Workspace Member |
| POST | `/v1/organizations/workspaces/{workspace_id}/members/{user_id}` | Update Workspace Member |
| DELETE | `/v1/organizations/workspaces/{workspace_id}/members/{user_id}` | Delete Workspace Member |
| GET | `/v1/organizations/workspaces/{workspace_id}/rate_limits` | List Workspace Rate Limits |
| POST | `/v1/organizations/workspaces/{workspace_id}/rate_limits/{rate_limit_id}` | Set Workspace Rate Limits |
| GET | `/v1/organizations/workspaces/{workspace_id}/service_accounts` | List Service Account Workspace Members |
| GET | `/v1/organizations/workspaces/{workspace_id}/service_accounts/{service_account_id}` | Get Service Account Workspace Member |
| POST | `/v1/organizations/workspaces/{workspace_id}/service_accounts` | Create Service Account Workspace Member |
| POST | `/v1/organizations/workspaces/{workspace_id}/service_accounts/{service_account_id}` | Update Service Account Workspace Member |
| DELETE | `/v1/organizations/workspaces/{workspace_id}/service_accounts/{service_account_id}` | Delete Service Account Workspace Member |

```bash
curl https://api.anthropic.com/v1/organizations/workspaces \
    -H 'Content-Type: application/json' \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY" \
    -d '{
          "name": "Workspace Name",
          "display_color": "#6C5BB9",
          "external_key_id": "ekey_01SDCCSbTxrXDpWc1phhtcfK",
          "tags": {
            "env": "prod",
            "team": "platform"
          },
          "user_profile_id": "uprof_01SDCCSbTxrXDpWc1phhtcfK"
        }'
```

## Options / Props

### Query Parameters (List Workspaces)

| Name | Type | Description |
|------|------|-------------|
| after_id / before_id | optional string | Pagination cursors |
| ids[] | optional array of string | Only Workspaces with these IDs (at most 100); `include_archived` and `include_default` still apply; IDs the caller cannot list are left out |
| include_archived | optional boolean | Include archived Workspaces |
| include_default | optional boolean | Include the organization's default Workspace (default `false`) |
| user_profile_ids[] | optional array of string | Only Workspaces with one of these user profiles (`uprof_...`) attached; at most 10; `before_id` is not accepted with this filter (page forward with `after_id`) |
| limit | optional number | Default `20`, range `1`-`1000` |

### Body Parameters (Create Workspace)

| Name | Type | Description |
|------|------|-------------|
| name | string | Name of the Workspace |
| data_residency | optional object | `allowed_inference_geos` (`"global"`\|`"us"`\|`"unrestricted"`, default `"unrestricted"`), `default_inference_geo` (`"global"`\|`"us"`, default `"global"`), `workspace_geo` (`"us"`, default `"us"`, immutable after creation) |
| external_key_id | optional string | CMEK configuration ID. Requires CMEK enabled for org. Write-once once attached |
| tags | optional map[string] | User-defined key-value tags, keys may not begin with `anthropic` |
| display_color | optional string or null | Hex color (`^#[0-9A-Fa-f]{6}$`) shown in the Console |
| user_profile_id | optional string or null | User profile (`uprof_...`) to attach; every inference request through the Workspace must then name it. Cannot be replaced or removed later (resending the same ID changes nothing), the profile cannot be deleted until every Workspace that has it is archived, it cannot be set where the External Key is not bound to the same profile, and the default Workspace cannot have one |

### Body Parameters (Update Workspace)

Same as Create minus `workspace_geo` (immutable); all fields optional (`name`, `data_residency.allowed_inference_geos`, `data_residency.default_inference_geo`, `external_key_id`, `tags`, `display_color`, `user_profile_id`).

### Workspace object

| Name | Type | Description |
|------|------|-------------|
| id | string | ID of the Workspace |
| archived_at | string | RFC 3339 datetime archived, or null |
| compartment_id | string | Encryption compartment identifier (for AWS CMEK key-policy conditions) |
| created_at | string | RFC 3339 datetime created |
| data_residency | object | `allowed_inference_geos`, `default_inference_geo`, `workspace_geo` |
| display_color | string | Hex color code in Console |
| external_key_id | string or null | CMEK configuration ID |
| name | string | Name of the Workspace |
| user_profile_id | string or null | Attached user profile, or null |
| tags | map[string] | User-defined tags |
| type | `"workspace"` | Object type |

### Workspace Members

Path: `workspace_id`, and `user_id` for member-scoped operations.

Body Parameters (Create/Update Member):

| Name | Type | Description |
|------|------|-------------|
| user_id | string | ID of the User (Create only) |
| workspace_role | `"workspace_admin"` \| `"workspace_developer"` \| `"workspace_restricted_developer"` \| `"workspace_user"` | Role to assign. Cannot be `"workspace_billing"` on create/update |

WorkspaceMember object:

| Name | Type | Description |
|------|------|-------------|
| type | `"workspace_member"` | Object type |
| user_id | string | User ID |
| workspace_id | string | Workspace ID |
| workspace_role | string | Same values as the body parameter; adds `"workspace_billing"` as a possible read value |

Delete response:

| Name | Type | Description |
|------|------|-------------|
| type | `"workspace_member_deleted"` | Object type |
| user_id | string | User ID |
| workspace_id | string | Workspace ID |

### Workspace Rate Limits

Query Parameters (List):

| Name | Type | Description |
|------|------|-------------|
| group_type | optional `"batch"` \| `"files"` \| `"model_group"` \| `"skills"` \| `"token_count"` \| `"web_search"` | Filter by group type |
| include_inherited | optional boolean | Default `false`; also list limiter values inherited from the organization, including groups with no workspace override |
| limit | optional number | `1`-`1000`; omitted returns all in one page |
| page | optional string | Cursor |

Returns `data: array` of WorkspaceRateLimit, plus `next_page`.

WorkspaceRateLimit object:

| Name | Type | Description |
|------|------|-------------|
| type | `"workspace_rate_limit"` | Object type |
| group | discriminated union | Same as in `rate-limits.md` (ModelGroup / BatchGroup / TokenCountGroup / FilesGroup / SkillsGroup / WebSearchGroup) |
| limits | array of `{ type, org_limit, source, value }` | `source` is `{ type: "workspace" }` (override stored) or `{ type: "organization" }` (inherited; listed only with `include_inherited=true`, `value` equals `org_limit`) |
| models | array | Models in the group |
| rate_limit_id | string | ID |
| workspace_id | string | Workspace ID |
| group_type | string | Deprecated (always equal to `group.type`) and not returned with `anthropic-version: 2026-10-21` |

By default only overridden groups/limiters are listed (see `rate-limits.md`).

### Set Workspace Rate Limits

`POST /v1/organizations/workspaces/{workspace_id}/rate_limits/{rate_limit_id}` sets or clears overrides for one rate-limit group. `rate_limit_id` is the `id` of the organization's entry for the group (or the `rate_limit_id` of the workspace list entry). Returns the group's `WorkspaceRateLimit` with the change applied.

| Name | Type | Description |
|------|------|-------------|
| limits | array of `{ type, value }` (1 to 16) | Integer `value` (0 or greater) sets the override; `null` clears it; types not named keep their value |
| limits[].type | `"requests_per_minute"` \| `"input_tokens_per_minute"` \| `"input_tokens_per_minute_cache_aware"` \| `"output_tokens_per_minute"` \| `"tokens_per_minute"` \| `"tokens_per_day"` \| `"tool_uses_per_second"` \| `"fast_itpmca"` \| `"fast_otpm"` | Accepted types depend on `group.type`: `model_group` all except `tool_uses_per_second`; `web_search` only `tool_uses_per_second`; `batch` only `requests_per_minute` |

Adapted (not in the official docs): the URL is double-quoted and variables use `${VAR}` form so an ID containing whitespace cannot add URLs or options.

```bash
curl "https://api.anthropic.com/v1/organizations/workspaces/${WORKSPACE_ID}/rate_limits/${RATE_LIMIT_ID}" \
    -H 'Content-Type: application/json' \
    -H 'anthropic-version: 2026-10-21' \
    -H "Authorization: Bearer $ANTHROPIC_API_KEY" \
    -d '{
          "limits": [
            {
              "type": "fast_itpmca",
              "value": 0
            }
          ]
        }'
```

### Service Account Workspace Members

Path: `workspace_id`, and `service_account_id` for member-scoped operations.

Body Parameters (Create/Update):

| Name | Type | Description |
|------|------|-------------|
| service_account_id | string | Create only |
| workspace_role | `"workspace_admin"` \| `"workspace_developer"` \| `"workspace_restricted_developer"` \| `"workspace_user"` | Service accounts cannot hold `"workspace_billing"` |

Returns:

| Name | Type | Description |
|------|------|-------------|
| created_by_actor_id | string | Creator actor |
| implicit | boolean | Implicit membership flag |
| service_account_id | string | Service account ID |
| type | `"service_account_workspace_member"` | Object type |
| workspace_id | string | Workspace ID |
| workspace_role | string | Role |

Delete response:

| Name | Type | Description |
|------|------|-------------|
| service_account_id | string | Service account ID |
| type | `"service_account_workspace_member_deleted"` | Object type |
| workspace_id | string | Workspace ID |

## Notes

- Requires an Admin API key (`sk-ant-admin...`) for most operations, except Create/Update/Delete Service Account Workspace Member which require an OAuth bearer or Console session (Admin API keys not accepted).
- Set Workspace Rate Limits: a value above the organization's limit is stored but the lower of the two is enforced; changes take effect within about an hour; the request is validated as a whole first (a 400 changes nothing), then entries apply one at a time. Not available on Claude Platform on AWS.
- Source: https://platform.claude.com/docs/en/manage-claude/rate-limits-api#set-workspace-rate-limits (retrieved 2026-12-10)
- Errors (`error.details.error_code`): 400 `external_key_validation_failed`, `external_key_validation_timed_out` (wait and resend), `key_profile_mismatch` (key and Workspace must have the same user profile, or both none), `user_profile_not_found`, `workspace_policy_violation` (breaks the organization's Workspace Policy; the message names the rule), `baa_confirmation_required` (the organization's BAA does not cover Enterprise Frontier Safeguards, so nothing changed; use the Claude Console), `storage_profile_mismatch`, `user_profile_cleared` (a deleted user profile was removed from the Workspace and cannot be attached again; create a new Workspace), `workspace_member_limit_exceeded`; 409 `external_key_changed` (resend), `storage_attached_during_archive` (the Workspace was archived but External Storage attached during the archive is still attached; archive again as a caller with `data-controls:external-storage:attach`); 503 `workspace_created_incomplete` (do not resend the create; the message says what to do with the Workspace) and `change_outcome_unknown` (resend the same request); 403 `sandbox_egress_restricted`.
- Source: https://platform.claude.com/docs/en/api/organization/workspaces/create (retrieved 2026-12-23; sibling pages retrieved 2026-12-10)
- With `anthropic-version: 2026-10-21`, rate-limit entries no longer return `group_type`; use `group.type`. The `group_type` query parameter is not affected. Source: https://platform.claude.com/docs/en/api/versioning (retrieved 2026-12-23)
- Archived workspaces return 400 for most sub-resource operations.
- Every service account has an implicit `workspace_user` membership in the default workspace; it cannot be removed, only superseded by an explicit membership.
- Deleting a service account's explicit default-workspace membership reverts it to the implicit `workspace_user` membership; removal is idempotent (returns 200 even if already removed).

## Related

- [users.md](./users.md)
- [service-accounts.md](./service-accounts.md)
- [rate-limits.md](./rate-limits.md)
- [spend-limits.md](./spend-limits.md)
