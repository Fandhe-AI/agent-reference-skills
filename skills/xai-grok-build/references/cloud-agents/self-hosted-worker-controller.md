---
source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool
---

# Worker controller

`cursor-agent worker controller` starts workers from a `--spawn` hook. The hook can fork a process, start a container, or create a Kubernetes Pod. `--warm-idle` is the warm-capacity path. Also covers session tokens, identity tokens, and building your own controller on the Cloud Agents API.

## Signature / Usage

Spawn hook that starts a worker with the same worker id:

Adapted (not in the official docs): the worker is started in the background with `nohup ... &`, so the hook exits right away (the controller requires the spawn hook to exit 0 within 60 seconds, and `worker start` keeps running), and each worker gets its own `--data-dir` named after its worker id, since workers on one OS user otherwise share the default data directory and a second worker cannot start.

```bash
#!/usr/bin/env bash
set -euo pipefail
data_dir="/var/lib/cursor-workers/$CURSOR_AGENT_WORKER_ID"
mkdir -p "$data_dir"
nohup cursor-agent worker --pool "$CURSOR_POOL" --worker-id "$CURSOR_AGENT_WORKER_ID" --data-dir "$data_dir" start >/dev/null 2>&1 &
```

Container variant:

```bash
#!/usr/bin/env bash
set -euo pipefail

docker run -d \
  -e CURSOR_API_KEY \
  -e CURSOR_AGENT_WORKER_ID \
  -e CURSOR_WORKER_POOL_NAME="$CURSOR_POOL" \
  your-worker-image \
  cursor-agent worker --pool start
```

Claim-then-spawn (default mode):

```bash
cursor-agent worker controller --spawn ./spawn.sh --api-key "$CURSOR_API_KEY" --pool my-pool --pool default
```

Warm pool:

```bash
cursor-agent worker controller --spawn ./spawn.sh --api-key "$CURSOR_API_KEY" --pool my-pool --warm-idle 5
```

Session tokens:

```bash
cursor-agent worker controller --spawn ./spawn.sh --api-key "$CURSOR_API_KEY" --pool my-pool --session-token
```

Adapted (not in the official docs): the worker is started in the background with `nohup ... &`, so the hook exits right away (the controller requires the spawn hook to exit 0 within 60 seconds, and `worker start` keeps running); `install -d -m 700 /run/cursor` creates the token directory (it may not exist on a fresh host or after a reboot); `umask 077` and `install -m 600` keep the token file readable only by its owner, even when the file already exists; and each claim gets its own token file and `--data-dir` named after its worker id, so a later claim does not overwrite the token an earlier worker re-reads on reconnect, and workers do not share one data directory.

```bash
#!/usr/bin/env bash
set -euo pipefail
umask 077
install -d -m 700 /run/cursor
token_file="/run/cursor/$CURSOR_AGENT_WORKER_ID.token"
data_dir="/var/lib/cursor-workers/$CURSOR_AGENT_WORKER_ID"
mkdir -p "$data_dir"
install -m 600 /dev/null "$token_file"
printf '%s' "$CURSOR_AUTH_TOKEN" > "$token_file"
nohup cursor-agent worker --pool "$CURSOR_POOL" --auth-token-file "$token_file" --data-dir "$data_dir" start >/dev/null 2>&1 &
```

Identity tokens:

```bash
cursor-agent worker controller --spawn ./spawn.sh --api-key "$CURSOR_API_KEY" --pool my-pool --identity-audience https://provisioner.example.com
```

Build your own controller: list pending requests and follow the stream.

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers/pending-requests?pool=my-pool&limit=50" \
  -u "$CURSOR_API_KEY:"
```

```bash
curl --request GET --no-buffer \
  --url "https://api.cursor.com/v0/private-workers/pending-requests/stream?pool=my-pool&cursor=$STREAM_CURSOR" \
  --header 'Accept: text/event-stream' \
  -u "$CURSOR_API_KEY:"
```

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers?status=idle&scope=team_pool&limit=50" \
  -u "$CURSOR_API_KEY:"
```

```bash
curl --request GET \
  --url "https://api.cursor.com/v0/private-workers/pools?scope=team_pool" \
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

Controller flags:

| Flag | Description |
|---|---|
| `--spawn <path>` | Script to run once after a successful claim, or once per missing warm worker. Required. |
| `--api-key <key>` | Service account API key. Also readable from `CURSOR_API_KEY`. Session login is not used. |
| `--pool <name>` | Pool to watch (repeatable). Mutually exclusive with `--all-pools`. Warm mode requires `--pool`. |
| `--all-pools` | Team-wide pending-requests list and stream. Does not register pools. Not allowed in warm mode. |
| `--warm-idle <count>` | Keep `count` idle workers per `--pool` and skip claiming. |
| `--session-token` | Claim mode only. Give the spawn hook a session token for its claim instead of the API key. Can't be combined with `--warm-idle`. |
| `--identity-audience <aud>` | Claim mode only. Request a signed identity token with this audience on every claim and give it to the spawn hook. Can't be combined with `--warm-idle`. |
| `--repository <url>` | Filter pending requests by repository. Required for repo-scoped keys. In warm mode, also pins the pool idle-count to that repo's row. |
| `--endpoint <url>` | Public API base (default `https://api.cursor.com`). Also readable from `CURSOR_API_ENDPOINT`. |

Spawn hook environment:

| Variable | Set in | Description |
|---|---|---|
| `CURSOR_REQUEST_ID` | Claim mode | Agent id of the claimed request. |
| `CURSOR_USER_ID` | Claim mode | Grok Build user id that created the request. |
| `CURSOR_REPO_URL`, `CURSOR_REPO_OWNER`, `CURSOR_REPO_NAME` | Claim mode | Repository metadata when the request targets a repo. Unset for any-repo requests. |
| `CURSOR_REPO_URLS` | Claim mode | JSON array of repository URLs for multi-repo requests. |
| `CURSOR_POOL` | Both | Pool the worker should join. |
| `CURSOR_AGENT_WORKER_ID` | Both | Worker id the machine must start with. The worker CLI reads this automatically. |
| `CURSOR_WORKER_NAME` | Both | Display name for the worker. |
| `CURSOR_API_KEY` | Both | The controller's API key, for the worker process. Unset with `--session-token`. |
| `CURSOR_AUTH_TOKEN`, `CURSOR_AUTH_TOKEN_EXPIRES_AT` | Claim mode with `--session-token` | Session token for this claim, and its expiry as an ISO 8601 timestamp. |
| `CURSOR_IDENTITY_TOKEN`, `CURSOR_IDENTITY_TOKEN_EXPIRES_AT` | Claim mode with `--identity-audience` | Identity token for this claim, and its expiry. |
| `CURSOR_IDENTITY_NONCE` | Claim mode with `--identity-audience` | Nonce the controller sent with this claim. Compare it with the token's `nonce`. |
| `CURSOR_API_URL`, `CURSOR_API_ENDPOINT` | Both | API base the controller is using. |

List workers query parameters:

| Parameter | Type | Default | Description |
|---|---|---|---|
| `status` | `all` \| `in_use` \| `idle` | `all` | Filter by worker status |
| `scope` | `all` \| `team_pool` \| `personal` | `all` | Filter by worker scope |
| `limit` | integer (1-100) | `50` | Results per page |
| `pageToken` | string | | Pagination cursor: the `nextPageToken` from the previous response |

## Notes

- Adapted from the official docs: the source spawn hooks run `cursor-agent worker ... start` in the foreground, but the controller option table says the hook "must exit 0 within 60 seconds, so start the worker in the background"; a foreground `worker start` keeps running, so the hook is killed and the claim goes back. The examples start the worker with `nohup ... &` (the session-token hook also sets `umask 077`, creates `/run/cursor` with `install -d -m 700` because `/run` is cleared at boot and the source does not create the directory, and creates the token file with `install -m 600 /dev/null`, which also resets the mode of an existing file, before writing the token). The source hooks also start every worker with the default data directory and write every session token to `/run/cursor/token`; the worker reference says `--wait` waits "for another worker using the same data directory to stop", and a session token serves one claim and is re-read from its file on reconnect, so with several claims or `--warm-idle` the examples give each worker its own `--data-dir` (`/var/lib/cursor-workers/<worker id>`) and token file (`/run/cursor/<worker id>.token`). Remove both when the worker exits. Run workers under a supervisor in production, since every release exits the worker.
- `--api-key` on the command line is visible to other local users in the process list (and in shell history); prefer the `CURSOR_API_KEY` environment variable, which the worker and controller read instead of `--api-key`.
- Source: https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool (retrieved 2026-12-24)
- This controller is the Grok Build worker controller, unrelated to Claude Code or Codex orchestration (skills `anthropic-claude-code-deploy`, `openai-codex`).
- `--spawn <path>` is required. The hook runs once after a successful claim, or once per missing warm worker. Hook environment includes `CURSOR_API_KEY` (`CURSOR_AUTH_TOKEN` with `--session-token`), `CURSOR_API_URL`, `CURSOR_API_ENDPOINT`, `CURSOR_AGENT_WORKER_ID`, and request fields. Authenticate with a service account key via `--api-key` or `CURSOR_API_KEY`; the key binds the team; session login is not used. It must exit 0 within 60 seconds (see [self-hosted-worker-reference.md](./self-hosted-worker-reference.md)). The k8s-workers template (https://github.com/anysphere/k8s-workers) uses this mechanism; the chart value `identity.audience` (chart 0.2.4 or later) gives the spawn hook an identity token (the chart then runs the controller with `--identity-audience`; it fails to render with `controller.warmIdle` above `0`, `hibernation.enabled`, or `controller.enabled=false`; its hook exits `3` on a wake and `1` on a claim without a token, unsets the three identity variables before it runs `kubectl`, and doesn't verify the token). Set the chart value instead of passing the flag in `controller.extraArgs`, which skips these checks.
- Each `--pool` opens one pending-requests stream, and a service account can hold at most four streams across all its controllers; for more than four pools, run one controller with `--all-pools`.
- **Warm pool**: `--warm-idle <count>` keeps `<count>` idle workers connected in each `--pool` by pre-spawning unclaimed workers; it never calls claim and Grok Build assigns queued agents to them. The controller reconciles against `GET /v0/private-workers/pools` every 60 seconds; the pending-requests SSE stream only accelerates backfill. Warm mode requires `--pool` and can't combine with `--all-pools`. Run one warm controller per pool (no server-side spawn lease, so concurrent controllers can transiently over-spawn).
- **Session tokens**: by default every machine the hook starts holds the service account API key; with `--session-token` the hook gets `CURSOR_AUTH_TOKEN` and `CURSOR_AUTH_TOKEN_EXPIRES_AT` instead. A session token serves one claim (can connect only the claimed worker id; refused on every endpoint a worker doesn't call), ends with its claim (or when the minting key is deleted or expires; the 7-day expiry is a backstop), and can be replaced via Create A Session Token (write it to the same file; the worker re-reads it on reconnect). Warm workers start before any claim, so `--warm-idle` controllers still hand the hook the API key.
- **Identity tokens**: with `--identity-audience` the controller sends that audience and a fresh random nonce with every claim; the hook gets a claim token naming the agent and its owner. Requires agent CLI `2026.10.14-941492e` or later. Verify per [identity-oidc.md](./identity-oidc.md): `nonce` equals `CURSOR_IDENTITY_NONCE`, `cloud_agent_id` equals `CURSOR_REQUEST_ID`, `worker_id` equals `CURSOR_AGENT_WORKER_ID`; keep the token out of argv and logs. If the hook exits non-zero the controller keeps holding the claim and the run fails when the wait for its worker times out (a hook with the API key can fail the claim first). A wake (`CURSOR_WAKE=1`) carries no token. If a claim succeeds without a token, the controller releases it and exits.
- **Build your own controller**: three jobs, watch the request queue, claim a request, and start a worker. Authenticate with the pool's service account API key (Basic auth or Bearer token); other key types can't manage pool worker capacity. List pending requests once (paginate, keep `streamCursor`), then open the SSE stream with the cursor: add requests from `created` and `claimed_offline` events and drop them on `claimed` or `expired`. Cursors expire five minutes after the list that issued them; on `410 Gone` list again (better, re-list every five minutes with jitter). Treat events as hints and the list as the source of truth.
- Workers include `name`, `isInUse`, connection metadata, and repo fields (`repoOwner` / `repoName` are empty strings for any-repo workers). List Pools returns `connectedWorkerCount`, `inUseWorkerCount`, `isStale`, and optional repo fields, in pages of up to 1,000 team pools (`nextPageToken` / `page_token`); repeat `pool` up to 100 times to look up specific pools. Check many workers by ID in batches of up to 100; each ID comes back once in `workers` or `notFoundWorkerIds`; each call counts once against 120 a minute; treat a `503` as unknown and back off.
- Claim: ephemeral controllers reserve a request before starting a worker, then start the worker with the same id (`CURSOR_AGENT_WORKER_ID=pw_123`). Add `"sessionToken": true` to keep the key off the worker (response carries `token` and `expiresAt`), or `"identityToken": { "audience": "<your audience>" }` for a 5-minute OIDC JWT in `identityToken.token`. A second claim while a live claim exists is rejected. Release returns HTTP `400` with `Worker in use` while a turn is using the worker. Fail a claim (message in plain text, 500 characters or fewer) works only while a turn is waiting on it; it returns HTTP `400` when the agent isn't `ACTIVE` or the claimed worker is connected and serving the turn. Slack threads get the message with a **Try Again** button.

## Related

- [self-hosted-pool.md](./self-hosted-pool.md)
- [self-hosted-integrations.md](./self-hosted-integrations.md)
- [identity-oidc.md](./identity-oidc.md)
- [self-hosted-worker-reference.md](./self-hosted-worker-reference.md)
