---
source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints
---

# Cloud Agents API: artifacts and agent lifecycle

Endpoints to list and download agent artifacts and to archive, unarchive, or permanently delete an agent.

## Signature / Usage

```bash
curl --request GET \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/artifacts \
  -u YOUR_API_KEY:
```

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

```bash
curl --request GET \
  --url 'https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/artifacts/download?path=artifacts/screenshot.png' \
  -u YOUR_API_KEY:
```

```json
{
  "url": "https://cloud-agent-artifacts.s3.us-east-1.amazonaws.com/...",
  "expiresAt": "2026-04-13T19:00:00.000Z"
}
```

```bash
curl --request POST \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/archive \
  -u YOUR_API_KEY:
```

```bash
curl --request POST \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001/unarchive \
  -u YOUR_API_KEY:
```

```bash
curl --request DELETE \
  --url https://api.cursor.com/v1/agents/bc-00000000-0000-0000-0000-000000000001 \
  -u YOUR_API_KEY:
```

## Options / Props

| Method and path | Purpose |
| :-- | :-- |
| `GET /v1/agents/{id}/artifacts` | List artifacts produced by an agent |
| `GET /v1/agents/{id}/artifacts/download` | Temporary 15-minute presigned S3 URL; query `path` (relative artifact path returned by List Artifacts, for example `artifacts/screenshot.png`; must be under `artifacts/`) |
| `POST /v1/agents/{id}/archive` | Archive an agent |
| `POST /v1/agents/{id}/unarchive` | Unarchive an agent |
| `DELETE /v1/agents/{id}` | Delete an agent permanently |

## Notes

- Source: https://docs.grok.com/build/agents-window/cloud-agent/api/endpoints (retrieved 2026-12-07)
- Artifacts are agent-scoped because the workspace persists across runs. Each artifact `path` is relative to the workspace's `artifacts/` directory; v1 paths are relative and absolute v0 paths (`/opt/cursor/artifacts/...`) are not accepted.
- Source inconsistency: the source says each artifact `path` "is relative to the workspace's `artifacts/` directory", but its List Artifacts response example and the Download `path` parameter description (for example, `artifacts/screenshot.png`; "Must be under artifacts/") include the `artifacts/` prefix. Pass the `path` value exactly as returned by List Artifacts, as the source also instructs, rather than building it yourself.
- Archived agents remain readable but cannot accept new runs until unarchived. Archive and unarchive are idempotent (`200` with no change). Permanent delete is irreversible; use Archive for reversible removal.

## Related

- [api-endpoints-agents-runs.md](./api-endpoints-agents-runs.md)
- security.md (https://docs.grok.com/build/agents-window/cloud-agent/security; added to this skill in a later split PR)
