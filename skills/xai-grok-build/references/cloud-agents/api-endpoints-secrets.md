---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API: secrets

Endpoints for the environment variables Grok Build gives cloud agents: environment secrets, team secrets, and personal secrets, plus a combined list. Responses never include values.

## Signature / Usage

A first request from this page (all operations are under Options / Props):

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/secrets?limit=100' \
  -u YOUR_API_KEY:
```

## Options / Props

Secrets are the environment variables Grok Build gives cloud agents, the values you also manage in the **Secrets** tab of the [Cloud Agents dashboard](https://grok.com/dashboard/cloud-agents). The secrets endpoints cover the secrets that belong to one environment, the secrets that belong to your team, and your personal secrets. To choose a type for a secret, see [Secret protection](https://docs.grok.com/build/agents-window/cloud-agent/security-network#secret-protection).

- **Responses never include values.** They list names, types, and repositories.
- **A name can have versions for different repositories.** An environment, a team, or a user can hold one name several times, each version for repositories the others don't cover. Each version is listed separately and has its own `id`.
- **Use a user API key, an agent-scoped service account API key, or a user-scoped token.** Each works within one team: a user API key in its user's default team, a user-scoped token in the team that minted it, and a service account API key in its own team. User-scoped tokens come from [Create A User-Scoped Worker Token](./api-endpoints-automations.md#create-a-user-scoped-worker-token). Team API keys and automation webhook API keys aren't supported, and API keys that start with `grok_` get `403 key_not_supported`.

#### Secret versions

Every secrets endpoint describes a version of a secret with these fields. No response includes a secret's value.

`id` string — Opaque version ID, such as secv\_3qKx9mT2bV7nR1cW5yZ8aQ. A version keeps its id through changes to its value, type, or repositories.

`name` string — The environment variable name agents see, such as NPM\_TOKEN.

`type` string — runtime\_secret for a Runtime Secret, environment\_variable for an Environment Variable, build\_secret for a Build Secret, or http\_secret for an HTTP secret.

`repos` array of strings — The only repositories that get this version, such as github.com/acme/api, or an empty array when every repository gets it. Repositories are listed the way Grok Build stores them: lowercase and sorted, with repository URLs reduced to host/owner/repo.

`createdAt` string — When the version was created, in ISO 8601 format.

`http` object (optional) — Where an http\_secret's value goes. Only HTTP secrets have it, and no response includes a basic secret's username.

- `scheme` *string* - `bearer` sends `Authorization: Bearer <value>`, `basic` sends HTTP Basic authentication with the value as the password, and `header` sends the value in the header `headerName` names.
- `host` *string* - The one host the value goes to, lowercase, such as `api.example.com`.
- `headerName` *string (optional)* - The header that carries the value, lowercase. `header` only.
- `valuePrefix` *string (optional)* - Text sent in front of the value. `header` only, and omitted when there's none.

#### Which value an agent gets

When one name is set in several places, an agent gets the value from the most specific place: values passed when the agent starts, such as `envVars` on [Create An Agent](./api-endpoints-agents-runs.md#create-an-agent), then the environment's secrets, then the user's personal secrets, then the team's secrets. A name set at one level hides that name at every level below it.

#### Changing secrets

- **Changes reach agents that start afterward.** Running agents keep the values they started with. Agents that start from a [Build](./builds.md) get the change once a newer Build of their environment finishes.
- **Reads can lag behind writes.** Right after a change, a request can miss it. Leave a moment between writes to the same name, and pass `?id=` to pick a version.

### List secrets

**GET /v1/secrets**

List every Cloud Agents secret your API key can list in one paginated list. Each item is a [secret version](#secret-versions), with the `id` its owner's own list shows and an `owner`. No item includes a value.

Without `scope` or `environmentId`, the list includes:

- **The team's secrets**, as [List Team Secrets](#list-team-secrets) lists them, for an API key with no repository limit.
- **Your personal secrets**, for a user API key or user-scoped token with no repository limit.
- **The secrets of your team's environments** and, with a user API key or user-scoped token, of your personal environments. An API key limited to certain repositories gets only environments whose repositories all sit inside its limit.
- **Other members' secrets, for team admins.** A team admin using their own user API key without `repo` also gets the other members' personal secrets and their personal environments' secrets.

Items aren't sorted by name, and other members' secrets come after the rest. A page can hold fewer than `limit` items, or none, and still have a `nextCursor`. Keep paging until it's `null`, and send the same filters with each `cursor`.

#### Query parameters

`scope` string (optional) — team, user, members, or environment. team lists only the team's secrets, refused as List Team Secrets refuses it. user lists only your personal secrets: a key that doesn't act for a user, such as a service account API key, gets 403 user\_required, and a key limited to certain repositories gets 403 repository\_access. members lists your personal secrets and, for an explicit team admin using their own user API key or session, every other current member's personal secrets after them, but none of their personal environments' secrets. For everyone else, it returns the same response or refusal as user. environment lists only environment secrets.

`environmentId` string (optional) — List only this environment's secrets, refused as List Environment Secrets refuses it. Can't be combined with scope=team, scope=user, or scope=members; those combinations return 400 validation\_error.

`name` string (optional) — Only versions with this name, ignoring case.

`repo` string (optional) — Only the versions an agent on this repository gets, such as github.com/acme/api: versions for that repository and versions for every repository. Combining it with scope=members returns 400 validation\_error.

`limit` number (optional) — Maximum items per page, from 1 to 100. Defaults to 100.

`cursor` string (optional) — nextCursor from the previous page.

#### Response fields

`items` array — Secret versions, each with an owner. Every item has repos, including other members' versions, and \[] means every repository gets the version. On another member's version, repos can name repositories you can't access.

`items[].owner` object — Who holds the version. type is team, user, or environment. An environment owner includes environmentId. A user owner and a personal environment include user.email, which is null when the user has no email on file.

`nextCursor` string or null — Pagination cursor for the next page, or null on the last page.

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/secrets?limit=100' \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "id": "secv_Hn2kT8wQ5vC1xZ4mB7rP0g",
      "name": "GITHUB_PACKAGES_TOKEN",
      "type": "runtime_secret",
      "repos": [],
      "createdAt": "2026-09-28T10:12:34.000Z",
      "owner": { "type": "team" }
    },
    {
      "id": "secv_3qKx9mT2bV7nR1cW5yZ8aQ",
      "name": "NPM_TOKEN",
      "type": "runtime_secret",
      "repos": ["github.com/acme/api"],
      "createdAt": "2026-10-01T09:15:42.000Z",
      "owner": {
        "type": "environment",
        "environmentId": "8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c"
      }
    },
    {
      "id": "secv_Tb4mK7qW2xN9pR5vC8sJ1e",
      "name": "OPENAI_API_KEY",
      "type": "runtime_secret",
      "repos": [],
      "createdAt": "2026-10-04T13:05:27.000Z",
      "owner": { "type": "user", "user": { "email": "ada@acme.com" } }
    }
  ],
  "nextCursor": null
}
```

### List environment secrets

List an environment's Cloud Agents secrets. Each item is a [secret version](#secret-versions), and no item includes a value. Items are sorted by name, so the versions of one name sit together.

Who can list an environment's secrets:

- **A user API key or user-scoped token** can list its user's personal environments and its team's environments. Any team member can list a team environment's secrets.
- **A service account API key** can list its team's environments.
- **An API key limited to certain repositories**, or a user-scoped token it minted, can list only environments that have repositories, all inside its limit.
- **Everyone else** gets `404 environment_not_found`, including a team admin on a member's personal environment.

The list isn't paginated yet, so `nextCursor` is always `null`. Follow `nextCursor` until it's `null`, so your client keeps working when pages arrive.

#### Path parameters

`id` string — Environment ID.

#### Response fields

`items` array — The environment's secret versions. A name with versions for different repositories appears once per version.

`nextCursor` string or null — Pagination cursor for the next page. Always null for now.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/secrets \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "id": "secv_Qm7pW2xK9cT4vB1nY6hR3w",
      "name": "DOCKER_TOKEN",
      "type": "build_secret",
      "repos": [],
      "createdAt": "2026-09-30T14:02:11.000Z"
    },
    {
      "id": "secv_3qKx9mT2bV7nR1cW5yZ8aQ",
      "name": "NPM_TOKEN",
      "type": "runtime_secret",
      "repos": ["github.com/acme/api"],
      "createdAt": "2026-10-01T09:15:42.000Z"
    },
    {
      "id": "secv_Lw0pE4sJ6hD9fG2kU8tY1g",
      "name": "NPM_TOKEN",
      "type": "runtime_secret",
      "repos": ["github.com/acme/web"],
      "createdAt": "2026-10-02T11:20:05.000Z"
    },
    {
      "id": "secv_Zr5cN8vM1qL4wX7tA2sD9g",
      "name": "SENTRY_ENVIRONMENT",
      "type": "environment_variable",
      "repos": [],
      "createdAt": "2026-10-03T16:45:00.000Z"
    }
  ],
  "nextCursor": null
}
```

### Set an environment secret

Create an environment secret, rotate its value, or change its type or repositories. Every request sends the value, and the response is the [secret version](#secret-versions) without it.

Which version the request changes:

- **With `?id=`**, it changes the version with that `id`. An `id` that isn't a version of this name in this environment returns `404 secret_not_found`.
- **Without `?id=`**, a name with no version gets one, and the response is `201`. A name with one version has it changed in place, and the response is `200`. A name with several versions returns `409 secret_name_ambiguous`, listing each version's `id` and `repos`, so you can pass one as `?id=`.

A `PUT` never adds a second version to a name that already has one. To give a name a version for other repositories, use the dashboard.

To create a secret only when the name is new, send `If-None-Match: *`. A name that already has a version, for any repositories and in any letter case, returns `412 secret_exists`, and nothing is written. Any other `If-None-Match` value, or `*` with `?id=`, returns `400 validation_error`.

When you omit `type` or `repos`, the version keeps its current one, so rotating a value never changes its type or widens its repositories. Send `repos: []` to give the version every repository. New `repos` that overlap another version of the name return `409 secret_scope_conflict`. An environment holds at most 1,000 secrets, and creating one more returns `409 secret_limit_reached`.

To set a [Build Secret](https://docs.grok.com/build/agents-window/cloud-agent/security-network#build-secrets), send `type: "build_secret"`. Only team environments can hold Build Secrets; a personal environment returns `400 validation_error`. To set an [HTTP secret](./http-secrets.md), send `http`, with or without `type: "http_secret"`. A version can't change into or out of `http_secret`, except a `runtime_secret` or `environment_variable` changing into it.

Who can set an environment's secrets:

- **A user API key or user-scoped token** can set secrets on its user's personal environments and its team's environments.
- **A service account API key** can set secrets on its team's environments.
- **An API key limited to certain repositories**, or a user-scoped token it minted, can set secrets only on environments that have repositories, all inside its limit.
- **When your team lets only admins change secrets**, only team admins can set a team environment's secrets. Everyone else, service account API keys included, gets `403 team_admin_required`.
- **Everyone else** gets `404 environment_not_found`.

Each change is recorded as a [`cloud_agent_secret` event](https://docs.grok.com/build/agents-window/enterprise/compliance-and-monitoring#event-types) with the secret's name and repositories but not its value, as the same change in the dashboard is.

#### Path parameters

`id` string — Environment ID.

`name` string — Secret name, as agents see it: letters, digits, and underscores, not starting with a digit, and at most 255 characters. Names that contain CURSOR\_SANDBOX are reserved, and so are HTTP\_PROXY, HTTPS\_PROXY, and ALL\_PROXY in any letter case.

Names that differ only in letter case count as the same name. Creating `npm_token` when `NPM_TOKEN` exists returns `409 secret_name_conflict`.

#### Query parameters

`id` string (optional) — The id of the version to change, from the environment's secrets list (GET /v1/environments/\{id}/secrets) or from a 409 secret\_name\_ambiguous response.

#### Request body

`value` string (required) — The secret's value, 1 to 4,096 bytes of UTF-8 text. An http\_secret value must be printable ASCII with no leading or trailing spaces.

`type` string (optional) — runtime\_secret, environment\_variable, build\_secret, or http\_secret. A new version defaults to runtime\_secret, or to http\_secret when the request sends http. A change without type keeps the version's type.

`repos` array of strings (optional) — The only repositories that get this version, up to 100. An empty array, or omitting repos on a new version, gives it every repository. A change without repos keeps the version's repositories.

Each entry names a repository: `acme/api`, a URL such as `https://github.com/acme/api.git` or `git@github.com:acme/api.git`, or another host's path such as `gitlab.com/group/subgroup/project`.

`http` object (optional) — Where an http\_secret's value goes. Required to create one. On a change, omit http to keep the stored settings; a different scheme or host returns 400 validation\_error, and so does http with any other type.

- `scheme` *string* - `bearer`, `basic`, or `header`, as in [Secret versions](#secret-versions).
- `host` *string* - The one host the value goes to: an exact DNS name with at least two labels, such as `api.example.com`, with no wildcard, scheme, port, path, or IP address.
- `username` *string* - `basic` only, and required there. No response includes it, and rotating a `basic` secret's value needs it again.
- `headerName` *string* - `header` only, and required there, such as `X-Api-Key`.
- `valuePrefix` *string (optional)* - `header` only. Text sent in front of the value, such as `Key `. On a change, an empty string clears it.

#### Response fields

The [secret version](#secret-versions) the request created or changed. When the new version isn't readable yet, a `201` leaves out `id` and `createdAt`.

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

**Response:** `201`

```json
{
  "id": "secv_3qKx9mT2bV7nR1cW5yZ8aQ",
  "name": "NPM_TOKEN",
  "type": "runtime_secret",
  "repos": ["github.com/acme/api"],
  "createdAt": "2026-10-04T14:02:11.000Z"
}
```

Rotate the value. The response is `200` with the same `id`, `type`, `repos`, and `createdAt`:

```bash
curl --request PUT \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/secrets/NPM_TOKEN \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{"value": "npm_rotated_token"}'
```

### Delete an environment secret

Delete one version of an environment secret. This action is irreversible. Every type can be deleted, Build Secrets and HTTP secrets included.

Which version the request deletes:

- **With `?id=`**, it deletes the version with that `id`. An `id` that isn't a version of this name in this environment returns `404 secret_not_found`.
- **Without `?id=`**, a name with one version has it deleted. A name with no version returns `404 secret_not_found`, and a name with several versions returns `409 secret_name_ambiguous`, listing each version's `id` and `repos`, and deletes nothing.

`{name}` must match a listed name exactly, letter case included, so a request for `NPM_TOKEN` never deletes `npm_token`. URL-encode characters a path can't carry.

Who can delete an environment's secrets follows the same rules as setting them: a user API key or user-scoped token on its user's personal environments and its team's environments, a service account API key on its team's environments, and an API key limited to certain repositories only on environments that have repositories, all inside its limit. Everyone else gets `404 environment_not_found`. When your team lets only admins change secrets, everyone but team admins gets `403 team_admin_required`, service account API keys included.

Each delete is recorded as a [`cloud_agent_secret` event](https://docs.grok.com/build/agents-window/enterprise/compliance-and-monitoring#event-types) with the action `delete`, as a delete in the dashboard is. Agents that start afterward stop getting this version.

#### Path parameters

`id` string — Environment ID.

`name` string — Secret name, exactly as the environment's secrets list (GET /v1/environments/\{id}/secrets) shows it.

#### Query parameters

`id` string (optional) — The id of the version to delete, from the environment's secrets list or from a 409 secret\_name\_ambiguous response.

#### Response fields

`name` string — Name of the deleted secret.

```bash
curl --request DELETE \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/secrets/NPM_TOKEN \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "name": "NPM_TOKEN"
}
```

Delete one version of a name that has several:

```bash
curl --request DELETE \
  --url 'https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/secrets/NPM_TOKEN?id=secv_Lw0pE4sJ6hD9fG2kU8tY1g' \
  -u YOUR_API_KEY:
```

### List team secrets

**GET /v1/team/secrets**

List the Cloud Agents secrets of the team your API key works in. Each item is a [secret version](#secret-versions), and no item includes a value. Personal secrets, environment secrets, and other teams' secrets aren't included.

Who can list team secrets:

- **Any member of the team** can list them with a user API key or user-scoped token, even when the team lets only admins change secrets.
- **A service account API key** lists its own team.
- **An API key limited to certain repositories**, or a user-scoped token it minted, gets `403 repository_access`, because team secrets reach every repository.
- **An API key that isn't working in a team**, or a caller without a seat on the team, gets `403 team_membership_required`.

Without `limit` or `cursor`, the response holds every team secret version, sorted by name, then repositories, then creation time, so the versions of one name sit together, and `nextCursor` is `null`. Send either parameter to page through the versions in secret-version creation order. Pass each page's `nextCursor` back as `cursor` until it's `null`. Pages are read live rather than from a snapshot, so secrets created or deleted during a walk can change what later pages show.

Cursors use the same format as [List Secrets](#list-secrets), so for the same team, a cursor from `GET /v1/secrets?scope=team` continues here, and the reverse. Pass `nextCursor` back only to the same team's list. Cursors aren't tied to a team, caller, scope, or filters, so another list's cursor can silently skip versions or end the list early. A cursor from the part of a team admin's List Secrets walk that lists other members' secrets returns `400 validation_error` here.

A `limit` that isn't a whole number from 1 to 100, a repeated `limit` or `cursor`, a cursor the API didn't return, or any other query parameter returns `400 validation_error`.

#### Query parameters

`limit` number (optional) — Maximum items per page, from 1 to 100. Defaults to 100 when you send only cursor.

`cursor` string (optional) — nextCursor from the previous page.

#### Response fields

`items` array — The team's secret versions on this page. A name with versions for different repositories appears once per version.

`nextCursor` string or null — Pagination cursor for the next page, or null after the last page. Always null without limit or cursor.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/team/secrets \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "id": "secv_Hn2kT8wQ5vC1xZ4mB7rP0g",
      "name": "GITHUB_PACKAGES_TOKEN",
      "type": "runtime_secret",
      "repos": [],
      "createdAt": "2026-09-28T10:12:34.000Z"
    },
    {
      "id": "secv_Ye6sF3jL9pV2nK5tD8uW1A",
      "name": "SENTRY_DSN",
      "type": "environment_variable",
      "repos": ["github.com/acme/web"],
      "createdAt": "2026-10-02T08:30:00.000Z"
    }
  ],
  "nextCursor": null
}
```

Page through the list, two versions at a time:

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/team/secrets?limit=2' \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "id": "secv_4Fq9Lm2Xc7Rt1Bn8Kd3Vh0",
      "name": "NPM_TOKEN",
      "type": "runtime_secret",
      "repos": [],
      "createdAt": "2026-09-30T17:02:11.000Z"
    },
    {
      "id": "secv_Pz6Wy1Ja5Qe9Ns3Gu7Ck2M",
      "name": "DATABASE_URL",
      "type": "environment_variable",
      "repos": ["github.com/acme/api"],
      "createdAt": "2026-10-01T09:14:52.000Z"
    }
  ],
  "nextCursor": "Tg9xR2pLbW5vcFFyc3R1dnd4eXo0NTY3ODkwYWJjZGVmZ2hp"
}
```

Then request the next page with that cursor:

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/team/secrets?limit=2&cursor=Tg9xR2pLbW5vcFFyc3R1dnd4eXo0NTY3ODkwYWJjZGVmZ2hp' \
  -u YOUR_API_KEY:
```

### Set a team secret

Create a secret for the team your API key works in, rotate its value, or change its type or repositories. Every request sends the value, and the response is the [secret version](#secret-versions) without it. Team secrets reach every agent on the team unless a more specific value hides them, as described in [Which Value An Agent Gets](#which-value-an-agent-gets).

Which version the request changes:

- **With `?id=`**, it changes the version with that `id`, from the team's secrets list (`GET /v1/team/secrets`). An `id` that isn't a version of this name in your team returns `404 secret_not_found`.
- **Without `?id=`**, a name with no version gets one, and the response is `201`. A name with one version has it changed in place, and the response is `200`. A name with several versions returns `409 secret_name_ambiguous`, listing each version's `id` and `repos`, so you can pass one as `?id=`.

A `PUT` never adds a second version to a name that already has one. To give a name a version for other repositories, use the dashboard.

To create a secret only when the name is new, send `If-None-Match: *`. A name that already has a version, for any repositories and in any letter case, returns `412 secret_exists`, and nothing is written. Any other `If-None-Match` value, or `*` with `?id=`, returns `400 validation_error`.

When you omit `type` or `repos`, the version keeps its current one, so rotating a value never changes its type or widens its repositories. Send `repos: []` to give the version every repository. New `repos` that overlap another version of the name return `409 secret_scope_conflict`, and so does `repos: []` while the name has other versions. A team holds at most 1,000 secrets, and creating one more returns `409 secret_limit_reached`.

To set a [Build Secret](https://docs.grok.com/build/agents-window/cloud-agent/security-network#build-secrets), send `type: "build_secret"`. To set an [HTTP secret](./http-secrets.md), send `http`, with or without `type: "http_secret"`. A version can't change into or out of `http_secret`, except a `runtime_secret` or `environment_variable` changing into it.

Who can set team secrets:

- **Any member of the team** can, with a user API key or user-scoped token, unless the team lets only admins change secrets. Then everyone but team admins gets `403 team_admin_required`, service account API keys included.
- **A service account API key** sets its own team's secrets.
- **An API key limited to certain repositories**, or a user-scoped token it minted, gets `403 repository_access`, because team secrets reach every repository.
- **An API key that isn't working in a team**, or a caller without a seat on the team, gets `403 team_membership_required`.

Each change is recorded in your team's audit log as a [`cloud_agent_secret` event](https://docs.grok.com/build/agents-window/enterprise/compliance-and-monitoring#event-types) with the secret's name and repositories but not its value, as the same change in the dashboard is.

#### Path parameters

`name` string — Secret name, as agents see it: letters, digits, and underscores, not starting with a digit, and at most 255 characters. Names that contain CURSOR\_SANDBOX are reserved, and so are HTTP\_PROXY, HTTPS\_PROXY, and ALL\_PROXY in any letter case.

Names that differ only in letter case count as the same name. Creating `npm_token` when the team has `NPM_TOKEN` returns `409 secret_name_conflict`.

#### Query parameters

`id` string (optional) — The id of the version to change, from the team's secrets list or from a 409 secret\_name\_ambiguous response.

#### Request body

`value` string (required) — The secret's value, 1 to 4,096 bytes of UTF-8 text. An http\_secret value must be printable ASCII with no leading or trailing spaces.

`type` string (optional) — runtime\_secret, environment\_variable, build\_secret, or http\_secret. A new version defaults to runtime\_secret, or to http\_secret when the request sends http. A change without type keeps the version's type.

`repos` array of strings (optional) — The only repositories that get this version, up to 100. An empty array, or omitting repos on a new version, gives it every repository. A change without repos keeps the version's repositories.

Each entry names a repository: `acme/api`, a URL such as `https://github.com/acme/api.git` or `git@github.com:acme/api.git`, or another host's path such as `gitlab.com/group/subgroup/project`.

`http` object (optional) — Where an http\_secret's value goes. Required to create one. On a change, omit http to keep the stored settings; a different scheme or host returns 400 validation\_error, and so does http with any other type.

- `scheme` *string* - `bearer`, `basic`, or `header`, as in [Secret versions](#secret-versions).
- `host` *string* - The one host the value goes to: an exact DNS name with at least two labels, such as `api.example.com`, with no wildcard, scheme, port, path, or IP address.
- `username` *string* - `basic` only, and required there. No response includes it, and rotating a `basic` secret's value needs it again.
- `headerName` *string* - `header` only, and required there, such as `X-Api-Key`.
- `valuePrefix` *string (optional)* - `header` only. Text sent in front of the value, such as `Key `. On a change, an empty string clears it.

#### Response fields

The [secret version](#secret-versions) the request created or changed. When the new version isn't readable yet, a `201` leaves out `id` and `createdAt`.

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

**Response:** `201`

```json
{
  "id": "secv_Ub4rJ7nD2kX9qM5wL1sE8Q",
  "name": "NPM_TOKEN",
  "type": "runtime_secret",
  "repos": ["github.com/acme/api"],
  "createdAt": "2026-10-04T14:02:11.000Z"
}
```

Change one version of a name that has several, using its `id` from the team's secrets list:

```bash
curl --request PUT \
  --url 'https://api.cursor.com/v1/team/secrets/NPM_TOKEN?id=secv_Ub4rJ7nD2kX9qM5wL1sE8Q' \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{"value": "npm_rotated_token"}'
```

### Delete a team secret

Delete one version of a secret from the team your API key works in. This action is irreversible. Every type can be deleted, Build Secrets and HTTP secrets included.

Which version the request deletes:

- **With `?id=`**, it deletes the version with that `id`, from the team's secrets list (`GET /v1/team/secrets`). An `id` that isn't a version of this name in your team returns `404 secret_not_found`.
- **Without `?id=`**, a name with one version has it deleted. A name with no version returns `404 secret_not_found`, and a name with several versions returns `409 secret_name_ambiguous`, listing each version's `id` and `repos`, and deletes nothing.

`{name}` must match a listed name exactly, letter case included, so a request for `NPM_TOKEN` never deletes `npm_token`. URL-encode characters a path can't carry.

Who can delete team secrets follows the same rules as setting them: any member of the team with a user API key or user-scoped token, and the team's service account API keys. When the team lets only admins change secrets, everyone but team admins gets `403 team_admin_required`, service account API keys included. An API key limited to certain repositories gets `403 repository_access`, and an API key that isn't working in a team, or a caller without a seat on the team, gets `403 team_membership_required`.

Each delete is recorded in your team's audit log as a [`cloud_agent_secret` event](https://docs.grok.com/build/agents-window/enterprise/compliance-and-monitoring#event-types) with the action `delete`, as a delete in the dashboard is. Agents that start afterward stop getting this version.

#### Path parameters

`name` string — Secret name, exactly as the team's secrets list shows it.

#### Query parameters

`id` string (optional) — The id of the version to delete, from the team's secrets list or from a 409 secret\_name\_ambiguous response.

#### Response fields

`name` string — Name of the deleted secret.

```bash
curl --request DELETE \
  --url https://api.cursor.com/v1/team/secrets/NPM_TOKEN \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "name": "NPM_TOKEN"
}
```

### Set a personal secret

Create a personal secret for the user your API key acts for, rotate its value, or change its type or repositories. Every request sends the value, and the response is the [secret version](#secret-versions) without it.

Which version the request changes:

- **With `?id=`**, it changes the version with that `id`, from your personal secrets list (`GET /v1/secrets?scope=user`). An `id` that isn't a version of this name among your personal secrets returns `404 secret_not_found`.
- **Without `?id=`**, a name with no version gets one, and the response is `201`. A name with one version has it changed in place, and the response is `200`. A name with several versions returns `409 secret_name_ambiguous`, listing each version's `id` and `repos`, so you can pass one as `?id=`.

A `PUT` never adds a second version to a name that already has one. To give a name a version for other repositories, use the dashboard.

To create a secret only when the name is new, send `If-None-Match: *`. A name that already has a version, for any repositories and in any letter case, returns `412 secret_exists`, and nothing is written. Any other `If-None-Match` value, or `*` with `?id=`, returns `400 validation_error`.

When you omit `type` or `repos`, the version keeps its current one, so rotating a value never changes its type or widens its repositories. Send `repos: []` to give the version every repository. New `repos` that overlap another version of the name return `409 secret_scope_conflict`, and so does `repos: []` while the name has other versions. A user holds at most 1,000 personal secrets, and creating one more returns `409 secret_limit_reached`.

Build Secrets can't be set or changed; either returns `400 validation_error`. `DELETE` can remove one. To set an [HTTP secret](./http-secrets.md), send `http`, with or without `type: "http_secret"`. A version can't change into or out of `http_secret`, except a `runtime_secret` or `environment_variable` changing into it.

Who can set personal secrets:

- **A user API key or user-scoped token** sets its own user's personal secrets. Team admins can't set other members' personal secrets.
- **A service account API key** gets `403 user_required`, because it doesn't act for a user.
- **A user-scoped token minted by an API key limited to certain repositories** gets `403 repository_access`, because personal secrets reach every repository.
- **When the team your API key works in has turned off personal secrets**, setting one returns `403 personal_secrets_disabled`. [Deleting one](#delete-a-personal-secret) still works.

#### Path parameters

`name` string — Secret name, as agents see it: letters, digits, and underscores, not starting with a digit, and at most 255 characters. Names that contain CURSOR\_SANDBOX are reserved, and so are HTTP\_PROXY, HTTPS\_PROXY, and ALL\_PROXY in any letter case.

Names that differ only in letter case count as the same name. Creating `npm_token` when you have `NPM_TOKEN` returns `409 secret_name_conflict`.

#### Query parameters

`id` string (optional) — The id of the version to change, from your personal secrets list or from a 409 secret\_name\_ambiguous response.

#### Request body

`value` string (required) — The secret's value, 1 to 4,096 bytes of UTF-8 text. An http\_secret value must be printable ASCII with no leading or trailing spaces.

`type` string (optional) — runtime\_secret, environment\_variable, or http\_secret. A new version defaults to runtime\_secret, or to http\_secret when the request sends http. A change without type keeps the version's type.

`repos` array of strings (optional) — The only repositories that get this version, up to 100. An empty array, or omitting repos on a new version, gives it every repository. A change without repos keeps the version's repositories.

Each entry names a repository: `acme/api`, a URL such as `https://github.com/acme/api.git` or `git@github.com:acme/api.git`, or another host's path such as `gitlab.com/group/subgroup/project`.

`http` object (optional) — Where an http\_secret's value goes. Required to create one. On a change, omit http to keep the stored settings; a different scheme or host returns 400 validation\_error, and so does http with any other type.

- `scheme` *string* - `bearer`, `basic`, or `header`, as in [Secret versions](#secret-versions).
- `host` *string* - The one host the value goes to: an exact DNS name with at least two labels, such as `api.example.com`, with no wildcard, scheme, port, path, or IP address.
- `username` *string* - `basic` only, and required there. No response includes it, and rotating a `basic` secret's value needs it again.
- `headerName` *string* - `header` only, and required there, such as `X-Api-Key`.
- `valuePrefix` *string (optional)* - `header` only. Text sent in front of the value, such as `Key `. On a change, an empty string clears it.

#### Response fields

The [secret version](#secret-versions) the request created or changed. A `201` can leave out `id` and `createdAt`.

```bash
curl --request PUT \
  --url https://api.cursor.com/v1/me/secrets/NPM_TOKEN \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{"value": "npm_example_token"}'
```

**Response:** `201`

```json
{
  "id": "secv_Pk6nV3yH8rT1wQ4zM9cX2b",
  "name": "NPM_TOKEN",
  "type": "runtime_secret",
  "repos": [],
  "createdAt": "2026-10-04T14:02:11.000Z"
}
```

Change one version of a name that has several, using its `id` from your personal secrets list:

```bash
curl --request PUT \
  --url 'https://api.cursor.com/v1/me/secrets/NPM_TOKEN?id=secv_Pk6nV3yH8rT1wQ4zM9cX2b' \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{"value": "npm_rotated_token"}'
```

### Delete a personal secret

Delete one version of a personal secret of the user your API key acts for. This action is irreversible. Agents that start afterward stop getting this version.

Which version the request deletes:

- **With `?id=`**, it deletes the version with that `id`, from your personal secrets list (`GET /v1/secrets?scope=user`). An `id` that isn't a version of this name among your personal secrets returns `404 secret_not_found`.
- **Without `?id=`**, a name with one version has it deleted. A name with no version returns `404 secret_not_found`, and a name with several versions returns `409 secret_name_ambiguous`, listing each version's `id` and `repos`, and deletes nothing.

`{name}` must match a listed name exactly, letter case included, so a request for `NPM_TOKEN` never deletes `npm_token`.

Who can delete personal secrets follows the same rules as setting them: a user API key or user-scoped token deletes only its own user's personal secrets. A service account API key gets `403 user_required`, and a user-scoped token minted by an API key limited to certain repositories gets `403 repository_access`.

#### Path parameters

`name` string — Secret name, exactly as your personal secrets list shows it.

#### Query parameters

`id` string (optional) — The id of the version to delete, from your personal secrets list or from a 409 secret\_name\_ambiguous response.

#### Response fields

`name` string — Name of the deleted secret.

```bash
curl --request DELETE \
  --url https://api.cursor.com/v1/me/secrets/NPM_TOKEN \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "name": "NPM_TOKEN"
}
```

## Notes

- These are Grok Build Cloud Agent secrets; they are not Claude Code, Codex, or OpenCode credentials (skills `anthropic-claude-code-admin`, `openai-codex`, `opencode-usage`). For type semantics see [setup-secrets-iam.md](./setup-secrets-iam.md) and [security.md](./security.md).
- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-23)

## Related

- [api-endpoints-environments.md](./api-endpoints-environments.md)
- [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md)
- [setup-secrets-iam.md](./setup-secrets-iam.md)
- [security.md](./security.md)
