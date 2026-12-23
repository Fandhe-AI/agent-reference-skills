---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API: artifacts and agent lifecycle

Endpoints to list and download agent artifacts and to archive, unarchive, or permanently delete an agent.

## Signature / Usage

A first request from this page (all operations are under Options / Props):

```bash
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/artifacts \
  -u YOUR_API_KEY:
```

## Options / Props

### Artifacts

Artifacts are agent-scoped because the workspace persists across runs.

#### List artifacts

List artifacts produced by an agent. Each artifact's `path` is relative to the workspace's `artifacts/` directory.

> [!NOTE]
>
> Pass the `path` value returned here directly to [Download An Artifact](#download-an-artifact). v1 paths are relative; absolute v0 paths (`/opt/cursor/artifacts/...`) are not accepted.

##### Path parameters

`id` string — Unique identifier for the agent.

```bash
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/artifacts \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "items": [
    {
      "path": "artifacts/screenshot.png",
      "sizeBytes": 12345,
      "updatedAt": "2026-04-13T18:45:00.000Z"
    }
  ]
}
```

#### Download an artifact

Retrieve a temporary 15-minute presigned S3 URL for a specific artifact.

##### Path parameters

`id` string — Unique identifier for the agent.

##### Query parameters

`path` string — Relative artifact path returned by List Artifacts (for example, artifacts/screenshot.png). Must be under artifacts/.

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/artifacts/download?path=artifacts/screenshot.png' \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "url": "https://cloud-agent-artifacts.s3.us-east-1.amazonaws.com/...",
  "expiresAt": "2026-04-13T19:00:00.000Z"
}
```

### Agent lifecycle

#### Archive an agent

Archive an agent. Archived agents remain readable but cannot accept new runs until unarchived. Use this for reversible "soft delete" flows.

> [!NOTE]
>
> Archive is idempotent—re-archiving an already-archived agent returns `200` with no change. You don't need to check current state before calling.

##### Path parameters

`id` string — Unique identifier for the agent.

```bash
curl --request POST \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/archive \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "id": "bc-00000000-0000-0000-0000-000000000001"
}
```

#### Unarchive an agent

Unarchive an agent so it can accept new runs again.

> [!NOTE]
>
> Unarchive is idempotent—calling it on an already-active agent returns `200` with no change.

##### Path parameters

`id` string — Unique identifier for the agent.

```bash
curl --request POST \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/unarchive \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "id": "bc-00000000-0000-0000-0000-000000000001"
}
```

#### Delete an agent permanently

Permanently delete an agent. This action is irreversible. Use [Archive](#archive-an-agent) for reversible removal.

##### Path parameters

`id` string — Unique identifier for the agent.

```bash
curl --request DELETE \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001 \
  -u YOUR_API_KEY:
```

**Response:**

```json
{
  "id": "bc-00000000-0000-0000-0000-000000000001"
}
```

## Notes

- Source inconsistency: the source says each artifact `path` "is relative to the workspace's `artifacts/` directory", but its List Artifacts response example and the Download `path` parameter description (for example, `artifacts/screenshot.png`; "Must be under artifacts/") include the `artifacts/` prefix. Pass the `path` value exactly as returned by List Artifacts, as the source also instructs, rather than building it yourself.
- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-23)

## Related

- [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md)
- [security.md](./security.md)
