---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API: secrets

Endpoints for the environment variables Grok Build gives cloud agents: environment secrets, team secrets, and personal secrets, plus a combined list. Responses never include values.

## Signature / Usage

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/secrets?limit=100' \
  -u YOUR_API_KEY:
```

```bash
curl --request GET \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/secrets \
  -u YOUR_API_KEY:
```

```bash
curl --request PUT \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/secrets/NPM_TOKEN \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "value": "npm_example_token",
    "repos": ["github.com/acme/api"]
  }'
```

Rotate the value (response `200` with the same `id`, `type`, `repos`, and `createdAt`):

```bash
curl --request PUT \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/secrets/NPM_TOKEN \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{"value": "npm_rotated_token"}'
```

```bash
curl --request DELETE \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/secrets/NPM_TOKEN \
  -u YOUR_API_KEY:
```

Delete one version of a name that has several:

```bash
curl --request DELETE \
  --url 'https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/secrets/NPM_TOKEN?id=secv_Lw0pE4sJ6hD9fG2kU8tY1g' \
  -u YOUR_API_KEY:
```

Team secrets:

```bash
curl --request GET \
  --url https://api.cursor.com/v1/team/secrets \
  -u YOUR_API_KEY:
```

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/team/secrets?limit=2' \
  -u YOUR_API_KEY:
```

```bash
curl --request PUT \
  --url https://api.cursor.com/v1/team/secrets/NPM_TOKEN \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "value": "npm_example_token",
    "repos": ["github.com/acme/api"]
  }'
```

```bash
curl --request DELETE \
  --url https://api.cursor.com/v1/team/secrets/NPM_TOKEN \
  -u YOUR_API_KEY:
```

Personal secrets:

```bash
curl --request PUT \
  --url https://api.cursor.com/v1/me/secrets/NPM_TOKEN \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{"value": "npm_example_token"}'
```

```bash
curl --request DELETE \
  --url https://api.cursor.com/v1/me/secrets/NPM_TOKEN \
  -u YOUR_API_KEY:
```

Secret version response:

```json
{
  "id": "secv_3qKx9mT2bV7nR1cW5yZ8aQ",
  "name": "NPM_TOKEN",
  "type": "runtime_secret",
  "repos": ["github.com/acme/api"],
  "createdAt": "2026-10-04T14:02:11.000Z"
}
```

## Options / Props

| Method and path | Purpose |
| :-- | :-- |
| `GET /v1/secrets` | List every secret your key can list (`scope` `team`, `user`, `members`, `environment`; `environmentId`, `name`, `repo`, `limit` default 100 max 100, `cursor`) |
| `GET /v1/environments/{id}/secrets` | List an environment's secrets, sorted by name |
| `PUT /v1/environments/{id}/secrets/{name}` | Set an environment secret (`201` new, `200` changed) |
| `DELETE /v1/environments/{id}/secrets/{name}` | Delete one version; response `{ "name": ... }` |
| `GET /v1/team/secrets` | List team secrets (`limit`, `cursor`) |
| `PUT /v1/team/secrets/{name}` | Set a team secret |
| `DELETE /v1/team/secrets/{name}` | Delete a team secret version |
| `PUT /v1/me/secrets/{name}` | Set a personal secret |
| `DELETE /v1/me/secrets/{name}` | Delete a personal secret version |

Secret version fields:

| Field | Type | Description |
| :-- | :-- | :-- |
| `id` | string | Opaque version ID such as `secv_3qKx9mT2bV7nR1cW5yZ8aQ`; kept through changes to value, type, or repositories. |
| `name` | string | Environment variable name agents see. |
| `type` | string | `runtime_secret`, `environment_variable`, or `build_secret`. |
| `repos` | array of strings | Only repositories that get this version (`host/owner/repo`, lowercase, sorted); empty array means every repository. |
| `createdAt` | string | ISO 8601. |
| `owner` | object (combined list only) | `type` is `team`, `user`, or `environment`; environment owners include `environmentId`; user owners include `user.email` (null when none). |

Set-secret request: `value` (required, 1 to 4,096 bytes of UTF-8), `type` (`runtime_secret` or `environment_variable`, default `runtime_secret`), `repos` (up to 100 entries such as `acme/api`, `https://github.com/acme/api.git`, `git@github.com:acme/api.git`, or `gitlab.com/group/subgroup/project`). Query `id` picks a version.

Error codes: `404 secret_not_found`, `409 secret_name_ambiguous`, `409 secret_scope_conflict`, `409 secret_limit_reached` (1,000 per environment, team, or user), `409 secret_name_conflict` (case-insensitive), `403 team_admin_required`, `403 repository_access`, `403 team_membership_required`, `403 user_required`, `403 personal_secrets_disabled`, `404 environment_not_found`, `403 key_not_supported` (keys starting with `grok_`).

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-07)
- These are Grok Build Cloud Agent secrets; they are not Claude Code, Codex, or OpenCode credentials (skills `anthropic-claude-code-admin`, `openai-codex`, `opencode-usage`). For type semantics see [setup-secrets-iam.md](./setup-secrets-iam.md) and [security.md](./security.md).
- Authentication: a user API key, an agent-scoped service account API key, or a user-scoped token; each works within one team. Team API keys and automation webhook API keys aren't supported.
- Which value an agent gets, most specific first: values passed at agent start (`envVars` on Create An Agent), then the environment's secrets, then the user's personal secrets, then the team's secrets. A name set at one level hides it at every level below.
- Changes reach agents that start afterward; running agents keep their values. Agents that start from a Build get the change once a newer Build of their environment finishes. Reads can lag writes; leave a moment between writes to the same name and pass `?id=`.
- `PUT` never adds a second version to a name that already has one; to give a name a version for other repositories use the dashboard. Omitting `type` or `repos` keeps the current value. Build secrets can't be set through the API (`400 validation_error`) but `DELETE` removes one.
- Reserved names: those containing `CURSOR_SANDBOX`, and `HTTP_PROXY`, `HTTPS_PROXY`, `ALL_PROXY` in any letter case. Names are letters, digits, underscores, not starting with a digit, at most 255 characters.
- The environment secrets list isn't paginated yet (`nextCursor` always `null`). The combined list can return fewer than `limit` items while `nextCursor` is set; keep paging until `null`. Team admins using their own user API key also get other members' personal secrets in `scope=members`.
- Without `limit` or `cursor`, List Team Secrets returns all versions and `nextCursor` is `null`. Cursors aren't tied to a team, caller, scope, or filters, so reuse only with the same list.
- Each change is recorded as a `cloud_agent_secret` event with name and repositories but not the value.

## Related

- [api-endpoints-environments.md](./api-endpoints-environments.md)
- [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md)
- [setup-secrets-iam.md](./setup-secrets-iam.md)
- [security.md](./security.md)
