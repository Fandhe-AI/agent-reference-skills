---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API: workers, pools, and claims

Endpoints to monitor Self-Hosted Machines workers, register durable pools, and run a pool controller: list pending requests, watch the queue over SSE, claim, mint session tokens, release, and fail claims. Paths keep the older `private-workers` name.

## Signature / Usage

### Worker tokens

#### Create a user-scoped worker token

**POST /v1/sub-tokens**

Create a one-hour user-scoped token for a worker to run as an active team member.

Requires an agent-scoped team service account API key. User-scoped tokens can't mint other user-scoped tokens.

> [!NOTE]
>
> The returned token expires after 1 hour and cannot refresh itself. Mint a new token with the service account API key when you need to refresh a running worker.

##### Request body

Specify exactly one of the following to identify the target user:

`forUserEmail` string (optional) — Active team member email. Case-insensitive.

`forUserId` integer (optional) — Active team member's numeric Grok Build user ID.

By email:

```bash
curl --request POST \
  --url https://api.cursor.com/v1/sub-tokens \
  --header "Authorization: Bearer $CURSOR_SERVICE_ACCOUNT_API_KEY" \
  --header "Content-Type: application/json" \
  --data '{
    "forUserEmail": "alice@company.com"
  }'
```

By user ID:

```bash
curl --request POST \
  --url https://api.cursor.com/v1/sub-tokens \
  --header "Authorization: Bearer $CURSOR_SERVICE_ACCOUNT_API_KEY" \
  --header "Content-Type: application/json" \
  --data '{
    "forUserId": 42
  }'
```

**Response:**

```json
{
  "accessToken": "eyJ...",
  "expiresAt": "2026-04-24T19:00:00.000Z",
  "userId": 42,
  "teamId": 456
}
```

## Options / Props

### Workers and pools

Monitor worker utilization and build autoscaling for your pools. Durable pools stay registered after the last worker disconnects, so you can scale to zero and bring capacity back when [pending requests](#list-pending-pool-requests) appear.

The endpoint paths keep the older `private-workers` name; they refer to the same [Self-Hosted Machines workers](./self-hosted.md).

Authenticate with an API key via Basic auth or Bearer token. The pool controller endpoints (pending requests, claims, and session tokens) require a team service account API key with the `agent` scope. The other endpoints also accept a user API key.

#### List workers

**GET /v0/private-workers**

List pool workers for the authenticated service account's team, newest first.

##### Query parameters

`status` string (optional, default: \`all\`) — Filter by worker status. One of all, in\_use, or idle.

`scope` string (optional, default: \`all\`) — Filter by worker scope. One of all, team\_pool, or personal.

`limit` integer (optional, default: 50) — Results per page. Range: 1 to 100.

`pageToken` string (optional) — Pagination cursor. Pass the nextPageToken from the previous response.

##### Response fields

`workers` array — Connected workers. Each entry includes:

- `workerId` *string*: Unique worker identifier. Auto-generated ids are UUIDs; workers started with `CURSOR_AGENT_WORKER_ID` report that custom id instead.
- `isInUse` *boolean*: Whether the worker currently has an assigned agent.
- `repoOwner`, `repoName` *string*—Primary repository metadata when the worker registered a git remote. Empty strings for any-repo workers.
- `repoUrl` *string (optional)*: Primary repository URL. Omitted for any-repo workers.
- `workspaceRootPath` *string*: Primary workspace path on the worker.
- `connectedAtMs` *integer*: Connection time in Unix milliseconds.
- `userId` *integer*: Owning user id. `0` for workers authenticated with a service account key.
- `teamId` *integer (optional)*—Team id for team pool workers.
- `serviceAccountId` *string (optional)*: Service account that authenticated the worker.
- `activeBcId` *string (optional)*: Id of the agent currently running on the worker, when in use.
- `name` *string (optional)*: Worker display name (`--name`, defaults to the machine hostname).

`totalCount` integer — Total workers matching the filter, across all pages.

`nextPageToken` string (optional) — Pagination cursor for pageToken. Omitted when there are no more pages.

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers?status=idle&scope=team_pool&limit=50" \
  -u "$CURSOR_API_KEY:"
```

**Response:**

```json
{
  "workers": [
    {
      "workerId": "a8574fe8-248e-424a-a078-7584a2b93724",
      "repoOwner": "acme",
      "repoName": "payments-service",
      "repoUrl": "https://github.com/acme/payments-service",
      "workspaceRootPath": "/home/agent/payments-service",
      "connectedAtMs": 1737306880000,
      "userId": 0,
      "teamId": 456,
      "serviceAccountId": "sa_abc123",
      "isInUse": false,
      "name": "gpu-worker-1"
    }
  ],
  "totalCount": 1
}
```

#### Get worker summary

**GET /v0/private-workers/summary**

Return connected and in-use worker counts for the authenticated user and their team. Use this to trigger scaling decisions when utilization is high.

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers/summary" \
  -u "$CURSOR_API_KEY:"
```

**Example scaling check:**

```typescript
const summary = await response.json();
const team = summary.teamSummary;
if (team && team.totalConnected > 0) {
  const utilization = team.inUse / team.totalConnected;
  if (utilization >= 0.9) {
    // Scale up: provision additional workers
  }
}
```

#### Get worker by ID

Retrieve a single pool worker by its ID.

##### Path parameters

`id` string — Unique identifier for the worker (for example, pw\_123).

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers/pw_123" \
  -u "$CURSOR_API_KEY:"
```

#### List workers by ID

**GET /v0/private-workers?workerIds=**

Read up to 100 workers in one call. Pool controllers use this to check which of their workers are still connected without calling [Get Worker By ID](#get-worker-by-id) once per worker.

This endpoint accepts personal user API keys as well as team service account keys. A service account key needs the `agent` scope; one without it gets `401`.

The call answers in full or fails; it never returns part of the answer. A `503` means the lookup is temporarily unavailable. Try again later, and don't treat the requested workers as gone.

##### Query parameters

`workerIds` string (required) — Comma-separated worker IDs. A repeated workerIds key adds more IDs. Send 1 to 100 IDs, each at most 64 characters. Duplicates are collapsed, and a blank entry returns 400.

`workerIds` can't be combined with `status`, `scope`, `limit`, or `pageToken`. That returns `400`.

##### Response fields

`workers` array — Workers found, in request order. Each entry has the same fields as List Workers.

`notFoundWorkerIds` string\[] — Requested IDs with no matching worker, in request order. A worker that isn't connected and a worker your key can't see both appear here.

`observedAtMs` integer — Server time, in Unix milliseconds, taken before worker state was read.

Every distinct requested ID appears exactly once, in either `workers` or `notFoundWorkerIds`.

##### Rate limits

Each call counts once, whatever the number of IDs, against its own limit of **120 requests per minute** and **7,200 requests per hour**. Over the limit, it returns `429` with a `Retry-After` header.

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers?workerIds=pw_123,pw_456" \
  -u "$CURSOR_API_KEY:"
```

**Response:**

```json
{
  "workers": [
    {
      "workerId": "pw_123",
      "repoOwner": "acme",
      "repoName": "payments-service",
      "repoUrl": "https://github.com/acme/payments-service",
      "workspaceRootPath": "/home/agent/payments-service",
      "connectedAtMs": 1737306880000,
      "userId": 0,
      "teamId": 456,
      "serviceAccountId": "sa_abc123",
      "isInUse": true,
      "activeBcId": "bc-00000000-0000-0000-0000-000000000002",
      "name": "gpu-worker-1"
    }
  ],
  "notFoundWorkerIds": ["pw_456"],
  "observedAtMs": 1737306895000
}
```

#### List pools

**GET /v0/private-workers/pools**

List durable pools for the authenticated service account's team. Pools remain registered after the last worker disconnects, so you can monitor scale-to-zero fleets and decide when to provision capacity.

A [restricted pool](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#pool-access) appears only for callers on its list, team admins, and service account API keys with the `agent` scope.

##### Query parameters

`scope` string (optional) — Filter by pool list scope. One of all, team\_pool, or personal.

`include_stale` boolean (optional, default: false) — When true, include pools marked stale after long inactivity.

`pool` string (optional, repeatable) — Return only the pools with this name. Repeat the parameter to name up to 100 pools. Names are exact and case-sensitive. A name that doesn't exist, or that belongs to a pool the caller can't see, is left out, so the answer can be 200 with an empty pools array. More than 100 names returns 400 with \{ "error": "One list names at most 100 pools" }. An empty name returns 400 with \{ "error": "pool must be a pool name" }.

##### Response fields

`pools` array — Registered pools. Each entry includes:

- `scope` *string*: Pool ownership scope (`user` or `team`).
- `ownerId` *integer*: Owning user or team id for the scope.
- `poolName` *string*: Pool name (for example, `default` or `gpu`).
- `connectedWorkerCount` *integer*: Workers currently connected to this pool.
- `inUseWorkerCount` *integer*: Connected workers that currently have an assigned agent. Idle capacity is `connectedWorkerCount - inUseWorkerCount`.
- `firstSeenAtMs`, `lastSeenAtMs` *integer*—First and last observation times in Unix milliseconds.
- `isStale` *boolean*: Whether the pool is marked stale after long inactivity.
- `repoOwner`, `repoName`, `repoUrl` *string (optional)*—Repository metadata when the pool is tied to a repo. Omitted for [any-repo pools](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#any-repo-pools).
- `workerReadyTimeoutSeconds` *integer*: Seconds a claimed request waits for this pool's offline worker to reconnect before the claim expires. `0` means follow-ups for an offline worker reacquire from the pool immediately.

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers/pools?scope=team_pool&include_stale=false" \
  -u "$CURSOR_API_KEY:"
```

**Response:**

```json
{
  "pools": [
    {
      "scope": "team",
      "ownerId": 456,
      "poolName": "gpu",
      "repoOwner": "acme",
      "repoName": "payments-service",
      "repoUrl": "https://github.com/acme/payments-service",
      "connectedWorkerCount": 2,
      "inUseWorkerCount": 1,
      "firstSeenAtMs": 1737000000000,
      "lastSeenAtMs": 1737306880000,
      "isStale": false,
      "workerReadyTimeoutSeconds": 900
    },
    {
      "scope": "team",
      "ownerId": 456,
      "poolName": "sandbox",
      "connectedWorkerCount": 0,
      "inUseWorkerCount": 0,
      "firstSeenAtMs": 1737100000000,
      "lastSeenAtMs": 1737200000000,
      "isStale": false,
      "workerReadyTimeoutSeconds": 0
    }
  ]
}
```

The `sandbox` entry is any-repo: repo fields are omitted, and the pool stays selectable with zero connected workers.

To list pools by name, repeat `pool`:

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers/pools?scope=team_pool&pool=gpu&pool=sandbox" \
  -u "$CURSOR_API_KEY:"
```

#### Register a pool

**POST /v0/private-workers/pools**

Register a durable pool without starting a worker. Use this to make a pool selectable before any worker connects, for example when a controller provisions capacity on demand. Starting a worker with `--pool` registers the pool implicitly; this endpoint is only needed to create the pool up front.

A team pool takes a service account API key with **Run Cloud Agents**, or a team admin's user API key. A service account key without **Run Cloud Agents** returns `403`, and one limited to specific repositories can register only pools for those repositories. The body takes no access fields: `mode` and `entries` are ignored. A new team pool follows the team's default [access setting](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#pool-access). To choose who can use it before its workers start, see [Create a pool and set who can use it](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#create-a-pool-and-set-who-can-use-it).

##### Request body

`scope` string (required) — Pool ownership scope. One of user or team.

`poolName` string (required) — Pool name to register (for example, gpu).

`repoOwner`, `repoName` string (optional)

Repository metadata when the pool is tied to a repo. Provide both together, or omit both for an any-repo pool.

`repoUrl` string (optional) — Repository URL for display. Requires repoOwner and repoName.

`workerReadyTimeoutSeconds` integer (optional, default: 0) — Seconds a claimed request waits for an offline worker from this pool to reconnect before the claim expires and the request returns to the queue. Set this when machines hibernate between turns and can be revived. With 0, follow-ups for an offline worker reacquire from the pool immediately. Must be a non-negative integer.

##### Response fields

`registered` boolean — Whether the pool was registered.

```bash
curl --request POST \
  --url "https://api.cursor.com/v0/private-workers/pools" \
  -u "$CURSOR_API_KEY:" \
  --header 'Content-Type: application/json' \
  --data '{
    "scope": "team",
    "poolName": "payments-pool",
    "repoOwner": "acme",
    "repoName": "payments-service",
    "repoUrl": "https://github.com/acme/payments-service"
  }'
```

**Response:**

```json
{
  "registered": true
}
```

#### Deregister a pool

**DELETE /v0/private-workers/pools**

Deregister (soft-delete) a durable pool so it no longer appears in pool pickers or [List pools](#list-pools). Each call deletes the pool's entry for one repository, or its any-repo entry when you omit the repository. Workers currently connected to the pool stay connected, and a worker that connects under the name later registers the pool again.

A team pool takes a service account API key with **Run Cloud Agents**, or a team admin's user API key. A service account key without **Run Cloud Agents** returns `403`, and one limited to specific repositories can deregister only the pools registered for those repositories. A user pool takes its owner's key.

Deleting a team pool keeps its access setting and its [access list](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#pool-access). A pool registered again under the same name has both back, so close the pool before you delete it. See [Retire a pool](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#retire-a-pool).

##### Query parameters

`scope` string (required) — Pool ownership scope. One of user or team.

`pool_name` string (required) — Pool name to deregister.

`repo_owner` string (optional) — Repository owner when deregistering a repo-scoped pool record.

`repo_name` string (optional) — Repository name when deregistering a repo-scoped pool record. Provide repo\_owner and repo\_name together, or omit both for an any-repo pool.

##### Response fields

`deregistered` boolean — Whether a pool was deregistered. false when no registered pool matches the name and repository.

```bash
curl --request DELETE \
  --url "https://api.cursor.com/v0/private-workers/pools?scope=team&pool_name=sandbox" \
  -u "$CURSOR_API_KEY:"
```

**Response:**

```json
{
  "deregistered": true
}
```

#### List pending pool requests

**GET /v0/private-workers/pending-requests**

List pool requests that have not been assigned to a worker yet. Use this endpoint to scale capacity when users are waiting for an available pool worker, or pair it with [Claim A Pending Request](#claim-a-pending-request) before starting an ephemeral worker.

For pools configured with `workerReadyTimeoutSeconds`, the listing also surfaces claimed-but-offline entries: requests whose claimed worker is offline while a reconnect window is open. These entries carry `claimedWorkerId` and `wakeTimeoutMs` so a controller can [revive the machine](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#hibernation).

This endpoint requires a service account API key. It returns requests for the key's team and excludes My Machines requests. If the key is scoped to specific repositories, pass `repository`; the repository must be in the key's allowed scope.

The response includes a `streamCursor`. Pass it to [Watch Pending Pool Requests](#watch-pending-pool-requests) to follow queue changes in real time after this snapshot.

##### Query parameters

`limit` number (optional) — Number of pending requests to return. Default: 50, Max: 100.

`pageToken` string (optional) — Pagination cursor from the previous response. Page tokens are bound to the repository and pool filters that issued them.

`repository` string (optional) — Filter by repository URL. Required for repo-scoped service account API keys. Omit for any-repo pending requests.

`pool` string (optional) — Filter by pool name. Exact, case-sensitive match against the request's pool label. Omit to list requests for every pool on the team.

##### Response fields

`requests` array — Pending requests. Each entry includes:

- `id` *string*: Pending request / agent id (pass to [Claim](#claim-a-pending-request) or [Release A Claim](#release-a-claim) as `id`).
- `userId` *integer*: Grok Build user id that created the request.
- `userEmail` *string (optional)*: Email of the requesting user, when available. Use it to select user-affine capacity without another lookup.
- `serviceAccountId` *string (optional)*: Service account associated with the request, when present.
- `repoOwner`, `repoName`, `repoUrl` *string (optional)*—Repository metadata when the request targets a repo. Omitted for any-repo pool requests.
- `labels` *array*: Request labels as `{ key, value }` pairs (includes `repo=` and `pool=` when set).
- `createdAtMs` *integer*: Request creation time in Unix milliseconds.
- `claimedWorkerId` *string (optional)*: Present on claimed-but-offline entries: the request is claimed by this worker, which is currently offline. Start a worker with this id (`CURSOR_AGENT_WORKER_ID`) to resume the agent on its machine.
- `wakeTimeoutMs` *integer (optional)*—Milliseconds left in the reconnect window of a claimed-but-offline entry. When the window lapses, the claim expires and the request is re-advertised as an unclaimed entry.

`nextPageToken` string (optional) — Pagination cursor. Omitted when there are no more pages. To measure queue depth, paginate to completion and count the requests.

`streamCursor` string — Opaque resume position for Watch Pending Pool Requests. Every page of one logical listing repeats the same streamCursor; open the watch from it after you finish paginating. It expires five minutes after the list that issued it.

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers/pending-requests?limit=50&repository=https%3A%2F%2Fgithub.com%2Facme%2Fpayments-service" \
  -u "$CURSOR_API_KEY:"
```

**Response:**

```json
{
  "requests": [
    {
      "id": "bc-00000000-0000-0000-0000-000000000002",
      "userId": 321,
      "userEmail": "owner@acme.example",
      "serviceAccountId": "sa_abc123",
      "repoOwner": "acme",
      "repoName": "payments-service",
      "repoUrl": "https://github.com/acme/payments-service",
      "labels": [
        { "key": "repo", "value": "acme/payments-service" },
        { "key": "pool", "value": "gpu" },
        { "key": "env", "value": "production" }
      ],
      "createdAtMs": 1737306880000
    }
  ],
  "nextPageToken": "eyJjcmVhdGVkQXRNcyI6MTczNzMwNjg4MDAwMH0=",
  "streamCursor": "djQuZXhhbXBsZS1vcGFxdWUtY3Vyc29y"
}
```

`repoUrl` omits embedded credentials when the original repository URL includes userinfo.

#### Watch pending pool requests

**GET /v0/private-workers/pending-requests/stream**

Stream pending-request lifecycle events over Server-Sent Events (SSE) so controllers can react to queue changes without polling.

This endpoint requires a service account API key. Controllers list-then-watch: call [List Pending Pool Requests](#list-pending-pool-requests) to build your view of the queue, keep the response's `streamCursor`, then open the watch from that exact position. Use the same `repository` and `pool` filters for the list and the watch; cursors are bound to the filters that issued them.

##### Query parameters

`cursor` string (required) — The streamCursor from a list response, or the SSE id: of the last event you processed. On reconnect, a native EventSource resends that id as the Last-Event-ID header, which takes precedence over the query parameter.

`repository` string (optional) — Same semantics as List Pending Pool Requests. Required for repo-scoped service account API keys. Pagination parameters are not accepted on the stream.

`pool` string (optional) — Watch only events for this pool. Exact, case-sensitive match against the request's pool label. Must match the filter used by the list that issued the cursor. Omit to watch every pool on the team.

##### Events

The watch replays the retained transitions after the cursor, then follows live. Every event's SSE `id:` is the cursor to resume from if the connection drops.

- `created` *event*: A request entered the queue, including a claimed-but-offline request whose reconnect window lapsed and whose claim expired. Payload: the same request object as [List Pending Pool Requests](#list-pending-pool-requests).
- `claimed` *event*: A worker claimed the request, or an offline worker reconnected and resumed its claimed request. Payload: `{ id }`.
- `claimed_offline` *event*: A follow-up arrived for a request whose claimed worker is offline. Payload: the same request object as [List Pending Pool Requests](#list-pending-pool-requests), including `claimedWorkerId` and `wakeTimeoutMs`. [Revive the machine](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#hibernation) before the window lapses, or the claim expires and the request is re-advertised with a fresh `created` event.
- `expired` *event*: The request left the queue without being claimed. Payload: `{ id }`.
- `heartbeat` *event*: Grok Build checkpoint with no state change, sent about every 20 seconds on a quiet stream. Payload: `{}`. Heartbeats advance an idle watch's resume position but do not extend the cursor's lifetime.

##### Grok Build lifetime

Every cursor in a watch chain expires **five minutes after the list that issued it**. Heartbeats and reconnects do not extend it. When the cursor expires, or the retained event window no longer covers it, the endpoint returns HTTP `410 Gone` with `{"code": "cursor_expired"}`: re-list and watch from the fresh `streamCursor`. This is routine, not an error path. Re-list proactively on a five-minute timer with jitter instead of riding the `410`, so a fleet of controllers does not synchronize its list calls.

##### Delivery guarantees

Delivery is best-effort, and the list is the source of truth. Events are published after each transition commits, with retries, but a rare failure can drop one, and a dropped event is never redelivered. Between re-lists, treat events as low-latency hints: apply them idempotently (upsert `created` and `claimed_offline` requests, remove `claimed` and `expired` requests by `id`) and let the next list correct any drift. A `claimed` event for a request you never saw is a no-op. Claims stay atomic server-side regardless of your local view.

Do not persist cursors. A service account can hold at most four concurrent streams; use one stream per controller and fan out locally.

```bash
curl --request GET --no-buffer \
  --url "https://api.cursor.com/v0/private-workers/pending-requests/stream?cursor=$STREAM_CURSOR" \
  --header 'Accept: text/event-stream' \
  -u "$CURSOR_API_KEY:"
```

**Example stream:**

```text
: connected

event: heartbeat
id: djQuY3Vyc29yLWNoZWNrcG9pbnQ
data: {}

event: created
id: djQuY3Vyc29yLWFmdGVyLWNyZWF0ZWQ
data: {"id":"bc-00000000-0000-0000-0000-000000000002","userId":321,"userEmail":"owner@acme.example","repoOwner":"acme","repoName":"payments-service","repoUrl":"https://github.com/acme/payments-service","labels":[{"key":"pool","value":"gpu"}],"createdAtMs":1737306880000}

event: claimed
id: djQuY3Vyc29yLWFmdGVyLWNsYWltZWQ
data: {"id":"bc-00000000-0000-0000-0000-000000000002"}
```

**The controller loop:**

1. [List pending requests](#list-pending-pool-requests) to completion and replace your local view with the result. Keep the response's `streamCursor`.
2. Open the watch with `?cursor=<streamCursor>` and apply events to your local view. Track the latest event `id:` you processed.
3. On disconnect, reconnect with the latest event id as `?cursor=`, or rely on a native `EventSource`, which resends it as `Last-Event-ID` automatically.
4. On HTTP `410 Gone`, go back to step 1 and re-list.

#### Claim a pending request

**POST /v0/private-workers/claim**

Reserve a pending pool request for a specific worker before that worker starts. Controllers use this to atomically assign work across replicas: read [pending requests](#list-pending-pool-requests), claim one, then start a worker with a stable worker id that matches the claim.

A second claim while a live claim exists is rejected. [Release A Claim](#release-a-claim) first, then claim a new `workerId`.

This endpoint requires a service account API key.

##### Request body

`id` string (required) — Pending request id. Same value as id from List Pending Pool Requests.

`workerId` string (required) — Worker id to reserve for the request. Start the worker with the same id via CURSOR\_AGENT\_WORKER\_ID (or the hidden --worker-id flag) so the bridge registers the claimed identity.

`sessionToken` boolean (optional, default: \`false\`) — Also mint a session token for this claim, so the worker can start without the service account key. If the token can't be minted, the claim fails and the request stays unclaimed.

`identityToken` object (optional) — Also return a claim token: a signed OIDC JWT that names the claimed agent, its owner, and workerId. If the token can't be issued, the claim fails and the request stays unclaimed.

`identityToken.audience` string (required if \`identityToken\` provided) — Audience your verifier checks, set as the JWT aud claim. Printable ASCII, up to 512 characters. Grok Build doesn't allowlist audiences.

`identityToken.nonce` string (optional) — Value echoed into the JWT nonce claim. Printable ASCII, up to 512 characters. Send a fresh value with each claim.

##### Response fields

`id`, `workerId` string

The claimed request and worker id.

`token` string (optional) — Session token that serves only this claim. Present when the request sent sessionToken: true. It stops working when the claim is released, or when the API key that minted it is deleted or expires.

`expiresAt` string (optional) — ISO 8601 timestamp, 7 days after minting. Present with token.

`identityToken.token` string (optional) — Signed claim token. Present when the request sent identityToken. Verify it before you act on it.

`identityToken.expiresAt` string (optional) — ISO 8601 timestamp, 5 minutes after minting. Matches the JWT exp claim.

```bash
curl --request POST \
  --url "https://api.cursor.com/v0/private-workers/claim" \
  -u "$CURSOR_API_KEY:" \
  --header 'Content-Type: application/json' \
  --data '{
    "id": "bc-00000000-0000-0000-0000-000000000002",
    "workerId": "pw_123"
  }'
```

**Response:**

```json
{
  "id": "bc-00000000-0000-0000-0000-000000000002",
  "workerId": "pw_123"
}
```

After a successful claim, start the worker with the reserved id:

```bash
export CURSOR_API_KEY="your-service-account-api-key"
export CURSOR_AGENT_WORKER_ID="pw_123"
cursor-agent worker --pool gpu --worker-dir /workspace start
```

If the worker can't start, [Fail A Claim](#fail-a-claim) so the agent's turn ends with your reason instead of waiting.

With a session token:

```bash
curl --request POST \
  --url "https://api.cursor.com/v0/private-workers/claim" \
  -u "$CURSOR_API_KEY:" \
  --header 'Content-Type: application/json' \
  --data '{
    "id": "bc-00000000-0000-0000-0000-000000000002",
    "workerId": "pw_123",
    "sessionToken": true
  }'
```

**Response:**

```json
{
  "id": "bc-00000000-0000-0000-0000-000000000002",
  "workerId": "pw_123",
  "token": "eyJ...",
  "expiresAt": "2026-10-02T21:00:00.000Z"
}
```

Start the worker with the token instead of the key:

```bash
printf '%s' "$TOKEN" > /run/cursor/token
export CURSOR_AGENT_WORKER_ID="pw_123"
cursor-agent worker --pool gpu --worker-dir /workspace --auth-token-file /run/cursor/token start
```

With a claim token:

```bash
curl --request POST \
  --url "https://api.cursor.com/v0/private-workers/claim" \
  -u "$CURSOR_API_KEY:" \
  --header 'Content-Type: application/json' \
  --data '{
    "id": "bc-00000000-0000-0000-0000-000000000002",
    "workerId": "pw_123",
    "identityToken": {
      "audience": "https://provisioner.example.com",
      "nonce": "3f9c1e7a-claim-pw_123"
    }
  }'
```

**Response:**

```json
{
  "id": "bc-00000000-0000-0000-0000-000000000002",
  "workerId": "pw_123",
  "identityToken": {
    "token": "eyJ...",
    "expiresAt": "2026-10-02T21:05:00.000Z"
  }
}
```

When the request sends `identityToken` and Grok Build can't issue the token, nothing is claimed. HTTP `403` means this agent isn't allowed to mint tokens; don't retry. HTTP `429` means the agent is over its budget of 30 claim tokens per minute; retry after the `Retry-After` header. HTTP `503` means token signing is unavailable; retry with backoff.

HTTP `409` returns no token, and nothing is signed. Grok Build returns it when another agent holds `workerId`, or when an earlier try of this claim committed but its response never arrived. After a lost response, [release the claim](#release-a-claim), then claim again.

#### Create a session token

**POST /v0/private-workers/tokens**

Mint a [session token](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#session-tokens) for a claim your team already holds. Use it when a worker reconnects to an existing claim, such as a revived hibernated machine, or when a run outlasts its token. `cursor-agent worker controller --session-token` calls this for you when it wakes a hibernated machine.

The token serves only this claim. It stops working when the claim is released, or when the API key that minted it is deleted or expires.

This endpoint requires an agent-scoped service account API key from the team that holds the claim. A repository-scoped key can mint tokens only for agents on repositories in its scope.

##### Request body

`id` string (required) — Agent id the claim is for. Same value as id on Claim A Pending Request.

`workerId` string (required) — Worker id the claim binds to the agent.

```bash
curl --request POST \
  --url "https://api.cursor.com/v0/private-workers/tokens" \
  -u "$CURSOR_API_KEY:" \
  --header 'Content-Type: application/json' \
  --data '{
    "id": "bc-00000000-0000-0000-0000-000000000002",
    "workerId": "pw_123"
  }'
```

**Response:**

```json
{
  "id": "bc-00000000-0000-0000-0000-000000000002",
  "workerId": "pw_123",
  "token": "eyJ...",
  "expiresAt": "2026-10-02T21:00:00.000Z"
}
```

HTTP `404` means your team holds no claim binding that worker to that agent.

#### Release a claim

Release the claim that binds an agent to its self-hosted worker so the worker can serve another agent.

When no turn is using the worker, release frees it immediately. Grok Build clears the claim and the agent's worker assignment together, returns a waiting follow-up to the pool queue as an unclaimed request, and tells the worker CLI to exit. The agent's next turn runs on another worker. A replacement worker can claim the agent as soon as release returns.

While a turn is using the worker, release returns HTTP `400` and changes nothing. A turn is using the worker when the agent's [status](./api-endpoints-agents-runs.md#get-an-agent) is `ACTIVE`, the worker is connected, and the claim isn't waiting for a [hibernated](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#hibernation) machine to wake. If Grok Build can't read the worker's connection state, it counts the worker as connected. Retry after the turn ends, or [cancel the active run](./api-endpoints-agents-runs.md#cancel-a-run) and release again.

A second [Claim A Pending Request](#claim-a-pending-request) while a live claim exists is rejected. Release first, then claim a new `workerId`.

`--idle-release-timeout` (env var `CURSOR_WORKER_IDLE_RELEASE_TIMEOUT`) makes the worker CLI exit on its own after idle.

This endpoint requires a service account API key.

##### Path parameters

`id` string — Pending request / agent id. Same value as id on Claim A Pending Request. No request body.

```bash
curl --request POST \
  --url "https://api.cursor.com/v0/private-workers/claims/bc-00000000-0000-0000-0000-000000000002/release" \
  -u "$CURSOR_API_KEY:"
```

**Response:**

```json
{
  "id": "bc-00000000-0000-0000-0000-000000000002",
  "workerId": "pw_123"
}
```

HTTP `400` means a turn is using the worker. Nothing changed. Retry after the turn ends:

```json
{
  "error": "Worker in use: The agent is mid-turn on this worker; retry after the turn ends, or stop the agent to free the worker now"
}
```

HTTP `404` means there is no live claim: already released, expired, or adopted. Do not retry a 404.

#### Fail a claim

Report that you can't start the worker you claimed for an agent, for example because your infrastructure is out of quota or is missing a permission. Instead of waiting for a worker that won't connect, the agent's turn ends with your reason as its error the next time it checks for the worker.

The person who started the agent sees `Your team's self-hosted pool couldn't start a worker for this agent:` followed by your message. When the agent runs from Slack, Grok Build posts the same text in the thread with a **Try Again** button.

Once the turn has ended, Grok Build frees the claim. The agent's next turn, including a Try Again, returns to the pool queue as an unclaimed request that any worker can [claim](#claim-a-pending-request).

You can fail a claim only while a turn is waiting on it: the agent's [status](./api-endpoints-agents-runs.md#get-an-agent) is `ACTIVE` and the claimed worker isn't connected. Otherwise the endpoint returns HTTP `400` and changes nothing. If Grok Build can't read the worker's connection state, it counts the worker as connected. To free a claim when no turn is waiting, use [Release A Claim](#release-a-claim).

If the claimed worker connects, or the claim ends, before the turn picks up your report, Grok Build discards the report.

This endpoint requires an agent-scoped service account API key from the team that holds the claim. A repository-scoped key can fail claims only for agents on repositories in its scope.

##### Path parameters

`id` string — Agent id the claim is for. Same value as id on Claim A Pending Request.

##### Request body

`message` string (required) — Plain-text reason shown to the agent's user. Grok Build removes control characters other than newlines and tabs and trims surrounding whitespace. The result must be 1 to 500 characters. Other body fields are rejected.

##### Response fields

`id`, `workerId` string

The agent and the worker the failed claim was bound to.

```bash
curl --request POST \
  --url "https://api.cursor.com/v0/private-workers/claims/bc-00000000-0000-0000-0000-000000000002/fail" \
  -u "$CURSOR_API_KEY:" \
  --header 'Content-Type: application/json' \
  --data '{
    "message": "The gpu pool has reached its limit of 20 machines. Try again in a few minutes."
  }'
```

**Response:**

```json
{
  "id": "bc-00000000-0000-0000-0000-000000000002",
  "workerId": "pw_123"
}
```

HTTP `400` with `No turn waiting` means the agent isn't `ACTIVE`. Nothing changed. Release the claim instead:

```json
{
  "error": "No turn waiting: The agent is not running, so no turn is waiting on this claim; release the claim instead"
}
```

HTTP `400` with `Worker connected` means the claimed worker is connected and serving the turn. Nothing changed:

```json
{
  "error": "Worker connected: The claimed worker is connected and serving the agent; stop the agent or release the claim after the turn ends"
}
```

HTTP `400` with neither title means the body is invalid: `message` is missing, not a string, empty, or longer than 500 characters, or the body has other fields.

HTTP `404` means the agent isn't a self-hosted agent on your team, or it holds no claim. Do not retry a 400 or 404. Retry a 5xx; reporting the same claim again is safe.

## Notes

- Adapted from the official docs: the source writes the session token with `printf '%s' "$TOKEN" > /run/cursor/token`, which creates the file with the default umask (often `0644`, readable by other local users) or keeps the mode of an existing file; the example sets `umask 077` and creates the file with `install -m 600 /dev/null` first. It also creates `/run/cursor` with `install -d -m 700`, since the source does not create the directory and `/run` is cleared at boot.
- These are Grok Build Self-Hosted Machines endpoints; they don't configure Claude Code or Codex runners (skills `anthropic-claude-code-deploy`, `openai-codex`). Source URLs keep the `api.cursor.com` host verbatim.
- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-23)

## Related

- [self-hosted-pool.md](./self-hosted-pool.md)
- [self-hosted-worker-controller.md](./self-hosted-worker-controller.md)
- [self-hosted-integrations.md](./self-hosted-integrations.md)
- [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md)
