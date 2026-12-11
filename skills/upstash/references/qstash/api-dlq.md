# REST API: Dead Letter Queue

List, get, retry and delete dead letter queue messages (single, multiple IDs, async bulk and deprecated sync bulk) through the QStash REST API.

## Signature / Usage

| Method | Path | Purpose |
| --- | --- | --- |
| `GET` | `/v2/dlq` | List DLQ messages (cursor pagination) |
| `GET` | `/v2/dlq/{dlqId}` | Get one DLQ message (404 if absent) |
| `POST` | `/v2/dlq/retry/{dlqId}` | Retry one (201, `{ messageId, deduplicated }`) |
| `POST` | `/v2/dlq/retry/bulk` | Retry Async Bulk: creates a bulk action retrying every DLQ message matching the filters (omit all filters to retry the entire DLQ); 200 `{ actionId, total }`, 412 if too many bulk actions are in progress |
| `POST` | `/v2/dlq/retry/multi` | Retry Multiple IDs: `dlqIds` in the JSON body (or in the query string when the body is empty; the body wins); 200 `{ responses[] }` in the same order, 400 for an empty or invalid list, 404 if an entry is missing |
| `POST` | `/v2/dlq/retry` | Retry Sync Bulk (deprecated): retries one page of messages matching the filters, returns a `cursor` (200; 404 if some not found) |
| `DELETE` | `/v2/dlq/{dlqId}` | Delete Single ID |
| `DELETE` | `/v2/dlq/bulk` | Delete Async Bulk: creates a bulk action deleting every DLQ message matching the filters (omit all filters to delete the entire DLQ); 200 `{ actionId, total }`, 412 if too many bulk actions are in progress |
| `DELETE` | `/v2/dlq/multi` | Delete Multiple IDs: `dlqIds` in the JSON body (or the query string when the body is empty); 200 `{ deleted }`, 400 for an empty or invalid list |
| `DELETE` | `/v2/dlq` | Delete Sync Bulk (deprecated): deletes one page of messages matching the filters (200, `{ cursor, deleted }`) |

Adapted (not in the official docs): the official page is an OpenAPI spec without a curl example; this request is built from its path and query parameter definitions.

```bash
curl "https://qstash.upstash.io/v2/dlq?count=50&responseStatus=500" \
  -H "Authorization: Bearer <QSTASH_TOKEN>"
```

## Options / Props

### List / bulk query parameters

The async bulk endpoints (`/v2/dlq/bulk`, `/v2/dlq/retry/bulk`) take the filter parameters below except `cursor` and `count`. Identical filters submitted while an action is in progress return the existing action; progress is read with Get a Bulk Action (`api-bulk-actions.md`), where the action `kind` is `dlq_delete` or `dlq_retry`.

| Name | Type | Description |
| --- | --- | --- |
| `cursor` | string | Pagination cursor |
| `messageId` | string | Filter (array filters accept multiple values) |
| `url` | string | Filter (array filters accept multiple values) |
| `topicName` | string | Filter (array filters accept multiple values) |
| `scheduleId` | string | Filter (array filters accept multiple values) |
| `queueName` | string | Filter (array filters accept multiple values) |
| `fromDate` / `toDate` | unix ms | Inclusive |
| `responseStatus` | integer | Status of the last attempt |
| `callerIp` | string | Filter (array filters accept multiple values) |
| `label` | string | Filter (array filters accept multiple values) |
| `count` | integer | Default 100; list and sync bulk delete (sync bulk retry: maximum 100) |
| `flowControlKey` | string | Accepted by the bulk retry and bulk delete endpoints only (not by the list endpoint) |
| `dlqIds` | array | Multiple-IDs endpoints only (`/multi`; also accepted in the JSON body `{ "dlqIds": [...] }`) |

### Retry override headers

The single-ID, multiple-IDs, async bulk and sync bulk retry endpoints accept these headers to override each retried message: `Upstash-Method`, `Upstash-Timeout`, `Upstash-Retries` (`0` disables retries), `Upstash-Retry-Delay`, `Upstash-Delay`, `Upstash-Not-Before` (unix seconds, takes precedence over `Upstash-Delay`), `Upstash-Label`, `Upstash-Flow-Control-Key`, `Upstash-Flow-Control-Value` (`parallelism=<value>, rate=<value>, period=<value>`), `Upstash-Callback`, `Upstash-Failure-Callback`.

### DLQ message fields

| Name | Description |
| --- | --- |
| All message fields | `messageId`, `url`, `topicName`, `endpointName`, `method`, `header`, `body` / `bodyBase64`, `maxRetries`, `notBefore`, `createdAt`, `callback`, `failureCallback`, `queueName`, `scheduleId`, `callerIP`, `labels`, flow control fields |
| `responseStatus` | Additional DLQ field |
| `responseHeader` | Additional DLQ field |
| `responseBody` / `responseBodyBase64` | Additional DLQ field |

The list response wraps them in `messages` with a `cursor`.

## Notes

- Retrying creates new messages with the same body and headers and removes the originals from the DLQ; configuration headers (for example `Upstash-Retries: 0`) can be passed to override the original settings.
- SDK equivalent: `dlq.md`.
- Source inconsistency: the OpenAPI spec (upstash/docs `cf874bcd`) marks the sync bulk endpoints deprecated ("use Async Bulk") and no longer lists `dlqIds` on `DELETE /v2/dlq` / `POST /v2/dlq/retry`, but `@upstash/qstash` 2.13.0 (`client.dlq.retry` / `client.dlq.delete`, checked in the package source) still sends `dlqIds` and filters to those two paths, and exposes no method for `/v2/dlq/bulk`, `/v2/dlq/retry/bulk` or the `/multi` paths. Use the REST endpoints for async bulk and multiple IDs.
- The REST API (`https://qstash.upstash.io`, bearer `QSTASH_TOKEN`) is distinct from the Upstash developer API and from Redis / Vector REST. Auth is the `Authorization: Bearer <QSTASH_TOKEN>` header, or the `qstash_token` query parameter where headers cannot be set. The OpenAPI spec lists regional servers `https://qstash-{region}.upstash.io` (`eu-central-1` default, `us-east-1`).
- Source: https://upstash.com/docs/qstash/api/authentication (fetched 2026-11-14; no version pin on the site)
- Source: https://upstash.com/docs/qstash/api-reference/dlq/list-dlq-messages , https://upstash.com/docs/qstash/api-reference/dlq/get-a-dlq-message , https://upstash.com/docs/qstash/api-reference/dlq/retry-a-dlq-message , https://upstash.com/docs/qstash/api-reference/dlq/bulk-retry-dlq-messages , https://upstash.com/docs/qstash/api-reference/dlq/delete-a-dlq-message , https://upstash.com/docs/qstash/api-reference/dlq/bulk-delete-dlq-messages (fetched 2026-11-14; no version pin on the site)
- Source: https://github.com/upstash/docs/blob/cf874bcd3ccce1f1dfce369114d74ca423a3716e/qstash/openapi.yaml (`/v2/dlq/bulk`, `/v2/dlq/retry/bulk`, `/v2/dlq/multi`, `/v2/dlq/retry/multi`, the sync bulk deprecation and the retry override headers; fetched 2026-12-10 from upstash/docs `cf874bcd`)

## Related

- [dlq.md](./dlq.md)
- [retry.md](./retry.md)
