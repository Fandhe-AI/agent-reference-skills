---
source: https://docs.grok.com/build/agents-window/api/origin/migrations
---

# Origin Migration API

For operators migrating repositories between GitHub and Origin mirrors. Call these endpoints from a migration script you run as a Grok Build user, not from an Origin App.

## Signature / Usage

Transition Repo Mirror (`POST /v1/origin/repos/{ownerSlug}/{repoName}/mirror:transition`):

```bash
curl --request POST \
  --url 'https://api.cursor.com/v1/origin/repos/OWNER_SLUG/REPO_NAME/mirror:transition' \
  --header 'Authorization: Bearer YOUR_ORIGIN_TOKEN' \
  --header 'Content-Type: application/json' \
  --data '{
  "transition": "initial_to_inbound"
}'
```

Detach Repo Mirror (`DELETE .../mirror`; returns `204 No Content`):

```bash
curl --request DELETE \
  --url 'https://api.cursor.com/v1/origin/repos/OWNER_SLUG/REPO_NAME/mirror' \
  --header 'Authorization: Bearer YOUR_ORIGIN_TOKEN'
```

Get Mirror Transition Job (`GET .../mirror/transition-jobs/{jobId}`):

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/origin/repos/OWNER_SLUG/REPO_NAME/mirror/transition-jobs/JOB_ID' \
  --header 'Authorization: Bearer YOUR_ORIGIN_TOKEN'
```

Get Active Mirror Transition Job (`GET .../mirror/transition-jobs:active`):

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/origin/repos/OWNER_SLUG/REPO_NAME/mirror/transition-jobs:active' \
  --header 'Authorization: Bearer YOUR_ORIGIN_TOKEN'
```

Job response shape (Get Mirror Transition Job). Transition Repo Mirror does not return the job at the top level: it returns `{ "repository": {...}, "job": {...} }`, so read the job ID from `job.id`:

```json
{
  "id": "rmt_01k2ja2000e0080000000000m3",
  "transition": "initial_to_inbound",
  "status": "succeeded",
  "phase": "completed",
  "attemptCount": 1,
  "startedAt": "2026-08-02T15:00:00Z",
  "completedAt": "2026-08-02T15:12:00Z",
  "createdAt": "2026-08-02T14:59:30Z",
  "updatedAt": "2026-08-02T15:12:00Z"
}
```

## Options / Props

Endpoints:

| Endpoint | Scope | Auth |
| --- | --- | --- |
| Transition Repo Mirror | `repository:mirror:write` | Grok Build user credential |
| Detach Repo Mirror | `repository:mirror:delete` | Grok Build user credential |
| Get Mirror Transition Job | `repository:mirror:read` | Grok Build user credential |
| Get Active Mirror Transition Job | `repository:mirror:read` | Grok Build user credential |

Transition request body: `transition` (string, required): `initial_to_inbound`, which retries a mirror whose initial sync failed and brings it to `inbound`. Path parameters: `ownerSlug`, `repoName` (both required); `jobId` for the job lookup.

Job fields:

| Field | Type | Description |
| --- | --- | --- |
| `id` | string | Unique identifier of the job. |
| `transition` | string | The mirror-direction change. Allowed values: `initial_to_inbound`. |
| `status` | string | `queued`, `running`, `succeeded`, `failed_rolled_back`, `requires_attention`, `superseded`. `succeeded`, `failed_rolled_back`, and `superseded` are terminal; `requires_attention` needs operator intervention. |
| `phase` | string | Progress detail: `queued`, `starting`, `draining-writes`, `initializing-mirror-fetch`, `finalizing-mirror-fetch`, `finalizing-mirror-push`, `snapshotting-refs`, `verifying-integrity`, `reopening-inbound-mirror`, `committing-target-status`, `rolling-back`, or `completed`. New phases can appear; poll `status`. |
| `attemptCount` | integer | Number of attempts. |
| `drainUntil` | string | RFC 3339 end of the write-drain window; absent outside the draining phase. |
| `lastErrorCode` | string | Stable failure code such as `InboundMirrorDrainTimeout` or `MirrorIntegrityMismatch`. |
| `lastErrorMessage` | string | Human-readable detail for `lastErrorCode`. |
| `startedAt` / `completedAt` / `createdAt` / `updatedAt` | string | RFC 3339 timestamps. |

Active-job response fields: `activeJob` (current job, absent when none) and `lastJob` (most recent terminal job). A repository that never transitioned returns an empty object.

## Notes

- An Origin App can't request `repository:mirror:write` or `repository:mirror:delete`; it can request `repository:mirror:read` to read `mirror` on Get Repo and call the two job lookups with an installation token. You must also administer the repository on its upstream GitHub source; otherwise `403`.
- Source inconsistency: the page introduction says to call these endpoints "as a Grok Build user, not from an Origin App", and each endpoint's **Auth** line (including Get Mirror Transition Job and Get Active Mirror Transition Job) says "Grok Build user credential", while the same page says an app "can request `repository:mirror:read` ... to call the two transition job lookups with an installation token". Read the intro and the table as covering the write operations (Transition, Detach); the two read-only job lookups also accept an installation token holding `repository:mirror:read`.
- These are user policy scopes: Transition requires Write (`repository:mirror:write`), Detach requires Admin (`repository:mirror:delete`). Sign in with `origin auth login`, or pass a Grok Build API key through `origin api`.
- A repository not in the transition's expected start state, or with an active transition job, returns `FailedPrecondition` (HTTP 400).
- Detach is permanent through this API. For an `inbound` repository Origin waits up to 2 minutes for the last fetch from GitHub; failures return `FailedPrecondition` (HTTP 400), `Unavailable` (503), or `DeadlineExceeded` (408), and the repository stays mirrored. Detaching an already-detached repository succeeds without effect; a repository that never had a mirror, or a detach that races another mirror-state change, returns `FailedPrecondition` (HTTP 400). When the GitHub App installation is gone or suspended, or the GitHub repository no longer exists, Origin detaches without a last fetch. Origin keeps the mirror's deploy key but doesn't use it.
- Source: https://docs.grok.com/build/agents-window/api/origin/migrations (retrieved 2026-12-24)

## Related

- [Mirror a GitHub repository](./mirror-github.md)
- [Scopes](./api-scopes.md)
- [CLI commands (mirrors)](./cli-commands.md)
