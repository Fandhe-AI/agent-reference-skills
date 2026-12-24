---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API: environments and builds

Endpoints to script saved Cloud Agent environments (repositories plus `environment.json` configuration), their history, and their Builds.

## Signature / Usage

A first request from this page (all operations are under Options / Props):

```bash
curl --request POST \
  --url https://api.cursor.com/v1/environments \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "owner": "team",
    "name": "Web app",
    "repos": [
      { "url": "https://github.com/your-org/your-web-app" },
      { "url": "https://github.com/your-org/your-api" }
    ],
    "environmentJson": "{\"install\": \"pnpm install\", \"start\": \"sudo service docker start\"}"
  }'
```

## Options / Props

Environments are the saved [Cloud Agent environments](https://docs.grok.com/build/agents-window/cloud-agent/setup) that agents run in: the repositories and `environment.json` configuration you manage in the [Cloud Agents dashboard](https://grok.com/dashboard/cloud-agents). Use these endpoints to script the same work.

### Create an environment

**POST /v1/environments**

Create a saved environment. Send its configuration in `environmentJson`, or point `repoFile` at a configuration file in one of `repos`. A request with both, or with neither, returns `400 validation_error`. The response is `201` with the new environment.

If the owner already has an environment with the same `name`, the request returns `409 environment_name_conflict`. The error can include the existing environment's ID in `environmentId`.

#### Request body

`owner` string (required) — personal to create an environment for the API key's user, or team to create one for the team.

`name` string (required) — Display name, up to 255 characters. It must differ from the names of the owner's other environments.

`repos` array (required) — Repositories for the environment. Each entry has a url (for example, https://github.com/your-org/your-repo). Maximum 500 repositories. Send an empty array for an environment without repositories. A repository Grok Build can't reach through your source control integration returns 400 repository\_access.

`environmentJson` string (required unless \`repoFile\` provided) — The environment's environment.json, as a JSON-encoded string. It uses the same schema as a .cursor/environment.json file. An invalid configuration returns 400 validation\_error.

`repoFile` object (required unless \`environmentJson\` provided) — A configuration file in one of repos for the environment to read, in place of environmentJson. The new environment has no saved configuration, so Get An Environment returns its repoFile and no environmentJson. See Configuration Files for how the environment uses the file.

- `url` *string* - The repository that holds the file. It must name one of `repos`, or the request returns `400 validation_error`. Grok Build compares repositories, not exact strings, so a trailing `.git` or slash, a missing `https://`, a leading `www.`, or different letter case still match. For Bitbucket Server, send the repository's browse URL in both `repos` and `url`, not its clone URL.
- `path` *string (optional)* - The file's path in that repository. Default: `.cursor/environment.json`.

#### Response fields

`id` string — Environment ID.

`name` string — Display name.

`owner` string — personal for an environment that belongs to one user, or team for an environment shared with the team.

`repos` array — Repositories in the environment. Each entry has a url.

`repoFile` object (optional) — Set when the environment reads its configuration from a file in a repository, and points at that file: the repository url and the file path. See Configuration Files.

`createdAt`, `updatedAt` string

When the environment was created and last updated (ISO 8601).

#### Configuration files

An environment that reads its configuration from a file in one of its repositories returns that file in `repoFile`.

- Agents and Builds read the file when they start. Grok Build doesn't check that the file exists. When the file is missing, empty, or unreadable, Builds fail and agents fall back to the environment's saved configuration, or an empty one. A file that isn't a valid configuration fails both.
- In an environment with two or more repositories, the file's repository is the primary repository. Without a file, the first entry in `repos` is.

> [!NOTE]
>
> An environment whose only repository holds its configuration file is locked to that file, including one you create with `repoFile`. [Update An Environment](#update-an-environment) returns `409 repo_file_environment_locked` for any otherwise valid request that sends `environmentJson`, `repos`, or `repoFile`. To change its configuration, edit the file, or create a new environment.

```bash
curl --request POST \
  --url https://api.cursor.com/v1/environments \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "owner": "team",
    "name": "Web app",
    "repos": [
      { "url": "https://github.com/your-org/your-web-app" },
      { "url": "https://github.com/your-org/your-api" }
    ],
    "environmentJson": "{\"install\": \"pnpm install\", \"start\": \"sudo service docker start\"}"
  }'
```

**Response:**

```json
{
  "id": "8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c",
  "name": "Web app",
  "owner": "team",
  "repos": [
    { "url": "https://github.com/your-org/your-web-app" },
    { "url": "https://github.com/your-org/your-api" }
  ],
  "createdAt": "2026-09-30T21:40:00.000Z",
  "updatedAt": "2026-09-30T21:40:00.000Z"
}
```

Read the configuration from `.cursor/environment.json` in `your-web-app` instead:

```bash
curl --request POST \
  --url https://api.cursor.com/v1/environments \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "owner": "team",
    "name": "Web app",
    "repos": [
      { "url": "https://github.com/your-org/your-web-app" },
      { "url": "https://github.com/your-org/your-api" }
    ],
    "repoFile": { "url": "https://github.com/your-org/your-web-app" }
  }'
```

**Response:**

```json
{
  "id": "8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c",
  "name": "Web app",
  "owner": "team",
  "repos": [
    { "url": "https://github.com/your-org/your-web-app" },
    { "url": "https://github.com/your-org/your-api" }
  ],
  "repoFile": {
    "url": "https://github.com/your-org/your-web-app",
    "path": ".cursor/environment.json"
  },
  "createdAt": "2026-09-30T21:40:00.000Z",
  "updatedAt": "2026-09-30T21:40:00.000Z"
}
```

### List environments

**GET /v1/environments**

List the saved environments your API key can access, most recently updated first. Without `userId`, the list includes your personal environments and your team's environments. Team admins can list another current member's personal environments only by passing that member's `userId`.

Team admins and service account API keys see every team environment. Other callers see a team environment only when they can access all of its repositories. A service account API key limited to specific repositories, and user-scoped tokens minted with it, only list environments that have repositories, all within that limit. Drafts and deleted environments aren't included.

Filters combine, so the list keeps only environments that match every filter you send. An invalid filter value returns `400 validation_error`.

#### Query parameters

`query` string (optional) — Only environments whose name contains this text, ignoring case. 1 to 255 characters.

`owner` string (optional) — personal or team, to list only environments with that owner.

`named` boolean (optional) — true for only environments with a name, or false for only environments without one.

`repo` string (optional, repeatable) — Only environments that include this repository, such as github.com/acme/api. Repeat it, up to 100 times, to list environments that include any of the repositories.

`userId` string (optional) — Only one user's personal environments. Pass the numeric userId from API Key Info, or the user\_ ID from the Admin API's team members list. Your own ID lists your personal environments. A team admin's user API key can also pass a current team member's ID, and gets that member's personal environments that have at least one repository, all of which the admin can read. A valid ID for a user you aren't allowed to list returns items: \[] with no nextCursor, not an error. Combining userId with owner=team returns 400 validation\_error.

`limit` number (optional) — Number of environments to return. Default: 20, Max: 100.

`cursor` string (optional) — Pagination cursor from nextCursor on the previous response. Send the same filters with each cursor.

#### Response fields

`items` array — Environments, with the same fields as Get An Environment except environmentJson, versionId, and buildSettings. Call Get An Environment to load an environment's configuration and build settings.

`nextCursor` string (optional) — Pagination cursor for the next page. Omitted when there are no more pages.

> [!NOTE]
>
> A page can come back with fewer items than `limit`, or with none when `userId` names another member. Keep requesting pages until `nextCursor` is absent. It's **omitted** from the response, not returned as `null`, when there are no more pages.

Callers other than team admins and service account API keys see team environments only after Grok Build checks their access to the repositories, and those checks can run out of time. A response can then leave out team environments it hasn't verified yet, or stop before the end of the list. Those environments show up in later requests.

The list is ordered by last update, so an environment that changes during a walk moves to the front. A later page can then leave it out and repeat another environment.

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/environments?repo=github.com/your-org/your-web-app&repo=github.com/your-org/your-api' \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "id": "8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c",
      "name": "Web app",
      "owner": "team",
      "repos": [
        { "url": "https://github.com/your-org/your-web-app" },
        { "url": "https://github.com/your-org/your-api" }
      ],
      "createdAt": "2026-09-01T16:20:00.000Z",
      "updatedAt": "2026-09-29T21:05:00.000Z"
    }
  ],
  "nextCursor": "MjA"
}
```

### Get an environment

Retrieve a saved environment, its latest saved configuration, and its build settings. The response's `ETag` header carries the `versionId`, quoted, for a [version check](#version-checks) on Update An Environment. An environment with no saved version gets no `ETag`.

#### Path parameters

`id` string — Environment ID (for example, 8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c).

#### Response fields

The fields [Create An Environment](#create-an-environment) returns, plus:

`environmentJson` string (optional) — The environment's latest saved configuration, its environment.json, as a JSON-encoded string. Omitted when the environment has no saved configuration, such as one created with repoFile.

`versionId` string (optional) — ID of the latest saved environment version, also sent in the ETag header. Omitted when no version has been saved.

`buildSettings` object — The environment's Build settings:

- `pullLatestCode` *string* - Whether agents that start on the default branch pull its latest code. `when_stale`, the default, pulls when the active Build is older than `stalenessThresholdHours`. `never` uses the commit the Build recorded. `always` is a legacy value you can read but not set.
- `stalenessThresholdHours` *integer or null* - Hours, from 0 to 8,760, before the active Build counts as stale. `0` pulls on every start. `null` means the default, 24.
- `installTimeoutMinutes` *integer or null* - Minutes, from 5 to 300, that a Build's install step can run. `null` means the default, 90.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "id": "8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c",
  "name": "Web app",
  "owner": "team",
  "repos": [
    { "url": "https://github.com/your-org/your-web-app" },
    { "url": "https://github.com/your-org/your-api" }
  ],
  "environmentJson": "{\"install\": \"pnpm install\", \"start\": \"sudo service docker start\"}",
  "versionId": "c9f0f895-fb98-4b91-8f3e-2a1b0c9d8e7f",
  "buildSettings": {
    "pullLatestCode": "when_stale",
    "stalenessThresholdHours": null,
    "installTimeoutMinutes": 120
  },
  "createdAt": "2026-09-01T16:20:00.000Z",
  "updatedAt": "2026-09-29T21:05:00.000Z"
}
```

### Update an environment

Rename an environment, replace its configuration, replace its repositories, set or clear the configuration file it reads, or any combination. A request applies every field it sends together, so either all of them change or none do. Change [build settings](#get-an-environment) in a request of their own. The response is `204` with no body, and its `ETag` header carries the environment's latest saved version.

Renaming an environment to a name its owner already uses returns `409 environment_name_conflict`.

#### Path parameters

`id` string — Environment ID.

#### Request body

`name` string (optional) — New display name, up to 255 characters. It must differ from the names of the owner's other environments.

`environmentJson` string (optional) — Replacement environment.json, as a JSON-encoded string. It replaces the whole configuration and uses the same schema as a .cursor/environment.json file. An invalid configuration returns 400 validation\_error. An environment locked to its configuration file returns 409 repo\_file\_environment\_locked.

`repos` array (optional) — The environment's full list of repositories. It replaces the current list, so include every repository to keep. Each entry has a url, and the list follows the same rules as in Create An Environment. Send environmentJson with it: a repository change saves the whole configuration, so repos without environmentJson returns 400 validation\_error. To keep the current configuration, send the environmentJson from Get An Environment, or "\{}" when it returns none. See Repository Changes for which environments can change their repositories.

`repoFile` object or null (optional) — A configuration file in one of repos for the environment to read, with the same url and path fields as in Create An Environment, or null to stop reading a file. Leave it out to keep the current file. Send repos and environmentJson with it, because a change to the configuration file saves the whole configuration. repoFile without both returns 400 validation\_error. To keep the current repositories and configuration while you set or change the file, send them from Get An Environment, with "\{}" when it returns no environmentJson. See Configuration File Changes for what each value does and which environments can change their file.

`buildSettings` object (optional) — New values for any of the buildSettings fields Get An Environment returns. Fields you leave out stay unchanged, and null resets a field to its default: when\_stale, 24, or 90. Send buildSettings on its own, because a request that also sends name, environmentJson, repos, or repoFile returns 400 validation\_error. Setting pullLatestCode to always returns 400 validation\_error too. To move an environment off always, send pullLatestCode: "when\_stale" with stalenessThresholdHours.

#### Repository changes

Only environments with two or more repositories can change them, and they must keep at least two. Sending the current list unchanged doesn't count as a change.

- An environment without repositories can't add any, and a single-repository environment can't change its repository. Both return `409 environment_repo_edit_blocked`. To work in different repositories, create a new environment.
- A multi-repository environment can add, remove, and swap repositories. A list with fewer than two returns `409 environment_repo_edit_blocked`.

When an environment reads its configuration from a file in a repository, [Get An Environment](#get-an-environment) returns that file in `repoFile`. A request with `repos` and no `repoFile` keeps that file as the configuration source, with these limits:

- Keep the `repoFile.url` repository in `repos`. A list without it returns `409 repo_file_repo_removed`. Grok Build compares repositories as it does for `repoFile.url` in [Create An Environment](#create-an-environment), so for Bitbucket Server, send the URL as Get An Environment returns it. If the list names that repository more than once in different forms, Grok Build keeps the first entry and drops the others.
- An environment [locked to its configuration file](#configuration-files) returns `409 repo_file_environment_locked` for any `repos`, even the current list.

When Grok Build can't read an environment's stored repositories, any request with `repos` returns `400 stored_repos_unreadable`.

#### Configuration file changes

Send `repoFile` with `repos` and `environmentJson` to point an environment at a configuration file in one of its repositories, point it at a different file, or stop reading one. The `repos` you send follow [Repository Changes](#repository-changes), so send the current list to change only the file. Changing the file can change which repository is the primary one, as [Configuration Files](#configuration-files) describes.

- An object points the environment at that file, in place of any file it read before. Its `url` must name one of `repos`, compared as in [Create An Environment](#create-an-environment), or the request returns `400 validation_error`.
- `null` stops reading a file, so the environment uses the `environmentJson` you send from then on. To keep what the file configured, send the file's contents.
- Setting a file on a single-repository environment [locks it to that file](#configuration-files). A locked environment returns `409 repo_file_environment_locked` for any `repoFile`, including `null`.

#### Version checks

Send `If-Match` with the `ETag` from [Get An Environment](#get-an-environment) or an earlier update to write only if nobody saved the environment since you read it. When that version isn't the latest saved one, the request returns `412 version_conflict` and changes nothing; get the environment again and retry with its new `ETag`. Without `If-Match`, the request always writes.

- Send the `ETag` exactly as returned, such as `"c9f0f895-fb98-4b91-8f3e-2a1b0c9d8e7f"`. A weak or unquoted value, or `*`, returns `400 validation_error`.
- `If-None-Match` returns `400 validation_error`.
- A rename or build settings change saves no new version, so its `ETag` is the version that was already current.

```bash
curl --request PATCH \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "name": "Web app (staging)",
    "environmentJson": "{\"install\": \"pnpm install --frozen-lockfile\", \"start\": \"sudo service docker start\"}"
  }'
```

**Response:** `204 No Content`

Replace the configuration only if it hasn't changed since you read it:

```bash
curl --request PATCH \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --header 'If-Match: "c9f0f895-fb98-4b91-8f3e-2a1b0c9d8e7f"' \
  --data '{
    "environmentJson": "{\"install\": \"pnpm install --frozen-lockfile\", \"start\": \"sudo service docker start\"}"
  }'
```

**Response:** `204 No Content`, with the new version in `ETag`

Replace the repositories and keep the current configuration:

```bash
curl --request PATCH \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "repos": [
      { "url": "https://github.com/your-org/your-web-app" },
      { "url": "https://github.com/your-org/your-api" },
      { "url": "https://github.com/your-org/your-design-system" }
    ],
    "environmentJson": "{\"install\": \"pnpm install\", \"start\": \"sudo service docker start\"}"
  }'
```

**Response:** `204 No Content`

Read the configuration from `config/environment.json` in `your-api`, which becomes the primary repository, keeping the current repositories and configuration:

```bash
curl --request PATCH \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "repos": [
      { "url": "https://github.com/your-org/your-web-app" },
      { "url": "https://github.com/your-org/your-api" }
    ],
    "environmentJson": "{\"install\": \"pnpm install\", \"start\": \"sudo service docker start\"}",
    "repoFile": {
      "url": "https://github.com/your-org/your-api",
      "path": "config/environment.json"
    }
  }'
```

**Response:** `204 No Content`

Stop reading the file and use the configuration you send, with `your-api` as the primary repository:

```bash
curl --request PATCH \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "repos": [
      { "url": "https://github.com/your-org/your-api" },
      { "url": "https://github.com/your-org/your-web-app" }
    ],
    "environmentJson": "{\"install\": \"pnpm install\", \"start\": \"sudo service docker start\"}",
    "repoFile": null
  }'
```

**Response:** `204 No Content`

Change build settings:

```bash
curl --request PATCH \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "buildSettings": {
      "pullLatestCode": "when_stale",
      "stalenessThresholdHours": 12,
      "installTimeoutMinutes": null
    }
  }'
```

**Response:** `204 No Content`

### Delete an environment

Permanently delete a saved environment. This action is irreversible.

#### Path parameters

`id` string — Environment ID.

```bash
curl --request DELETE \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "id": "8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c"
}
```

### List environment history

List the changes to an environment, newest first. These are the events its History tab in the [Cloud Agents dashboard](https://grok.com/dashboard/cloud-agents) shows.

#### Path parameters

`id` string — Environment ID.

#### Query parameters

`limit` number (optional) — Number of events to return. Default: 20, Max: 100.

`cursor` string (optional) — Pagination cursor from nextCursor on the previous response.

#### Response fields

`items` array — History events, newest first, with the fields below.

`nextCursor` string (optional) — Pagination cursor for the next page. Omitted when there are no more events.

#### Event fields

`id` string — Event ID.

`createdAt` string — When the change was made (ISO 8601).

`kind` string — created, updated, deleted, backfilled, or changed.

`title`, `description` string

The event's summary and details, as the History tab shows them.

`source` string (optional) — Where the change came from: dashboard, setup\_flow, restore, api, agent\_run, repo\_file, or request\_override.

`current` boolean — true for the event that saved the environment's current configuration.

`environmentJson` string (optional) — The environment.json the event saved, as a JSON-encoded string.

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/history?limit=2' \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "id": "3b7e1f2a-9c4d-4e8b-a1f6-5d2c8e9b0a17",
      "createdAt": "2026-09-29T21:05:00.000Z",
      "kind": "updated",
      "title": "Team environment updated",
      "description": "Install script changed.",
      "source": "api",
      "current": true,
      "environmentJson": "{\"install\": \"pnpm install\", \"start\": \"sudo service docker start\"}"
    },
    {
      "id": "e4a9c2d1-6b3f-4a7e-9d8c-1f0b2a3c4d5e",
      "createdAt": "2026-09-01T16:20:00.000Z",
      "kind": "created",
      "title": "Team environment created",
      "description": "Team environment created.",
      "source": "dashboard",
      "current": false,
      "environmentJson": "{\"install\": \"npm install\"}"
    }
  ],
  "nextCursor": "e4a9c2d1-6b3f-4a7e-9d8c-1f0b2a3c4d5e"
}
```

### List environment builds

List an environment's [Builds](./builds.md), newest first. Filter them by status or creation time.

#### Path parameters

`id` string — Environment ID.

#### Query parameters

`status` string (optional) — Only Builds with this status: IN\_PROGRESS, SUCCEEDED, FAILED, CANCELLED, or SKIPPED.

`createdAfter` string (optional) — Only Builds created at or after this time. Use an ISO 8601 timestamp with Z or a UTC offset and at most millisecond precision, such as 2026-09-29T00:00:00Z.

`createdBefore` string (optional) — Only Builds created before this time, in the same format. It must be later than createdAfter.

`limit` number (optional) — Number of Builds to return. Default: 10, Max: 100.

`cursor` string (optional) — Pagination cursor from nextCursor on the previous response. Send the same filters with it.

#### Response fields

`items` array — Up to limit Builds, newest first. Each has the fields Get An Environment Build returns.

`nextCursor` string (optional) — Pagination cursor for the next page. Omitted when there are no more Builds.

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/builds?createdAfter=2026-09-29T00:00:00Z&limit=2' \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "id": "bld-20260930-3c59dc04-8a1d-4b6e-9f2a-7e5d1c0b9a8f",
      "environmentId": "8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c",
      "status": "SUCCEEDED",
      "trigger": "RECURRING",
      "source": "SYSTEM",
      "draft": false,
      "requestedRefs": [],
      "repoCommits": [
        {
          "repoUrl": "https://github.com/your-org/your-web-app",
          "commitSha": "06b7d943cd0e7ea353ca932d5cdea8987b8e8105"
        },
        {
          "repoUrl": "https://github.com/your-org/your-api",
          "commitSha": "1dcf04d09d11d33343ae4758346ce1b61de676ed"
        }
      ],
      "snapshotState": "ACTIVE",
      "createdAt": "2026-09-30T09:00:00.000Z",
      "updatedAt": "2026-09-30T09:12:00.000Z",
      "completedAt": "2026-09-30T09:12:00.000Z"
    },
    {
      "id": "bld-20260929-a87ff679-a2f3-4e1c-8f5b-0c3d2e1f4a5b",
      "environmentId": "8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c",
      "status": "FAILED",
      "trigger": "CONFIG_CHANGE",
      "source": "SYSTEM",
      "draft": false,
      "failure": { "type": "TERMINAL_FAILURE", "code": "environment_json_invalid" },
      "requestedRefs": [],
      "repoCommits": [],
      "createdAt": "2026-09-29T21:05:00.000Z",
      "updatedAt": "2026-09-29T21:06:00.000Z",
      "completedAt": "2026-09-29T21:06:00.000Z"
    }
  ]
}
```

### Start an environment build

Start a [Build](./builds.md) of an environment, like **Trigger build** in the dashboard. The response is `202` with the new Build's `id`. Reading the Build right away can briefly return `404`.

Access follows [Update An Environment](#update-an-environment), with two differences:

- **A draft Build on a team environment needs only read access.** When a team limits environment edits to admins, members can still start drafts, but only admins can start non-draft Builds. Other members get `403 team_admin_required`. That setting doesn't limit service account API keys.
- **An API key limited to certain repositories can't start Builds**, and neither can a user-scoped token it minted. They get `404 environment_not_found` when the environment has no repositories or any repository outside the limit, and `403 key_not_supported` otherwise.

A team service account API key with no repository limit can start Builds of its own team's environments. The key needs the `agent` scope, and one without it gets `401 unauthorized`. A member's personal environment or another team's environment returns `404 environment_not_found`.

Too many requests, or too many Builds already in progress for the environment, return `429 rate_limit_exceeded`. A `503 upstream_error` means Grok Build couldn't confirm whether the Build started. Don't retry automatically, because another request can start a second Build. Check [List Environment Builds](#list-environment-builds) before deciding what to do.

#### Path parameters

`id` string — Environment ID.

#### Request body

Optional. Send no body, or `{}`, for a non-draft Build of every repository's default branch.

`draft` boolean (optional) — true for a draft Build, which agents don't start from until it's activated. Default: false, a Build that agents start from once it succeeds.

`refs` array (optional) — Branches to build instead of the default branches. Each entry has a repoUrl, one of the environment's repositories, and a ref, the branch name. Repositories without an entry build their default branch, and a ref that names the default branch counts as no entry. Any other branch requires draft: true. Without it, and for a repository that isn't in the environment or a second ref for the same repository, the request returns 400 validation\_error. Grok Build doesn't check that the branch exists, so a missing branch fails the Build, not the request.

#### Response fields

`id` string — ID of the new Build.

`environmentId` string — Environment ID.

```bash
curl --request POST \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/builds \
  -u YOUR_API_KEY:
```

**Response:** `202`

```json
{
  "id": "bld-20261020-0f2a6c1e-3b7d-4e59-9a41-8c2d7e6f5a10",
  "environmentId": "8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c"
}
```

Start a draft Build of a feature branch:

```bash
curl --request POST \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/builds \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "draft": true,
    "refs": [
      { "repoUrl": "https://github.com/your-org/your-web-app", "ref": "feature/new-checkout" }
    ]
  }'
```

### Get an environment build

Retrieve one of an environment's Builds. A build ID that isn't one of the environment's Builds returns `404 build_not_found`.

#### Path parameters

`id` string — Environment ID.

`buildId` string — Build ID (for example, bld-20260930-3c59dc04-8a1d-4b6e-9f2a-7e5d1c0b9a8f).

#### Response fields

`id` string — Build ID.

`environmentId` string — ID of the environment the Build belongs to.

`status` string — IN\_PROGRESS, SUCCEEDED, FAILED, CANCELLED, or SKIPPED. A skipped Build found nothing to rebuild.

`trigger` string — What started the Build: RECURRING for a scheduled Build, CONFIG\_CHANGE after a configuration or secrets change, or MANUAL for one started on request.

`source` string — Where the Build was started from: SYSTEM (Grok Build on its own), WEBSITE (the dashboard), API, or AGENT (a cloud agent).

`draft` boolean — true for a draft Build. Agents don't start from a draft Build until it's activated.

`failure` object (optional) — Why a failed Build failed. type is INSTALL\_FAILED when the install command failed, or TERMINAL\_FAILURE for other failures. code, when present, is a machine-readable cause such as environment\_json\_invalid. Other codes include:

- `bitbucket_server_not_enabled` - The environment includes a Bitbucket Server repository, which Cloud Agents can't use on this team.
- `origin_not_enabled` - The environment includes an [Origin](../origin/overview.md) repository, which Cloud Agents can't use on this team.
- `repo_url_invalid` - A repository URL in the environment isn't in a supported format.
- `snapshot_installation_missing` - Grok Build couldn't find the source control app installation that grants access to the environment's repository.
- `dockerfile_contents_not_enabled` - The environment sets `build.dockerfileContents`, which isn't available for your team.

Grok Build can add codes over time. Treat a code you don't recognize as a generic failure.

`requestedRefs` array — Each entry has a repository's repoUrl and the branch, tag, or commit (ref) the Build was asked to use instead of its default branch. Repositories without an entry use their default branch.

`repoCommits` array — Repository commits returned for the Build, when available. Each entry has repoUrl and commitSha. In both arrays, an API key limited to certain repositories sees only entries inside its limit.

`snapshotState` string (optional) — State of the Build's snapshot: ACTIVE, REAP\_REQUESTED, or DELETED. Omitted if the Build didn't create a snapshot.

`createdAt`, `updatedAt` string

When the Build was created and last updated (ISO 8601).

`completedAt` string (optional) — When the Build finished (ISO 8601). Omitted while it's in progress.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/builds/bld-20260930-3c59dc04-8a1d-4b6e-9f2a-7e5d1c0b9a8f \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "id": "bld-20260930-3c59dc04-8a1d-4b6e-9f2a-7e5d1c0b9a8f",
  "environmentId": "8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c",
  "status": "SUCCEEDED",
  "trigger": "RECURRING",
  "source": "SYSTEM",
  "draft": false,
  "requestedRefs": [],
  "repoCommits": [
    {
      "repoUrl": "https://github.com/your-org/your-web-app",
      "commitSha": "06b7d943cd0e7ea353ca932d5cdea8987b8e8105"
    },
    {
      "repoUrl": "https://github.com/your-org/your-api",
      "commitSha": "1dcf04d09d11d33343ae4758346ce1b61de676ed"
    }
  ],
  "snapshotState": "ACTIVE",
  "createdAt": "2026-09-30T09:00:00.000Z",
  "updatedAt": "2026-09-30T09:12:00.000Z",
  "completedAt": "2026-09-30T09:12:00.000Z"
}
```

### Get environment build logs

Read the install and setup log the dashboard shows for a Build. Call it without `cursor` for the first page, then send each response's `nextCursor` back until `complete` is `true`.

A page never waits for new output. On a running Build, it holds what the Build has written so far, which can be nothing. To follow a Build, call again with the last `nextCursor` every few seconds. This endpoint allows 60 requests a minute and 1,200 an hour. See [Cloud Agents API limits](https://docs.grok.com/build/agents-window/api#cloud-agents-api-limits).

Each page reads up to 2,000 entries, and about 2 MiB, from each of the two streams a Build logs to: its Docker image build, and its clone, install, and setup output. A longer log takes several pages. Grok Build cuts an entry longer than 1,024 characters, or 8,192 in the Docker image build, when it writes the entry, and ends it with ` [truncated]`.

You can read the log of any Build that [Get An Environment Build](#get-an-environment-build) returns, except in two cases. Both return `403 repository_access`:

- **A member who can't access every repository the environment has now.** On a team environment, a member whose connected source control account can't access all of the environment's current repositories gets this error, as in the dashboard. Team admins and team service account API keys don't need that access. A user-scoped token gets the check of the member it acts for.
- **An API key limited to certain repositories**, or a user-scoped token it minted, when a repository the Build ran is outside that limit, or the Build ran no repository at all. That includes a repository the environment has since dropped, and one the Build checked out that its saved configuration doesn't name. The key also gets this error when the Build's saved configuration can't be read, or when a finished Build saved no configuration and recorded no checkout. While a running Build has saved neither yet, as in its first moments, the key gets empty pages instead.

Grok Build keeps a Build's log for 10 days after its last line, and keeps about the last 10,000 entries of each stream. After 10 days, the first page has empty `text`, and `complete` is `true`.

A `5xx` response with `upstream_error` means the log service failed, was unreachable, or timed out, or Grok Build couldn't decide a member's repository access. Retry with the same `cursor`. A `500 internal_error` means the endpoint itself failed.

#### Path parameters

`id` string — Environment ID.

`buildId` string — ID of one of the environment's Builds. Any other build ID returns 404 build\_not\_found.

#### Query parameters

`cursor` string (optional) — nextCursor from the previous response. Omit it to read from the start of the log. An earlier nextCursor reads again from its position. A value that isn't a nextCursor from this endpoint returns 400 validation\_error, except a well-formed cursor that names no position, which reads from the start.

#### Response fields

`text` string — Log text after the cursor as whole lines, oldest first, formatted as the dashboard shows it. Command output appears as written, including ANSI color codes. Secret values appear as \[REDACTED], and the bodies of Grok Build's own install commands as \<system command body hidden>. Empty when there's nothing new.

`nextCursor` string — A cursor for the next page. Always present, including on the last page.

`complete` boolean — true when the Build had finished before the page was read and the page reached the end of its log. While it's false, call again with nextCursor. A cancelled Build counts as finished as soon as its cancellation is requested, so a few more lines can arrive after complete is true.

`status` string — The Build's status when the page was read: IN\_PROGRESS, SUCCEEDED, FAILED, CANCELLED, or SKIPPED.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/builds/bld-20261020-0f2a6c1e-3b7d-4e59-9a41-8c2d7e6f5a10/logs \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "text": "[2026-10-20T14:03:10.002Z] [INSTALL] Command: install - npm ci\n[2026-10-20T14:03:41.315Z] added 1342 packages in 31s\n[2026-10-20T14:03:41.402Z] [INSTALL] Exit code: 0\n",
  "nextCursor": "eyJzIjoiMTc5MjUwNTAyMTQwMi0wIiwiZCI6IjE3OTI1MDQ5Nzg4NzQtMCJ9",
  "complete": false,
  "status": "IN_PROGRESS"
}
```

Print a Build's log as it's written, and stop when the Build finishes. After a page of 2,000 lines or more, which can have more output behind it, the loop reads the next page right away. Otherwise it waits 5 seconds while the Build runs:

```bash
url=https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/builds/bld-20261020-0f2a6c1e-3b7d-4e59-9a41-8c2d7e6f5a10/logs
cursor=
while page=$(curl --silent --show-error --fail --retry 5 -u YOUR_API_KEY: "$url${cursor:+?cursor=$cursor}"); do
  jq --join-output '.text' <<< "$page"
  [ "$(jq '.complete' <<< "$page")" = true ] && break
  cursor=$(jq --raw-output '.nextCursor' <<< "$page")
  if [ "$(jq --raw-output '.status' <<< "$page")" = IN_PROGRESS ] &&
    [ "$(jq --join-output '.text' <<< "$page" | wc -l)" -lt 2000 ]; then
    sleep 5
  fi
done
```

### Get the active build

Find out what an agent you start on this environment boots from: one of its Builds, or Grok Build's default image.

#### Path parameters

`id` string — Environment ID.

#### Response fields

`type` string — build when the agent starts from a Build, or universal\_image when it starts on Grok Build's default image.

`buildId` string (optional) — ID of the Build the agent starts from. Set when type is build.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/environments/8f14e45f-ceea-4e6b-9c3a-1d2e3f4a5b6c/builds/active \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "type": "build",
  "buildId": "bld-20260930-3c59dc04-8a1d-4b6e-9f2a-7e5d1c0b9a8f"
}
```

## Notes

- `"start": "sudo service docker start"` in the examples runs inside the Cloud Agent environment each time an agent starts, not on the machine that calls the API.
- These are Grok Build environments, not Claude Code or Codex environments (skills `anthropic-claude-code-surfaces`, `openai-codex`). Source text keeps `.cursor/environment.json` verbatim.
- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-23)

## Related

- [api-endpoints-secrets.md](./api-endpoints-secrets.md)
- [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md)
- [builds.md](./builds.md)
- [setup.md](./setup.md)
