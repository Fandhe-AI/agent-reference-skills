---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API: projects

Beta endpoints to create, read, update, and archive Projects. A Project's coordinator is an agent that plans larger bodies of work and delegates it to other agents.

## Signature / Usage

A first request from this page (all operations are under Options / Props):

```bash
curl --request POST \
  --url https://api.cursor.com/v1/projects \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "prompt": {
      "text": "Move checkout from the legacy payments client to the new one"
    },
    "name": "Payments migration",
    "model": {
      "id": "composer-2"
    },
    "repos": [
      {
        "url": "https://github.com/your-org/your-repo",
        "startingRef": "main"
      }
    ],
    "appearance": {
      "icon": "rocket",
      "color": "blue"
    }
  }'
```

## Options / Props

### Projects

[Projects](../agents-window/projects.md) take on larger bodies of work: a coordinator agent plans the work and delegates it to other agents. Use these endpoints to create Projects, join a teammate's Project, read the Projects you own or have joined, list the agents your coordinator started, choose who can join the Projects you own, invite teammates or revoke their invites, and update or archive them. A service account can also create a Project of its own; see [Service Account Projects](#service-account-projects).

> [!NOTE]
> Beta
>
> The Projects endpoints are in beta and may change before general availability.

- **Joining, invites, and access need a user API key.** Joining a Project, inviting teammates, listing or revoking its invites, or changing who can join or use it, with a service account API key returns `403 user_required`. A service account works in a person's team Project through [Project chats](#project-chats), or creates a Project of its own as described in [Service Account Projects](#service-account-projects).
- **Only the owner changes a Project.** A Project a service account created is owned by that service account. Teammates who joined a [multiplayer Project](../agents-window/projects.md) can read it and list their own coordinator's agents. Updating a Project or its access, archiving, and unarchiving a Project you don't own returns `403 owner_required`.
- **A team admin can turn Projects off.** Creating a Project on that team then returns `403 projects_disabled`, and the team's Projects return `404 project_not_found`.

##### Working with a project

A Project's coordinator is an agent. Its ID is the Project's `coordinatorAgentId`, and you talk to it with the agent endpoints:

- **Read its replies** with [Stream An Agent](./api-endpoints-agents-runs.md#stream-an-agent) on `coordinatorAgentId`. Each message the coordinator sends arrives as one `assistant` event. The stream stays open across the coordinator's runs, including the ones it starts when its agents report back. Connect right after [Create A Project](#create-a-project) to see the first run.
- **Send it a message** with [Send A Follow-Up Or Steer](./api-endpoints-agents-runs.md#send-a-follow-up-or-steer) on `coordinatorAgentId`. While the coordinator is working, a follow-up returns `409 agent_busy`. Send `"delivery": "steer"` to hand the message to the running turn, or to queue it as the next follow-up.
- **Follow the work it delegated** with [List Project Agents](#list-project-agents), and stream any of those agents the same way.

The run endpoints carry the same replies for one run: [Stream A Run](./api-endpoints-agents-runs.md#stream-a-run) sends each message as an `assistant` event, and a run's `result` from [Get A Run](./api-endpoints-agents-runs.md#get-a-run) is the last message the coordinator sent in it. The agent stream is the simpler choice because one connection covers every run. In a Project you joined, `coordinatorAgentId` is your own coordinator, and the same endpoints apply.

##### Service account projects

A service account API key can call [Create A Project](#create-a-project). The service account owns the Project it creates.

The service account works in its Project in two ways:

- **Chats.** Open, follow up on, list, and read [Project chats](#project-chats) in it, the same way as in a person's Project. There's no switch to turn on, but Project chats must be available for your team.
- **The coordinator.** The Project's ID is also its coordinator's agent ID, so [Working With A Project](#working-with-a-project) applies: send prompts with [Send A Follow-Up Or Steer](./api-endpoints-agents-runs.md#send-a-follow-up-or-steer), read replies with [Stream An Agent](./api-endpoints-agents-runs.md#stream-an-agent) or [List Runs](./api-endpoints-agents-runs.md#list-runs), and list its agents with [List Project Agents](#list-project-agents).

It renames, archives, and unarchives the Project with [Update A Project](#update-a-project), [Archive A Project](#archive-a-project), and [Unarchive A Project](#unarchive-a-project).

- **Only the owning service account works in it.** [List Projects](#list-projects) returns the Project to the service account that created it. Other service accounts get `403 service_accounts_not_allowed` on its chats. People can't join it, send it prompts, rename it, or archive it.
- **People can still see it.** Teammates who can see the team's agents can read the Project and its chats, but can't change anything. Team admins can see the runs it starts, as for any service account.
- **A private Project refuses chats.** If the Project is made private, creating or messaging a chat returns `403 service_accounts_not_allowed` to everyone, including the owning service account.

##### Self-hosted projects

A Project can run on your [self-hosted machines](./self-hosted.md). [Create A Project](#create-a-project) takes the same `env` as [Create An Agent](./api-endpoints-agents-runs.md#create-an-agent), so the coordinator can run on a self-hosted pool (`{ "type": "pool", "name": "your-pool" }`) or on a specific machine (`{ "type": "machine", "name": "your-machine" }`). The same team settings and API key rules apply as when you start an agent there.

Where the Project runs decides where its [Project chats](#project-chats) run:

- **Grok Build's cloud** (no `env`): chats run in Grok Build's cloud.
- **One named team pool**: chats run on that pool.
- **A specific machine, a pool without a name, or more than one pool**: creating or messaging a chat returns `403 feature_unavailable`, and the message points to the alternative below.

A chat in a Project on a team pool also returns `403 feature_unavailable` when your team has turned off self-hosted workers, or when chats on self-hosted pools aren't available for your team yet.

To use chats with your own machines otherwise, create the Project without `env`, so its coordinator and chats run in Grok Build's cloud. The coordinator can still start workers on your self-hosted pools. The first time it uses a pool or machine, the Project's owner approves it in the Project, unless a team admin has turned on **Automatically allow agents to use self-hosted machines** in the [Cloud Agents security settings](./settings.md).

A Project a service account owns can run on a pool, and its coordinator can start workers on pools, but neither can use a specific machine. A service account can't approve placements, so its Project starts workers on your pools only when **Automatically allow agents to use self-hosted machines** is on.

##### Errors

Errors from these endpoints use the same body as the rest of this API, `{ "error": { "code": "...", "message": "..." } }`. Branch on `code`; the `message` wording can change. Any of these endpoints can return:

- `403 feature_unavailable` - Your account doesn't have API access.
- `403 plan_required` - Your account is on the free plan.
- `429 rate_limit_exceeded` - Too many requests. Creating, joining, or inviting to a Project allows 30 a minute and 300 an hour each; revoking invites shares the inviting limit. Getting a Project, its access, or its invites allows 300 a minute and 6,000 an hour, shared. Listing Projects or a Project's agents allows 200 a minute and 4,000 an hour. Updating a Project or its access, archiving, and unarchiving allow 100 a minute and 1,000 an hour. The `Retry-After` header says when to try again.
- `500 internal_error` - Something went wrong on Grok Build's side.

Each endpoint below lists its own errors.

#### Create a project

**POST /v1/projects**

Create a Project and immediately enqueue its initial run. The response returns both the durable `project` and the initial `run`, which starts the Project's coordinator agent. With a `prompt`, that run works on your prompt. To message the coordinator and read its replies, see [Working With A Project](#working-with-a-project). A service account API key can also create a Project; see [Service Account Projects](#service-account-projects).

##### Request body

`prompt` object (optional) — The task prompt for the coordinator, including optional images. When omitted, the coordinator opens the Project with a greeting and waits for your first message.

`prompt.text` string (required if \`prompt\` provided) — The instruction text for the coordinator.

`prompt.images` array (optional) — Image inputs for the prompt. Each entry must include either data (base64-encoded bytes with a required mimeType) or url (an http or https URL that Grok Build fetches). Maximum 5 images, 15 MB each. Supported MIME types: image/png, image/jpeg, image/gif, image/webp.

`model` object (optional) — Model selection for the coordinator. When omitted, Grok Build uses your user default model, then your team default model, then a system default.

`model.id` string (required if \`model\` provided) — An explicit model ID returned by GET /v1/models (for example, claude-4-sonnet-thinking).

`model.params` array (optional) — Per-model parameters to apply to the run, such as reasoning effort or context window size. Each item has an id and value. Use only parameters supported by the selected model. Call GET /v1/models to discover the valid id/params combinations.

`name` string (optional) — Display name for the Project, 1 to 100 characters.

`env` object (optional) — Execution environment target, with the same fields as in Create An Agent. Use a named cloud environment, or route to a pool or machine you host; the coordinator runs there. Where the Project runs decides where its chats can run; see Self-Hosted Projects. Mutually exclusive with explicit repos when selecting a named managed environment.

`repos` array (optional) — Repository configuration, with the same fields and limits as in Create An Agent. Mutually exclusive with a named cloud environment. Omit both repos and env to start a no-repo Project.

`appearance` object (optional) — The Project's icon and color. Send both fields, or leave appearance out.

- `icon` *string* - An icon name of 1 to 64 letters, numbers, or hyphens, such as `rocket`.
- `color` *string* - One of `default`, `green`, `cyan`, `blue`, `purple`, `magenta`, `orange`, `yellow`, `red`, or `brand`.

`files` array (optional) — Files to write into the Project's shared context before the coordinator's first run. The coordinator and every other agent in the Project can read them. Maximum 50 files, 256 KiB each, and 2 MiB in total. The 201 response then includes files, with each written file's path, sizeBytes, and etag. Can't be combined with projectId; leave it out so Grok Build mints the ID.

- `path` *string* - Where the file goes in the store, such as `docs/brief.md`. At most 512 UTF-8 bytes, and unique within the request. Blank paths (empty or only whitespace) are refused, as are paths that start or end with `/`, have an empty, `.`, or `..` segment, or contain a backslash or control character. Grok Build reserves the top-level `inbox/` and `artifacts/` folders and any folder or file name starting with `.cursor`, so paths there are refused too.
- `content` *string* - The file's text, stored as UTF-8. Send exactly one of `content` and `contentBase64`.
- `contentBase64` *string* - The file's bytes, base64-encoded, for binary files such as images.
- `mimeType` *string (optional)* - The file's media type, such as `text/markdown`. Defaults to `text/plain; charset=utf-8` for `content` and `application/octet-stream` for `contentBase64`.

`projectId` string (optional) — Client-supplied Project identifier in the form bc-\<uuid>. Useful for idempotent create flows; re-POSTing the same projectId returns 409 project\_id\_conflict rather than creating a duplicate. A Project's ID is also its coordinator agent's ID, so an ID that any agent already uses returns the same error. Can't be combined with files.

Besides the shared errors, this endpoint returns `400 validation_error` for an invalid body, including any field not listed above and `files` sent with a `projectId`; `400 missing_body` for a request with no body; `403 projects_disabled` when your team turned Projects off; `403 storage_not_allowed` for a request with `files` when your privacy settings don't let Grok Build store data; and `409 project_id_conflict` for a `projectId` already in use. It can also return the errors [Create An Agent](./api-endpoints-agents-runs.md#create-an-agent) returns for `prompt`, `model`, `env`, and `repos`.

```bash
curl --request POST \
  --url https://api.cursor.com/v1/projects \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "prompt": {
      "text": "Move checkout from the legacy payments client to the new one"
    },
    "name": "Payments migration",
    "model": {
      "id": "composer-2"
    },
    "repos": [
      {
        "url": "https://github.com/your-org/your-repo",
        "startingRef": "main"
      }
    ],
    "appearance": {
      "icon": "rocket",
      "color": "blue"
    }
  }'
```

**Response:**

```json
{
  "project": {
    "id": "bc-00000000-0000-0000-0000-000000000001",
    "name": "Payments migration",
    "status": "ACTIVE",
    "appearance": {
      "icon": "rocket",
      "color": "blue"
    },
    "coordinatorAgentId": "bc-00000000-0000-0000-0000-000000000001",
    "createdAt": "2026-04-13T18:30:00.000Z",
    "updatedAt": "2026-04-13T18:30:00.000Z",
    "url": "https://cursor.com/agents/bc-00000000-0000-0000-0000-000000000001"
  },
  "run": {
    "id": "run-00000000-0000-0000-0000-000000000001",
    "agentId": "bc-00000000-0000-0000-0000-000000000001",
    "status": "CREATING",
    "createdAt": "2026-04-13T18:30:00.000Z",
    "updatedAt": "2026-04-13T18:30:00.000Z"
  }
}
```

#### List projects

**GET /v1/projects**

List the Projects you own or have joined, newest first. A service account API key lists the Projects that service account created.

##### Query parameters

`limit` number (optional) — Number of Projects to return. Default: 20, Max: 100.

`cursor` string (optional) — Pagination cursor from nextCursor on the previous response.

`includeArchived` boolean (optional, default: true) — Whether to include archived Projects in the response.

##### Response fields

`items` array — Projects, with the same fields as Get A Project.

`nextCursor` string (optional) — Pagination cursor for the next page. Omitted, not returned as null, when there are no more pages.

> [!NOTE]
>
> Projects are ordered by when your own coordinator in each one started: when you created the Project, or when you joined it. A page can hold fewer than `limit` Projects, or none, while `nextCursor` is still set. Keep paging until `nextCursor` is absent.

Besides the shared errors, this endpoint returns `400 validation_error` for a `limit` outside 1 to 100, any other query parameter, or a `cursor` it didn't return.

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/projects?limit=20' \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "id": "bc-00000000-0000-0000-0000-000000000001",
      "name": "Payments migration",
      "status": "ACTIVE",
      "appearance": {
        "icon": "rocket",
        "color": "blue"
      },
      "coordinatorAgentId": "bc-00000000-0000-0000-0000-000000000001",
      "createdAt": "2026-04-13T18:30:00.000Z",
      "updatedAt": "2026-04-13T18:45:00.000Z",
      "url": "https://cursor.com/agents/bc-00000000-0000-0000-0000-000000000001"
    }
  ],
  "nextCursor": "g3Jt9kQpZx2LwVh7Rb0sNe4u"
}
```

#### Get a project

Retrieve durable metadata for a Project. To follow its work, list your coordinator's agents with [List Project Agents](#list-project-agents).

##### Path parameters

`id` string — Unique identifier for the Project (for example, bc-00000000-0000-0000-0000-000000000001). The ID of your own coordinator in a Project you joined also works.

##### Response fields

`id` string — Unique Project identifier. It's also the ID of the owner's coordinator agent.

`name` string (optional) — Display name. Omitted when no name has been set.

`status` string — Project lifecycle status:

- `ACTIVE` - The Project is in use.
- `ARCHIVED` - The Project was archived, or its owner's coordinator was stopped.

`appearance` object (optional) — The Project's icon and color. Omitted when the Project has none.

`coordinatorAgentId` string (optional) — Your own coordinator agent in the Project: the Project's id when you own it, or the coordinator Grok Build started when you joined. Omitted when you joined the Project and your coordinator there was archived or stopped.

`url` string — URL to view the Project in the Grok Build web app.

`createdAt`, `updatedAt` string

When the Project was created and last updated, in ISO 8601 format.

Besides the shared errors, this endpoint returns `400 validation_error` when `id` isn't in the form `bc-<uuid>` and `404 project_not_found` when you can't see the Project.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001 \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "id": "bc-00000000-0000-0000-0000-000000000001",
  "name": "Payments migration",
  "status": "ACTIVE",
  "appearance": {
    "icon": "rocket",
    "color": "blue"
  },
  "coordinatorAgentId": "bc-00000000-0000-0000-0000-000000000001",
  "createdAt": "2026-04-13T18:30:00.000Z",
  "updatedAt": "2026-04-13T18:45:00.000Z",
  "url": "https://cursor.com/agents/bc-00000000-0000-0000-0000-000000000001"
}
```

#### List project agents

List the agents your coordinator in a Project started, newest first.

##### Path parameters

`id` string — Unique identifier for the Project.

##### Query parameters

`limit` number (optional) — Number of agents to return. Default: 20, Max: 100.

`cursor` string (optional) — Pagination cursor from nextCursor on the previous response.

##### Response fields

`items` array — Agents, with the same fields as Get An Agent.

`nextCursor` string (optional) — Pagination cursor for the next page. Omitted, not returned as null, when there are no more pages.

> [!NOTE]
>
> The list covers your own coordinator's agents, up to its 1,000 newest, and leaves out agents you can't read. It's empty when you joined the Project and your coordinator there was archived or stopped.

Besides the shared errors, this endpoint returns `400 validation_error` when `id` isn't in the form `bc-<uuid>`, for a `limit` outside 1 to 100, any other query parameter, or a `cursor` it didn't return, and `404 project_not_found` when you can't see the Project.

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/agents?limit=20' \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "id": "bc-00000000-0000-0000-0000-000000000002",
      "name": "Move refunds to the new payments client",
      "status": "ACTIVE",
      "env": {
        "type": "cloud"
      },
      "repos": [
        {
          "url": "https://github.com/your-org/your-repo",
          "startingRef": "main"
        }
      ],
      "workOnCurrentBranch": false,
      "autoCreatePR": true,
      "url": "https://cursor.com/agents/bc-00000000-0000-0000-0000-000000000002",
      "createdAt": "2026-04-13T18:40:00.000Z",
      "updatedAt": "2026-04-13T18:45:00.000Z",
      "latestRunId": "run-00000000-0000-0000-0000-000000000002"
    }
  ],
  "nextCursor": "bc-00000000-0000-0000-0000-000000000002"
}
```

#### Update a project

Rename a Project, change its appearance, or both. Only the Project's owner can update it. The response is `204` with no body.

##### Path parameters

`id` string — Unique identifier for the Project.

##### Request body

Send at least one of these fields.

`name` string (optional) — New display name. Maximum 100 characters.

`appearance` object (optional) — New icon, color, or both, with the same values as in Create A Project. Send one field to change it and keep the other. A Project without an appearance needs both.

Besides the shared errors, this endpoint returns `400 validation_error` for an invalid body, including an empty one or any field not listed above; `400 missing_body` for a request with no body; `403 owner_required` when you don't own the Project; `404 project_not_found` when you can't see it; and `409 project_archived` when it's archived.

```bash
curl --request PATCH \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001 \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "name": "Payments migration, phase 2",
    "appearance": {
      "color": "green"
    }
  }'
```

**Response:** `204 No Content`

#### Archive a project

Archive a Project. Archived Projects remain readable but can't be updated until unarchived. Use this for reversible "soft delete" flows. Only the Project's owner can archive it.

> [!NOTE]
>
> Archive is idempotent; re-archiving an already-archived Project returns `200` with no change. You don't need to check current state before calling.

##### Path parameters

`id` string — Unique identifier for the Project.

Besides the shared errors, this endpoint returns `400 validation_error` when `id` isn't in the form `bc-<uuid>`, `403 owner_required` when you don't own the Project, and `404 project_not_found` when you can't see it.

```bash
curl --request POST \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/archive \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "id": "bc-00000000-0000-0000-0000-000000000001"
}
```

#### Unarchive a project

Unarchive a Project so it can be updated again. Only the Project's owner can unarchive it.

> [!NOTE]
>
> Unarchive is idempotent; calling it on an already-active Project returns `200` with no change.

##### Path parameters

`id` string — Unique identifier for the Project.

Besides the shared errors, this endpoint returns `400 validation_error` when `id` isn't in the form `bc-<uuid>`, `403 owner_required` when you don't own the Project, and `404 project_not_found` when you can't see it.

```bash
curl --request POST \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/unarchive \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "id": "bc-00000000-0000-0000-0000-000000000001"
}
```

#### Join a project

Join a teammate's [multiplayer Project](../agents-window/projects.md). Joining starts your own coordinator in the Project, which opens with a kickoff turn, and returns `201` with the Project. If you already have a session in the Project, or you own it, the response is `200` with the same body. Your coordinator's ID is `project.coordinatorAgentId`; talk to it as described in [Working With A Project](#working-with-a-project).

You need an invite, sent from the app or with [Invite To A Project](#invite-to-a-project), unless the owner opened the Project to its team with [Update Project Access](#update-project-access). To check first, call [Get Project Access](#get-project-access). Joining requires a user API key on the Project's team; the owner can join from any team.

##### Path parameters

`id` string — Unique identifier for the Project.

##### Request body

`model` object (optional) — Model selection for your coordinator, with the same fields as in Create A Project. Omit it, or send no body, to use the configured default.

##### Response fields

`project` object — The Project, with the same fields as Get A Project. Its coordinatorAgentId is your coordinator.

Besides the shared errors, this endpoint returns `400 validation_error` for an invalid body, including any field not listed above; `400 invalid_model` for a model [Create A Project](#create-a-project) would refuse; `403 user_required` for a service account API key; `403 feature_unavailable` when Projects aren't enabled for your account; `403 project_not_joinable` when the Project can't be joined, with the cause in the error's `reason`: `invite_required` (ask the owner for an invite), `not_person_owned`, `self_hosted`, `privacy_mode`, `unsupported_repository`, or `owner_gate_off`; `404 project_not_found` when you can't see the Project, when your API key is limited to repositories that leave out the Project's repository, or when your key is on another team and you don't own the Project; `409 project_archived` when the Project is archived; `409 project_session_starting` when your session in the Project is still starting, so try again shortly; and `503 upstream_error` when Grok Build couldn't check who can join. Retry after the number of seconds in the `Retry-After` header.

```bash
curl --request POST \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/join \
  -u YOUR_API_KEY:
```

**Response:** `201 Created`

```json
{
  "project": {
    "id": "bc-00000000-0000-0000-0000-000000000001",
    "name": "Payments migration",
    "status": "ACTIVE",
    "coordinatorAgentId": "bc-00000000-0000-0000-0000-000000000005",
    "createdAt": "2026-04-13T18:30:00.000Z",
    "updatedAt": "2026-04-13T18:45:00.000Z",
    "url": "https://cursor.com/agents/bc-00000000-0000-0000-0000-000000000001"
  }
}
```

**Error response:** `403 Forbidden`

```json
{
  "error": {
    "code": "project_not_joinable",
    "message": "Ask this Project's owner for an invite to join it.",
    "reason": "invite_required"
  }
}
```

#### Get project access

Read who can join a Project without an invite, whether service accounts can work in it, your role in it, and whether [Join A Project](#join-a-project) would let you in. Anyone who can see the Project with [Get A Project](#get-a-project) can call this.

##### Path parameters

`id` string — Unique identifier for the Project. The ID of your own coordinator in a Project you joined also works.

##### Response fields

`projectId` string — The Project's ID.

`generalAccess` string — The owner's choice of who can join without an invite:

- `invite_only` - Only people the owner invited.
- `team` - Anyone on the Project's team.

`serviceAccounts` string — Whether the team's service accounts can work in the Project through Project chats: allowed or blocked. A Project with no team, or a private Project, always reads blocked. A Project a service account owns has no switch: it reads allowed to the service account that owns it and blocked to everyone else, and nobody can change it. See Allowing Service Accounts.

`you` object — Your relationship to the Project.

`you.role` string — owner, member (you have a session in the Project), invitee (you have a pending invite), or none.

`you.canJoin` boolean — Whether Join A Project would give you a session or return the one you have.

`you.notJoinableReason` string (optional) — Why you can't join. Present only when canJoin is false and Grok Build knows why:

- `user_required` - The request used a service account API key, which can't join a Project.
- `no_repository_access` - Your API key is limited to repositories that leave out the Project's repository, or you can't access that repository.
- `other_team` - Your API key is on another team than the Project, and you don't own it.
- `invite_required` - The Project is invite-only and you have no invite.
- `not_person_owned`, `owner_gate_off`, `archived`, `self_hosted`, `privacy_mode`, `unsupported_repository`, `github_not_connected`, or `github_sign_in_required` - The Project, or your account, doesn't allow joining.

Besides the shared errors, this endpoint returns `400 validation_error` when `id` isn't in the form `bc-<uuid>`; `403 feature_unavailable` when Projects aren't enabled for your account; `404 project_not_found` when you can't see the Project; and `503 upstream_error` when Grok Build couldn't check who can join. Retry after the number of seconds in the `Retry-After` header. The owner always gets an answer.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/access \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "projectId": "bc-00000000-0000-0000-0000-000000000001",
  "generalAccess": "invite_only",
  "serviceAccounts": "blocked",
  "you": {
    "role": "none",
    "canJoin": false,
    "notJoinableReason": "invite_required"
  }
}
```

#### Update project access

Choose who can join a Project without an invite, or whether service accounts can work in it. Only the Project's owner can change these, with a user API key, so nobody can change them on a Project a service account owns. The response has the same fields as [Get Project Access](#get-project-access), read from the stored values, with `you.role` set to `owner`.

##### Path parameters

`id` string — Unique identifier for the Project.

##### Request body

Send exactly one of these fields.

`generalAccess` string (required unless \`serviceAccounts\` provided) — team lets anyone on the Project's team join. invite\_only limits joining to people you invite.

`serviceAccounts` string (required unless \`generalAccess\` provided) — allowed lets the team's service accounts work in the Project through Project chats. blocked stops them, as described in Allowing Service Accounts. Only a Project owned by a team can allow service accounts. Sending blocked for a Project with no team returns 200 with blocked and changes nothing.

Besides the shared errors, this endpoint returns `400 validation_error` for an invalid body, including one with both fields or any field not listed above; `400 missing_body` for a request with no body; `403 user_required` for a service account API key; `403 feature_unavailable` when Projects aren't enabled for your account; `403 owner_required` when you don't own the Project; `404 project_not_found` when you can't see the Project; `409 project_archived` when it's archived; `409 project_has_no_team` for `"serviceAccounts": "allowed"` on a Project with no team; `409 project_private` for `"serviceAccounts": "allowed"` on a private Project; and `503 upstream_error` when Grok Build couldn't save the setting. Retry after the number of seconds in the `Retry-After` header.

```bash
curl --request PATCH \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/access \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "serviceAccounts": "allowed"
  }'
```

**Response:**

```json
{
  "projectId": "bc-00000000-0000-0000-0000-000000000001",
  "generalAccess": "team",
  "serviceAccounts": "allowed",
  "you": {
    "role": "owner",
    "canJoin": true
  }
}
```

#### Invite to a project

Invite teammates to a [multiplayer Project](../agents-window/projects.md), the same way as sharing it in the app. Each new invitee gets the usual invite notification and email, and can then [join the Project](#join-a-project). The Project's owner and the teammates who joined it can invite, and [Revoke A Project Invite](#revoke-a-project-invite) cancels an invite. Retrying a request is safe: invites it already sent stay as they are.

##### Path parameters

`id` string — Unique identifier for the Project. The ID of your own coordinator in a Project you joined also works.

##### Request body

`invitees` array (required) — 1 to 10 teammates to invite. Each entry is an object with exactly one of these fields:

- `userId` *string* - The teammate's `user_` ID, as the Admin API's [team members list](https://docs.grok.com/build/agents-window/account/teams/admin-api#get-team-members) returns it.
- `email` *string* - The teammate's email address, up to 254 characters.

##### Response fields

`projectId` string — The Project's ID.

`results` array — One result per entry in invitees, in the same order. Each result repeats the entry's userId or email and adds a status:

- `invited` - Grok Build invited the teammate.
- `already_invited` - The teammate already has an invite to the Project. It stays as it is, with its original sender.
- `already_member` - The teammate owns the Project or has already joined it.
- `not_a_teammate` - The user ID or email doesn't belong to a current member of the Project's team. Grok Build doesn't send it a team invite.
- `unavailable` - Projects aren't available for this teammate yet.

Besides the shared errors, this endpoint returns `400 validation_error` for an invalid body, including a `userId` that isn't a `user_` ID and any field not listed above; `400 missing_body` for a request with no body; `403 user_required` for a service account API key; `403 feature_unavailable` when Projects aren't enabled for your account; `403 member_required` when you don't own the Project and haven't joined it; `403 project_not_joinable` when the Project can't be shared, with the cause in the error's `reason`: `self_hosted`, `unsupported_repository`, or `owner_gate_off`; `404 project_not_found` when you can't see the Project, when your API key is limited to repositories that leave out the Project's repository, or when your key is on another team and you don't own the Project; and `409 project_archived` when the Project is archived.

```bash
curl --request POST \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/invites \
  -u YOUR_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "invitees": [
      { "userId": "user_PDSPmvukpYgZEDXsoNirw3CFhy" },
      { "email": "sam@example.com" },
      { "email": "someone@elsewhere.com" }
    ]
  }'
```

**Response:**

```json
{
  "projectId": "bc-00000000-0000-0000-0000-000000000001",
  "results": [
    { "userId": "user_PDSPmvukpYgZEDXsoNirw3CFhy", "status": "invited" },
    { "email": "sam@example.com", "status": "already_member" },
    { "email": "someone@elsewhere.com", "status": "not_a_teammate" }
  ]
}
```

#### List project invites

List the teammates invited to a Project who haven't joined it yet. Anyone who can see the Project with [Get A Project](#get-a-project) can call this, with a user API key. On an invite-only Project, only its owner, the teammates who joined it, and the people invited to it see the invites; anyone else gets an empty `items`.

##### Path parameters

`id` string — Unique identifier for the Project. The ID of your own coordinator in a Project you joined also works.

##### Response fields

`items` array — The pending invites, each with:

- `userId` *string* - The invited teammate's `user_` ID.
- `displayName` *string* - The teammate's name.
- `email` *string (optional)* - The teammate's email address, when Grok Build has one.
- `invitedByYou` *boolean* - Whether you sent the invite.

Besides the shared errors, this endpoint returns `400 validation_error` when `id` isn't in the form `bc-<uuid>`; `403 user_required` for a service account API key; `403 feature_unavailable` when Projects aren't enabled for your account; and `404 project_not_found` when you can't see the Project, when your API key is limited to repositories that leave out the Project's repository, or when your key is on another team and you don't own the Project.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/invites \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "userId": "user_PDSPmvukpYgZEDXsoNirw3CFhy",
      "displayName": "Alex Rivera",
      "email": "alex@example.com",
      "invitedByYou": true
    }
  ]
}
```

#### Revoke a project invite

Cancel a teammate's pending invite to a Project. The Project's owner can revoke any pending invite; a teammate who joined the Project can revoke only the invites they sent. Revoking never removes anyone from the Project, and it works on archived Projects. It needs a user API key and takes no request body. Retrying is safe: a repeated request returns `not_invited`.

##### Path parameters

`id` string — Unique identifier for the Project.

`userId` string — The invited teammate's user\_ ID, as List Project Invites returns it.

##### Response fields

`projectId` string — The Project's ID.

`userId` string — The user\_ ID from the path.

`status` string — What happened:

- `revoked` - Grok Build removed the pending invite.
- `not_invited` - The teammate has no pending invite, so nothing changed.
- `already_member` - The teammate owns the Project or has joined it, so nothing changed.

Besides the shared errors, this endpoint returns `400 validation_error` when `id` isn't in the form `bc-<uuid>` or `userId` isn't a `user_` ID; `403 user_required` for a service account API key; `403 feature_unavailable` when Projects aren't enabled for your account; `403 member_required` when you don't own the Project and haven't joined it; `403 invite_sender_required` when you don't own the Project and didn't send the invite; and `404 project_not_found` when you can't see the Project.

```bash
curl --request DELETE \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/invites/user_PDSPmvukpYgZEDXsoNirw3CFhy \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "projectId": "bc-00000000-0000-0000-0000-000000000001",
  "userId": "user_PDSPmvukpYgZEDXsoNirw3CFhy",
  "status": "revoked"
}
```

### Project chats

A Project chat lets your automation work in a team [Project](../agents-window/projects.md), or in a Project its service account created, with a [service account API key](../account/service-accounts.md). Each chat is an agent owned by the service account. It plans and delegates inside the Project the way a coordinator does, and its workers report back to it.

> [!NOTE]
> Beta
>
> The Project chats endpoints are in beta and may change before general availability.

- **Use a service account API key.** A user API key gets `403 service_account_required`. The service account must belong to the Project's team, and a key limited to certain repositories needs the Project's repository in scope.
- **The Project must allow your service account.** In a Project a person owns, the owner turns on **Service Accounts** in the Project's invite menu; see [Allowing Service Accounts](#allowing-service-accounts). In a Project your service account created, only that service account can open chats, with no switch to turn on, and other service accounts get `403 service_accounts_not_allowed`; see [Service Account Projects](#service-account-projects).
- **The chat endpoints show only your service account's chats.** On the Project chat endpoints, a service account lists and reads only its own chats, and another service account's chat returns `404 chat_not_found`. Only the service account that owns a chat can send it prompts. This doesn't make a chat private: a team service account API key can read any of the team's agents, including other service accounts' chats, through the agent endpoints such as [Get An Agent](./api-endpoints-agents-runs.md#get-an-agent), [List Runs](./api-endpoints-agents-runs.md#list-runs), and [Stream An Agent](./api-endpoints-agents-runs.md#stream-an-agent).
- **One service account can keep 25 open chats per Project by default.** Your team's limit can differ. A prompt that would open another returns `409 chat_limit_reached`, and the error message gives your team's limit. [Archive](./api-endpoints-artifacts-lifecycle.md#archive-an-agent) a chat to free a slot. Prompts to your existing chats aren't affected.

##### Reading a chat's replies

Read a chat's replies with [Stream An Agent](./api-endpoints-agents-runs.md#stream-an-agent) on the chat's `id`. Each reply arrives as an `assistant` event. The stream stays open across the chat's runs, including the ones it starts after its workers report back. Each run's `result` from [Get A Run](./api-endpoints-agents-runs.md#get-a-run) is the last message the chat sent in it, and a `FINISHED` webhook's `runId` names the run. One run can answer several worker reports that arrived while the chat was busy.

[Create Or Message A Project Chat](#create-or-message-a-project-chat) returns `{ chat, run }`. The `run` is the turn your prompt started. Use it to check status with [Get A Run](./api-endpoints-agents-runs.md#get-a-run) or to stop the turn with [Cancel A Run](./api-endpoints-agents-runs.md#cancel-a-run), not to read the answer: the chat can answer in a later run. To send more prompts, post again with the same `conversationKey`, or use [Send A Follow-Up Or Steer](./api-endpoints-agents-runs.md#send-a-follow-up-or-steer) on the chat's `id`.

The `webhook` you send with the request that opens a chat receives a signed `statusChange` POST when each run of the chat finishes or errors, including runs your integration didn't start. Grok Build doesn't send one when a run starts. Each payload names the chat in a `chat` object with its `id`, `projectId`, and `conversationKey`. See [Webhooks](./api-webhooks.md).

##### Retrying a prompt

Send a `conversationKey` so you can retry safely. The same key always reaches the same chat, so a retried request becomes a follow-up on that chat:

- While the first prompt's run is still going, the retry returns `409 agent_busy`.
- Once that run has finished, the retry runs the prompt again.
- While the chat hasn't started yet, because the first request is still starting it or its start failed, the retry returns `409 agent_busy` for 2 minutes after the first request. After that, a retry starts the chat with its own prompt.

Without a `conversationKey`, every request opens a new chat.

##### Allowing service accounts

In a Project a person owns, the owner controls whether service accounts can work in it. In the Project, click **Invite**, or the row of faces in its place, and turn on **Service Accounts** ("Let your team's service accounts use this Project"). From the API, the owner sends `"serviceAccounts": "allowed"` to [Update Project Access](#update-project-access) with a user API key, and anyone who can see the Project reads the setting with [Get Project Access](#get-project-access). The switch is off by default, only the owner sees it, and a private Project, or one with no team, can't turn it on. While it's off:

- Creating or messaging a chat in the Project returns `403 service_accounts_not_allowed`.
- [Send A Follow-Up Or Steer](./api-endpoints-agents-runs.md#send-a-follow-up-or-steer) on an existing chat, or on one of its workers, returns `403 service_accounts_not_allowed` to the chat's own service account. Every other caller gets `404 agent_not_found`.
- A run already in progress can finish, and the service account can still read, cancel, and archive its chats.

A Project its owner makes private refuses follow-ups the same way, even if its switch was left on.

##### Project chat errors

Besides the errors any [Projects](#projects) endpoint can return, these endpoints can return:

- `403 feature_unavailable` - Project chats aren't available for your team, or the Project runs on your own machines where chats can't run. See [Self-Hosted Projects](#self-hosted-projects).
- `403 service_accounts_not_allowed` - The Project doesn't allow your service account: its owner turned service accounts off, the Project is private, or another service account owns it.
- `404 project_not_found` - The service account can't see the Project, including a private Project or one outside the key's repositories.
- `429 rate_limit_exceeded` - Too many requests. Creating or messaging a chat allows 60 a minute and 600 an hour. Getting a chat allows 300 a minute and 6,000 an hour. Listing chats or a chat's agents allows 200 a minute and 4,000 an hour.

#### Create or message a project chat

Send a prompt to a chat in a Project. The request opens a new chat unless `conversationKey` already names one of your chats, in which case the prompt is a follow-up on it. A new chat runs your prompt as its first turn. The response is `201` with the `chat` and the `run` the prompt started. Read the chat's replies on [Stream An Agent](./api-endpoints-agents-runs.md#stream-an-agent) with `chat.id`; see [Reading A Chat's Replies](#reading-a-chats-replies).

##### Path parameters

`id` string — Unique identifier for the Project.

##### Request body

`prompt` object (required) — The prompt for the chat, with text and optional images, the same as in Create An Agent.

`conversationKey` string (optional) — Your key for the conversation, 1 to 128 letters, digits, -, \_, ., or :. Prompts with the same key go to the same chat, so a retry with the key reaches the chat it opened. Without a key, each request opens a new chat. See Retrying A Prompt.

`model` object (optional) — Model selection, with the same fields as in Create An Agent. Omit it to use the configured default.

`mcpServers` array (optional) — Inline MCP server definitions for this prompt's run, with the same fields as in Create An Agent.

`webhook` object (optional) — Where to send a statusChange webhook when each run of the chat finishes or errors. Used only when the request starts a new chat. A request that reaches an existing chat through its conversationKey doesn't change the chat's webhook. See Webhooks.

- `url` *string* - An `https` URL, at most 2,048 characters.
- `secret` *string* - The signing secret, 32 to 256 characters inclusive.

Besides the shared errors, this endpoint returns `400 validation_error` for an invalid body, including any field not listed above or an invalid `conversationKey`; `403 feature_unavailable` when the Project runs on your own machines where chats can't run, as described in [Self-Hosted Projects](#self-hosted-projects); `403 service_accounts_not_allowed` when the Project doesn't allow your service account; `403 storage_not_allowed` when your privacy settings don't let Grok Build store data; `409 project_archived` when the Project is archived; `409 chat_limit_reached` when the prompt would open a chat past your limit of open chats; `409 agent_busy` when the chat is already running, or hasn't started yet within 2 minutes of its `conversationKey`'s first request; and `409 agent_archived` when the chat is archived. It can also return the errors [Create An Agent](./api-endpoints-agents-runs.md#create-an-agent) returns for `prompt`, `model`, and `mcpServers`.

```bash
curl --request POST \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/chats \
  -u YOUR_SERVICE_ACCOUNT_API_KEY: \
  --header 'Content-Type: application/json' \
  --data '{
    "prompt": {
      "text": "Triage the new checkout bug reports and start a fix for each one"
    },
    "conversationKey": "support-ticket-4821",
    "webhook": {
      "url": "https://example.com/webhooks/grok-build",
      "secret": "your-webhook-secret-of-at-least-32-characters"
    }
  }'
```

**Response:**

```json
{
  "chat": {
    "id": "bc-00000000-0000-0000-0000-000000000003",
    "projectId": "bc-00000000-0000-0000-0000-000000000001",
    "conversationKey": "support-ticket-4821",
    "status": "ACTIVE",
    "createdAt": "2026-04-13T18:30:00.000Z",
    "updatedAt": "2026-04-13T18:30:00.000Z",
    "url": "https://cursor.com/agents/bc-00000000-0000-0000-0000-000000000003"
  },
  "run": {
    "id": "run-00000000-0000-0000-0000-000000000003",
    "agentId": "bc-00000000-0000-0000-0000-000000000003",
    "status": "CREATING",
    "createdAt": "2026-04-13T18:30:02.000Z",
    "updatedAt": "2026-04-13T18:30:02.000Z"
  }
}
```

#### List project chats

List your service account's chats in a Project, newest first.

##### Path parameters

`id` string — Unique identifier for the Project.

##### Query parameters

`limit` number (optional) — Number of chats to return. Default: 20, Max: 100.

`cursor` string (optional) — Pagination cursor from nextCursor on the previous response.

##### Response fields

`items` array — Chats, with the same fields as Get A Project Chat.

`nextCursor` string (optional) — Pagination cursor for the next page. Omitted, not returned as null, when there are no more pages.

> [!NOTE]
>
> A page can hold fewer than `limit` chats while `nextCursor` is still set. Keep paging until `nextCursor` is absent.

Besides the shared errors, this endpoint returns `400 validation_error` when `id` isn't in the form `bc-<uuid>`, for a `limit` outside 1 to 100, any other query parameter, or a `cursor` it didn't return.

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/chats?limit=20' \
  -u YOUR_SERVICE_ACCOUNT_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "id": "bc-00000000-0000-0000-0000-000000000003",
      "projectId": "bc-00000000-0000-0000-0000-000000000001",
      "conversationKey": "support-ticket-4821",
      "status": "ACTIVE",
      "createdAt": "2026-04-13T18:30:00.000Z",
      "updatedAt": "2026-04-13T18:45:00.000Z",
      "url": "https://cursor.com/agents/bc-00000000-0000-0000-0000-000000000003"
    }
  ],
  "nextCursor": "0196a7c2-5b1e-7c3d-9f4a-2e8b6d1c0a57"
}
```

#### Get a project chat

Retrieve one of your service account's chats in a Project.

##### Path parameters

`id` string — Unique identifier for the Project.

`chatId` string — The chat's id.

##### Response fields

`id` string — Unique chat identifier. It's also the ID of the chat's agent, so the agent endpoints take it as id.

`projectId` string — The Project the chat belongs to.

`conversationKey` string (optional) — The conversationKey that opened the chat. Omitted when the chat was opened without one.

`status` string — Chat lifecycle status:

- `ACTIVE` - The chat is in use.
- `ARCHIVED` - The chat was archived or stopped.

`url` string — URL to view the chat in the Grok Build web app.

`createdAt`, `updatedAt` string

When the chat was created and last updated, in ISO 8601 format.

Besides the shared errors, this endpoint returns `400 validation_error` when `id` or `chatId` isn't in the form `bc-<uuid>` and `404 chat_not_found` when the chat isn't one of your service account's chats in this Project.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/chats/bc-00000000-0000-0000-0000-000000000003 \
  -u YOUR_SERVICE_ACCOUNT_API_KEY:
```

**Response:**

```json
{
  "id": "bc-00000000-0000-0000-0000-000000000003",
  "projectId": "bc-00000000-0000-0000-0000-000000000001",
  "conversationKey": "support-ticket-4821",
  "status": "ACTIVE",
  "createdAt": "2026-04-13T18:30:00.000Z",
  "updatedAt": "2026-04-13T18:45:00.000Z",
  "url": "https://cursor.com/agents/bc-00000000-0000-0000-0000-000000000003"
}
```

#### List project chat agents

List the agents a chat started, newest first, with the same paging and limits as [List Project Agents](#list-project-agents).

##### Path parameters

`id` string — Unique identifier for the Project.

`chatId` string — The chat's id.

##### Query parameters

`limit` number (optional) — Number of agents to return. Default: 20, Max: 100.

`cursor` string (optional) — Pagination cursor from nextCursor on the previous response.

##### Response fields

`items` array — Agents, with the same fields as Get An Agent.

`nextCursor` string (optional) — Pagination cursor for the next page. Omitted, not returned as null, when there are no more pages.

Besides the shared errors, this endpoint returns `400 validation_error` when `id` or `chatId` isn't in the form `bc-<uuid>`, for a `limit` outside 1 to 100, any other query parameter, or a `cursor` it didn't return, and `404 chat_not_found` when the chat isn't one of your service account's chats in this Project.

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/projects/bc-00000000-0000-0000-0000-000000000001/chats/bc-00000000-0000-0000-0000-000000000003/agents?limit=20' \
  -u YOUR_SERVICE_ACCOUNT_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "id": "bc-00000000-0000-0000-0000-000000000004",
      "name": "Fix the checkout total rounding bug",
      "status": "ACTIVE",
      "env": {
        "type": "cloud"
      },
      "repos": [
        {
          "url": "https://github.com/your-org/your-repo",
          "startingRef": "main"
        }
      ],
      "workOnCurrentBranch": false,
      "autoCreatePR": true,
      "url": "https://cursor.com/agents/bc-00000000-0000-0000-0000-000000000004",
      "createdAt": "2026-04-13T18:35:00.000Z",
      "updatedAt": "2026-04-13T18:45:00.000Z",
      "latestRunId": "run-00000000-0000-0000-0000-000000000004"
    }
  ]
}
```

## Notes

- Grok Build Projects are not Claude Code subagents or Codex subtasks (skills `anthropic-claude-code-extend`, `openai-codex`).
- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-23)

## Related

- [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md)
- [api-endpoints-environments.md](./api-endpoints-environments.md)
