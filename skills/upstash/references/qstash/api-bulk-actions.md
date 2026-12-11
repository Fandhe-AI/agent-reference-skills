# REST API: Bulk Actions

Track asynchronous bulk actions (filter-based message cancel, DLQ delete and DLQ retry) through the QStash REST API.

## Signature / Usage

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/v2/bulkActions` | List bulk actions |
| `GET` | `/v2/bulkActions/{actionId}` | Get one bulk action (404 if unknown) |

Adapted (not in the official docs): the official page is an OpenAPI spec without a curl example; this request is built from its path and query parameter definitions.

```bash
curl "https://qstash.upstash.io/v2/bulkActions?state=IN_PROGRESS" \
  -H "Authorization: Bearer <QSTASH_TOKEN>"
```

## Options / Props

### List query parameters

| Name | Type | Description |
| --- | --- | --- |
| `cursor` | string | Pagination cursor |
| `count` | integer | Default 100, scanned per page; values above 1000 are treated as 1000 |
| `state` | enum | `IN_PROGRESS` \| `FINISHED` |

`400` for invalid `count`, `cursor` or `state`.

### List response fields

| Name | Description |
| --- | --- |
| `bulkActions[]` | Bulk actions |
| `cursor` | Pagination cursor |

### Bulk action fields

| Name | Description |
| --- | --- |
| `actionId` | Action ID |
| `kind` | `cancel` \| `dlq_delete` \| `dlq_retry` |
| `state` | State |
| `total` | Messages matched at creation |
| `processed` | Processed count |
| `createdAt` | Creation time |
| `completedAt` | Only when finished |
| `filter` | The filter parameters used |

## Notes

- Bulk actions are created by `DELETE /v2/messages` with filters and `async=true` (the response contains `actionId`; see `api-messages.md`), or by the DLQ async bulk endpoints `DELETE /v2/dlq/bulk` and `POST /v2/dlq/retry/bulk` (see `api-dlq.md`).
- Console / usage description is on `bulk-actions.md`.
- The REST API (`https://qstash.upstash.io`, bearer `QSTASH_TOKEN`) is distinct from the Upstash developer API and from Redis / Vector REST. Auth is the `Authorization: Bearer <QSTASH_TOKEN>` header, or the `qstash_token` query parameter where headers cannot be set. The OpenAPI spec lists regional servers `https://qstash-{region}.upstash.io` (`eu-central-1` default, `us-east-1`).
- Source: https://upstash.com/docs/qstash/api/authentication (fetched 2026-11-14; no version pin on the site)
- Source: https://upstash.com/docs/qstash/api-reference/bulk-actions/list-bulk-actions , https://upstash.com/docs/qstash/api-reference/bulk-actions/get-a-bulk-action (fetched 2026-11-14; no version pin on the site)
- Source: https://github.com/upstash/docs/blob/cf874bcd3ccce1f1dfce369114d74ca423a3716e/qstash/openapi.yaml (`kind` enum `cancel, dlq_delete, dlq_retry`; fetched 2026-12-10)

## Related

- [bulk-actions.md](./bulk-actions.md)
- [api-messages.md](./api-messages.md)
