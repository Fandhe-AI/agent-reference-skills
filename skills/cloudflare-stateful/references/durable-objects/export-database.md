---
source: https://developers.cloudflare.com/durable-objects/observability/export-database/
---

# Export a SQLite database for debugging

Download a single SQLite-backed Durable Object's database, inspect table definitions and stored rows locally, and compare them with an earlier export, without waking the object or executing its application code. The export reads persisted snapshots and uploaded write-ahead log (WAL) history from cold storage.

## Signature / Usage

### Export by Worker, class, and name

For objects addressed with `getByName()` or `idFromName()`. The command writes `lobby.sqlite` to the current directory.

```sh
cf durable-objects export --worker my-worker --class ChatRoom --name lobby
```

```sh
sqlite3 -readonly lobby.sqlite ".tables"
sqlite3 -readonly lobby.sqlite ".schema messages"
```

### Export by unique ID

For objects created with `newUniqueId()`, or when you already have the 64-character hex ID, pass `--id` instead of `--name`.

```sh
cf durable-objects export --worker my-worker --class ChatRoom \
  --id 0123456789abcdef0123456789abcdef0123456789abcdef0123456789abcdef
```

### Export objects in a jurisdiction

`--jurisdiction` cannot be combined with `--id`, because a Durable Object ID already encodes its jurisdiction.

```sh
cf durable-objects export --worker my-worker --class ChatRoom --name lobby --jurisdiction eu
```

### Target by namespace ID and choose an output path

Use when a Worker and class match more than one namespace, or you already have the namespace ID. `--dry-run` inspects the resolved request without downloading.

```sh
cf durable-objects export --namespace-id 0123456789abcdef0123456789abcdef \
  --name lobby --output ./exports/lobby.sqlite
```

### Export an earlier state

By default, exports use the latest state available in cold storage. To export a state from the past 30 days, pass either `--bookmark` or `--timestamp`, not both; neither changes the live object. Set `BOOKMARK` to a bookmark from `ctx.storage.getCurrentBookmark()` or `ctx.storage.getBookmarkForTime()`.

```sh
cf durable-objects export --worker my-worker --class ChatRoom --name lobby \
  --bookmark "$BOOKMARK" --output lobby-earlier.sqlite
sqlite3 -readonly lobby-earlier.sqlite ".schema messages"
```

A timestamp selects the latest state in cold storage at or before that time, so recent writes may still be missing. If a requested bookmark has not reached cold storage, the API returns HTTP `409`; retry later.

### Structured result

The command returns `file` and `incomplete`; starting in `cf` 1.2.0 it also returns the bookmark of the exported state, or `null` if the archive has no bookmark.

```json
{
  "file": "lobby.sqlite",
  "incomplete": false,
  "bookmark": "0000007b-0000b26e-00001538-0c3e87bb37b3db5cc52eedb93cd3b96b"
}
```

If reconstruction ended early, `cf` prints a warning to `stderr` and still writes the file with `incomplete: true`. Scripts must check the `incomplete` field explicitly rather than assuming that file creation or command completion means a complete export.

### REST API

```txt
GET https://api.cloudflare.com/client/v4/accounts/{account_id}/workers/durable_objects/namespaces/{namespace_id}/export
```

Export by object name and jurisdiction:

```sh
curl --fail-with-body -L \
  -H "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
  "https://api.cloudflare.com/client/v4/accounts/${ACCOUNT_ID}/workers/durable_objects/namespaces/${NAMESPACE_ID}/export?durable_object_name=lobby&jurisdiction=none" \
  -o lobby.zip
```

Export by Durable Object ID:

```sh
curl --fail-with-body -L \
  -H "Authorization: Bearer $CLOUDFLARE_API_TOKEN" \
  "https://api.cloudflare.com/client/v4/accounts/${ACCOUNT_ID}/workers/durable_objects/namespaces/${NAMESPACE_ID}/export?durable_object_id=${DURABLE_OBJECT_ID}" \
  -o object.zip
```

### Open the ZIP archive

On HTTP `200` the API returns `Content-Type: application/zip` and `Content-Disposition: attachment; filename="<durable_object_id>.zip"`, streaming an uncompressed ZIP64 archive. Do not rename the `.zip` to `.sqlite` or discard `main.sqlite-wal`: recent committed writes live in the WAL until SQLite checkpoints them into `main.sqlite`.

```sh
unzip lobby.zip -d ./lobby-export
test ! -f ./lobby-export/INCOMPLETE.txt || echo "Warning: export is incomplete"
sqlite3 ./lobby-export/main.sqlite "PRAGMA journal_mode = DELETE;"
```

After `PRAGMA journal_mode = DELETE;` succeeds, `./lobby-export/main.sqlite` is a standalone SQLite database file.

## Options / Props

### CLI options

| Name | Description |
| --- | --- |
| `--worker <worker>` | Worker that defines the Durable Object class. Required with `--class` unless `--namespace-id` is set. |
| `--class <class>` | Durable Object class name. Required with `--worker` unless `--namespace-id` is set. |
| `--name <name>` | Exact, case-sensitive object name passed to `getByName()` or `idFromName()`. Required unless `--id` is set. |
| `--id <hex>` | The object's 64-character hex ID. Mutually exclusive with `--name` and `--jurisdiction`. |
| `--jurisdiction <value>` | Jurisdiction for name-based lookup: `eu`, `us`, `fedramp`, or `none` (default). |
| `--namespace-id <id>` | 32-character hex Durable Object namespace ID. Use instead of `--worker` and `--class`. |
| `--bookmark <bookmark>` | Export the state at a point-in-time recovery bookmark from the past 30 days. |
| `--timestamp <time>` | Export the latest stored state at or before a time in the past 30 days. Specify Unix seconds or an RFC 3339 timestamp. |
| `--output`, `-o <file>` | Destination path. Defaults to `<name or id>.sqlite` in the current directory (characters outside `A-Z`, `a-z`, `0-9`, `_`, `.`, and `-` are replaced with `_`). |
| `--dry-run` | Validate arguments and print the API request without executing. |

### REST query parameters

Pass either `durable_object_id`, or both `durable_object_name` and `jurisdiction`. Unknown or repeated query parameters return HTTP `400`. Omit `bookmark` and `timestamp` for the latest state in cold storage; to export an earlier state pass one of them, not both.

| Name | Required | Description |
| --- | --- | --- |
| `durable_object_id` | Required unless `durable_object_name` is set | The Durable Object's 64-character hex ID. Works for objects in any jurisdiction. |
| `durable_object_name` | Required unless `durable_object_id` is set | Exact, case-sensitive object name. Must be paired with `jurisdiction`. |
| `jurisdiction` | Required with `durable_object_name` | Jurisdiction of a named object: `none`, `eu`, `us`, or `fedramp`. Pass `none` for objects without a jurisdiction. |
| `bookmark` | Optional | Export the state at a bookmark from the past 30 days. |
| `timestamp` | Optional | Export the latest stored state at or before an RFC 3339 timestamp from the past 30 days. Unlike the CLI, the API does not accept Unix seconds. |

### HTTP status codes

| Status | Meaning |
| --- | --- |
| `200` | Streams the ZIP archive (`application/zip`). If an upstream failure interrupts streaming after headers are sent, the connection is reset so clients do not mistake a truncated stream for a complete archive. |
| `400` | Missing or invalid selector (for example, `durable_object_name` without `jurisdiction`), invalid `jurisdiction`, malformed `namespace_id`, or unknown/repeated query parameter. |
| `401` / `403` | Missing or insufficient permissions (requires `Editor` access on the implementing Worker), namespace without an owning Worker, account mismatch, or unsupported namespace type (KV-backed or colo-local Durable Object). |
| `404` | Namespace not found, or the Durable Object has no stored data. Because any name hashes to a valid Durable Object ID, a misspelled `durable_object_name` or wrong `jurisdiction` resolves to an empty object and returns `404`. |
| `409` | The requested bookmark has not reached durable storage, or it identifies the state before a recovery that is still in progress. Retry later. |
| `429` | The account has reached an export concurrency or start-rate limit. Wait at least the number of seconds in the `Retry-After` response header before retrying. |
| `503` | Shared export capacity is temporarily exhausted. Exports are rejected rather than queued; retry with bounded exponential backoff and jitter. |

### ZIP archive contents

| Name | Description |
| --- | --- |
| `main.sqlite` | The base SQLite database snapshot. |
| `main.sqlite-wal` | Committed write-ahead log (WAL) frames replayed after the snapshot. |
| `BOOKMARK.txt` | The bookmark of the exported state for a complete export. |
| `INCOMPLETE.txt` | Present only if log replay stopped early after `main.sqlite` had already started streaming. |

### Recommended approach by task

| Task | Recommended approach |
| --- | --- |
| A query fails for one object | Export the object's database and check its schema locally. |
| Live administrative SQL queries or edits | Use [Data Studio](./data-studio.md) (sends requests to the deployed object and incurs usage). |
| Current application decisions and mutations | Call the owning Durable Object through your Worker application interface. |
| Search across many objects | Maintain a separate index (Architecture guidance: https://developers.cloudflare.com/durable-objects/best-practices/architecture-guidance/). |
| Analytics across many objects | Use Basin to aggregate application events and query trends across objects. |
| Restoring an object to an earlier state | Use point-in-time recovery (PITR, see [sqlite-storage-api.md](./sqlite-storage-api.md)). Database export does not add file import or restore. |

## Notes

- Supported only for global, SQLite-backed Durable Objects. Requests for key-value-backed or colo-local namespaces return HTTP `403`. SQLite-backed objects that also use the key-value Storage API can be exported, and the file is a full SQLite database including internal Durable Object tables.
- Each export targets a single object by name or ID; it is for targeted inspection and debugging, not bulk exports or fleet-wide backups.
- You need at least `Editor` access to the Worker that implements the Durable Object (same requirement as Data Studio).
- `--worker`, `--class` and `--name` need Cloudflare CLI (`cf`) 1.0.0 or later; `--bookmark` and `--timestamp` need 1.2.0 or later (check with `cf --version`). `--local` is not supported for `cf durable-objects export`.
- `cf` downloads the archive, folds the WAL into `main.sqlite` (`PRAGMA journal_mode = DELETE`) and writes a single standalone `.sqlite` file. Changes to the local file do not affect the live object.
- If a column or table is missing from an export, check freshness and completeness before concluding that a migration failed.

### Freshness and completeness

- Writes are acknowledged before cold-storage upload completes, so **recent acknowledged writes may be absent** from an export of an active object; this does not mean they were lost in the live object. If an active session has not uploaded any log batch yet, the export reflects the state at the start of that session.
- In-memory state is excluded. Exports of multiple objects are independent snapshots (no cross-object consistency).
- `incomplete: true` (or `INCOMPLETE.txt`): WAL replay stopped early after `main.sqlite` started streaming (for example a single uncommitted transaction whose WAL frames exceed 64 MiB, or a replay error), so the database reflects an earlier committed state.
- `incomplete: false`: replay completed through the selected cold-storage history. **This does not guarantee that every recently acknowledged write on an active object is included.** For automated jobs require `incomplete: false`, verify ZIP/SQLite integrity, and apply a separate application-level freshness policy where needed.

### Limits and timeouts

- All namespaces and objects in an account share the export limits (see [limits.md](./limits.md)): up to two exports at once (each holds a slot until its stream ends; a third is rejected, not queued), and up to 10 starts in any rolling 60-second window. An accepted request counts even if validation or namespace lookup later fails; requests rejected with `429` do not.
- Honor `Retry-After` on `429`. Shared capacity can also cause `503` below your account limits; use bounded exponential backoff with jitter, and limit retry attempts for both statuses.
- The stream fails if the client stops reading or no data is produced for 60 seconds. There is no fixed overall transfer duration limit while data continues to stream.
- Known limitation: if the object called `storage.deleteAll()` and then wrote new data, replay across the reset can currently stop early and produce an incomplete export containing the pre-reset state.
- No import or restore: the export is a read-only copy for offline use.

### Audit logging and data security

- Every export is recorded with audit logging v1 under the `DURABLE_OBJECT_DATA_STUDIO` source as two events, `Data Studio export executed` (begin) and `Data Studio export completed` (finished or failed, `STATUS_SUCCESS` / `STATUS_FAIL`), correlated by `query_id` with `durable_object_id` (plus `durable_object_name` and `jurisdiction` when targeted by name). Requests rejected with `429` do not emit these events.
- The file contains the object's full stored database, including internal tables. Never expose administrative API tokens or export endpoints in browser or untrusted client code. Apply access controls, encryption, retention and regional residency controls to downloaded files and archival buckets yourself; exporting a jurisdictional object does not apply jurisdiction restrictions to the local file or destination storage.
- Source: https://developers.cloudflare.com/durable-objects/observability/export-database/index.md (cloudflare-docs production 71961e3c3, fetched 2026-12-24)

## Related

- [Data Studio](./data-studio.md)
- [SQLite-backed storage API](./sqlite-storage-api.md)
- [Limits](./limits.md)
- [DurableObjectId](./id.md)
- [Data location](./data-location.md)
