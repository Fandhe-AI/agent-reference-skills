---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API: workers, pools, and claims

Endpoints to monitor Self-Hosted Machines workers, register durable pools, and run a pool controller: list pending requests, watch the queue over SSE, claim, mint session tokens, release, and fail claims. Paths keep the older `private-workers` name.

## Signature / Usage

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers?status=idle&scope=team_pool&limit=50" \
  -u "$CURSOR_API_KEY:"
```

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers/summary" \
  -u "$CURSOR_API_KEY:"
```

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

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers/pw_123" \
  -u "$CURSOR_API_KEY:"
```

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers?workerIds=pw_123,pw_456" \
  -u "$CURSOR_API_KEY:"
```

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers/pools?scope=team_pool&includeStale=false" \
  -u "$CURSOR_API_KEY:"
```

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

```bash
curl --request DELETE \
  --url "https://api.cursor.com/v0/private-workers/pools?scope=team&pool_name=sandbox" \
  -u "$CURSOR_API_KEY:"
```

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers/pending-requests?limit=50&repository=https%3A%2F%2Fgithub.com%2Facme%2Fpayments-service" \
  -u "$CURSOR_API_KEY:"
```

```bash
curl --request GET --no-buffer \
  --url "https://api.cursor.com/v0/private-workers/pending-requests/stream?cursor=$STREAM_CURSOR" \
  --header 'Accept: text/event-stream' \
  -u "$CURSOR_API_KEY:"
```

Example stream:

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

Claim, then start the worker with the reserved id:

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

```bash
export CURSOR_API_KEY="your-service-account-api-key"
export CURSOR_AGENT_WORKER_ID="pw_123"
cursor-agent worker --pool gpu --worker-dir /workspace start
```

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

Adapted (not in the official docs): `install -d -m 700 /run/cursor` creates the token directory if it is missing, and `umask 077` and `install -m 600 /dev/null` make the token file readable only by its owner (also when the file already exists) before the token is written.

```bash
umask 077
install -d -m 700 /run/cursor
install -m 600 /dev/null /run/cursor/token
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

```bash
curl --request POST \
  --url "https://api.cursor.com/v0/private-workers/claims/bc-00000000-0000-0000-0000-000000000002/release" \
  -u "$CURSOR_API_KEY:"
```

```bash
curl --request POST \
  --url "https://api.cursor.com/v0/private-workers/claims/bc-00000000-0000-0000-0000-000000000002/fail" \
  -u "$CURSOR_API_KEY:" \
  --header 'Content-Type: application/json' \
  --data '{
    "message": "The gpu pool has reached its limit of 20 machines. Try again in a few minutes."
  }'
```

## Options / Props

| Method and path | Purpose |
| :-- | :-- |
| `GET /v0/private-workers` | List workers (`status` `all`/`in_use`/`idle`, `scope` `all`/`team_pool`/`personal`, `limit` default 50 range 1 to 100, `pageToken`) |
| `GET /v0/private-workers/summary` | Connected and in-use counts for the user and team |
| `GET /v0/private-workers/{id}` | Get a worker |
| `GET /v0/private-workers?workerIds=` | Read up to 100 workers by ID; not combinable with `status`, `scope`, `limit`, `pageToken` |
| `GET /v0/private-workers/pools` | List durable pools (`scope`, `includeStale` default false) |
| `POST /v0/private-workers/pools` | Register a pool |
| `DELETE /v0/private-workers/pools` | Deregister (soft-delete) a pool |
| `GET /v0/private-workers/pending-requests` | List unassigned pool requests (`limit` default 50 max 100, `pageToken`, `repository`, `pool`) |
| `GET /v0/private-workers/pending-requests/stream` | Watch queue events (SSE; `cursor` required, `repository`, `pool`) |
| `POST /v0/private-workers/claim` | Claim a pending request for a worker id |
| `POST /v0/private-workers/tokens` | Mint a session token for an existing claim |
| `POST /v0/private-workers/claims/{id}/release` | Release a claim |
| `POST /v0/private-workers/claims/{id}/fail` | Fail a claim with a message |

Worker fields: `workerId`, `isInUse`, `repoOwner`, `repoName`, `repoUrl` (omitted for any-repo workers), `workspaceRootPath`, `connectedAtMs`, `userId` (`0` for service account workers), `teamId`, `serviceAccountId`, `activeBcId`, `name`. List response adds `totalCount` and `nextPageToken`. By-ID response: `workers`, `notFoundWorkerIds`, `observedAtMs`.

Pool fields: `scope` (`user` or `team`), `ownerId`, `poolName`, `connectedWorkerCount`, `inUseWorkerCount`, `firstSeenAtMs`, `lastSeenAtMs`, `isStale`, optional `repoOwner` / `repoName` / `repoUrl`, `workerReadyTimeoutSeconds`.

Register-pool body: `scope` (required), `poolName` (required), `repoOwner` + `repoName` (both or neither), `repoUrl`, `workerReadyTimeoutSeconds` (default 0, non-negative integer). Deregister query: `scope`, `pool_name`, `repo_owner` + `repo_name` (both or neither).

Pending request fields: `id`, `userId`, `userEmail`, `serviceAccountId`, `repoOwner` / `repoName` / `repoUrl`, `labels` (`{ key, value }` pairs including `repo=` and `pool=`), `createdAtMs`, `claimedWorkerId`, `wakeTimeoutMs`; response also `nextPageToken` and `streamCursor`.

Stream events: `created`, `claimed` (`{ id }`), `claimed_offline`, `expired` (`{ id }`), `heartbeat` (`{}`, about every 20 seconds).

Claim body: `id` (required), `workerId` (required), `sessionToken` (boolean, default false), `identityToken` (`audience` required, printable ASCII up to 512 chars; optional `nonce`). Response: `id`, `workerId`, optional `token` + `expiresAt` (7 days), optional `identityToken.token` + `identityToken.expiresAt` (5 minutes). Fail body: `message` (1 to 500 characters after trimming; other fields rejected).

## Notes

- Adapted from the official docs: the source writes the session token with `printf '%s' "$TOKEN" > /run/cursor/token`, which creates the file with the default umask (often `0644`, readable by other local users) or keeps the mode of an existing file; the example sets `umask 077` and creates the file with `install -m 600 /dev/null` first. It also creates `/run/cursor` with `install -d -m 700`, since the source does not create the directory and `/run` is cleared at boot.
- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-07)
- These are Grok Build Self-Hosted Machines endpoints; they don't configure Claude Code or Codex runners (skills `anthropic-claude-code-deploy`, `openai-codex`). Source URLs keep the `api.cursor.com` host verbatim.
- Authenticate with an API key via Basic auth or Bearer token. Pool controller endpoints (pending requests, claims, session tokens) require a team service account API key with the `agent` scope; the other endpoints also accept a user API key. List workers by ID accepts personal user keys; a service account key without the `agent` scope gets `401`. The by-ID call answers in full or fails; `503` means temporarily unavailable, so don't treat the workers as gone. Rate limit: 120 requests per minute and 7,200 per hour per call, over which it returns `429` with `Retry-After`.
- Durable pools stay registered after the last worker disconnects, so you can scale to zero. Starting a worker with `--pool` registers the pool implicitly; the register endpoint is only for creating a pool up front. Team pools require a team admin to deregister; user pools require their owner; connected workers aren't affected. `workerReadyTimeoutSeconds` `0` means follow-ups for an offline worker reacquire from the pool immediately.
- Pending requests: requires a service account key; returns the key's team requests and excludes My Machines requests. For repository-scoped keys pass `repository` (must be in scope). Page tokens are bound to the repository and pool filters. Paginate to completion to measure queue depth. `streamCursor` is the same on every page of a listing and expires five minutes after the list that issued it. `repoUrl` omits embedded credentials.
- Watch: cursors expire five minutes after the list that issued them; on `410 Gone` with `{"code": "cursor_expired"}` re-list (re-list proactively every five minutes with jitter). Delivery is best-effort and the list is the source of truth; apply events idempotently. Don't persist cursors. A service account can hold at most four concurrent streams.
- Controller loop: (1) list pending requests to completion and keep `streamCursor`; (2) open the watch with `?cursor=<streamCursor>` and track the latest event `id`; (3) on disconnect reconnect with that id (a native `EventSource` resends it as `Last-Event-ID`); (4) on `410 Gone` return to step 1.
- Claim: a second claim while a live claim exists is rejected; release first. If the token can't be minted or issued, nothing is claimed. For `identityToken`: `403` means the agent isn't allowed to mint tokens (don't retry); `429` means over 30 claim tokens per minute (retry after `Retry-After`); `503` means signing unavailable (retry with backoff); `409` returns no token when another agent holds `workerId` or when an earlier try committed but its response never arrived (release, then claim again). If the worker can't start, Fail A Claim.
- Session tokens (`/tokens`): requires an agent-scoped service account key from the team holding the claim (repository-scoped keys only for agents on repositories in scope); `404` means no claim binds that worker to that agent.
- Release: frees the worker immediately when no turn is using it and returns a waiting follow-up to the pool queue; returns HTTP `400` with `Worker in use` while a turn is using the worker (agent `ACTIVE`, worker connected, claim not waiting for a hibernated machine); `404` means no live claim, don't retry.
- Fail: only while a turn is waiting (agent `ACTIVE` and claimed worker not connected); otherwise HTTP `400` with `No turn waiting` or `Worker connected`. The user sees "Your team's self-hosted pool couldn't start a worker for this agent:" followed by your message; Slack threads get a **Try Again** button. Don't retry 400 or 404; retrying a 5xx is safe.

## Related

- [self-hosted-pool.md](./self-hosted-pool.md)
- [self-hosted-worker-controller.md](./self-hosted-worker-controller.md)
- [self-hosted-integrations.md](./self-hosted-integrations.md)
- [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md)
