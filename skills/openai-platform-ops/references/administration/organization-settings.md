# Organization Settings

With an Admin API key you can read and update the organization's profile, choose which optional service tiers projects can use, and control creation of user-owned project API keys and service account API keys. The same settings are exposed through the OpenAI CLI, supported SDKs and the OpenAI Terraform provider.

## Signature / Usage

Update which optional service tiers requests in the organization can use (requires `organization.read` and `organization.write`):

```bash
curl https://api.openai.com/v1/organization/service_tier_settings \
    -H 'Content-Type: application/json' \
    -H "Authorization: Bearer $OPENAI_ADMIN_KEY" \
    -d '{
          "enabled_tiers": "all"
        }'
```

Update which project-attached key types can be created (omitted key types retain their current policy):

```bash
curl https://api.openai.com/v1/organization/api_key_settings \
    -H 'Content-Type: application/json' \
    -H "Authorization: Bearer $OPENAI_ADMIN_KEY" \
    -d '{
          "creation": {
            "user_owned_project_keys": {
              "allowed": true
            }
          }
        }'
```

## Options / Props

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/v1/organization` | GET | Retrieve the organization bound to the Admin API key (requires `organization.read`) |
| `/v1/organization` | POST | Update the organization (requires `organization.write`) |
| `/v1/organization/service_tier_settings` | GET / POST | Retrieve / update organization service tier settings |
| `/v1/organization/api_key_settings` | GET / POST | Retrieve / update the policy for creating new project-attached keys |
| `/v1/organization/projects/{project_id}/service_tier_settings` | GET / POST | Project default and enabled service tiers |

| Field | Type | Description |
|-------|------|-------------|
| `title` (POST `/organization`) | string | Display name, 1 to 96 characters with at least one non-whitespace character |
| `description` (POST `/organization`) | string | Organization description; send an empty string to clear it |
| `enabled_tiers` | `"all"` or array of `"flex"` / `"fast"` / `"ultrafast"` | Additional tiers requests can use. `"all"` allows current and future tiers; `[]` allows only Standard. Project settings and tier eligibility still apply |
| `creation.service_account_keys.allowed` | boolean | Whether new service account keys can be created |
| `creation.user_owned_project_keys.allowed` | boolean | Whether new user-owned project keys can be created |
| `default` (project settings) | `"standard"` / `"fast"` / `"scale"` | Default tier for requests that omit `service_tier` or use `auto` |

## Notes

- The organization profile response contains `id`, `created_at`, `description`, `name` (the organization slug), `object`, `personal` and `title` (the display name).
- `creation` in the API key settings response is `null` when governance is unavailable.
- Organization service tier settings restrict all projects; projects cannot enable tiers blocked by the organization. A request that resolves to a disallowed tier fails with `400 invalid_request_error` and `error.param` set to `service_tier` (see the Projects page).
- Introduced in the changelog on 2026-12-04 (`v1/organization`, `v1/organization/service_tier_settings`, `v1/organization/api_key_settings`).
- Source: https://developers.openai.com/api/reference/resources/admin/subresources/organization.md, https://developers.openai.com/api/reference/resources/admin/subresources/organization/subresources/service_tier_settings.md and https://developers.openai.com/api/docs/changelog (fetched 2026-12-10).

## Related

- [Admin API Keys](./admin-api-keys.md)
- [Projects](./projects.md)
- [RBAC (Role-Based Access Control)](./rbac.md)
