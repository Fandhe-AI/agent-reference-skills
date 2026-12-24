---
source: https://firebase.google.com/docs/database/usage/profile
---

# Profile a database

The Firebase CLI records all activity for a while and reports speed, bandwidth and unindexed queries.

## Signature / Usage

Initialize the CLI for the project, start profiling and press Enter to finish:

```bash
firebase database:profile
```

Show every operation, with `userAgent` strings and IP addresses of clients:

```bash
firebase database:profile --raw
```

A raw record:

```js
{
    "allowed": true, // If security rules allow the operation
    "bytes": 1,
    "millis": 2,
    "name": "realtime-write",
    "path": [
        "foo"
    ],
    "timestamp": 1484776538763
}
```

## Options / Props

| Flag | Description |
| --- | --- |
| `-o, --output <filename>` | Save the output to a file |
| `-d, --duration <seconds>` | Collect for this many seconds |
| `-i, --input <filename>` | Build the report from a file instead of the live stream |
| `--raw` | Raw statistics as newline-delimited JSON |
| `--no-collapse` | Do not collapse similar paths into `$wildcard` |
| `--instance <instance>` | Profile a database other than the default one |

| Report | Contents |
| --- | --- |
| Speed | Path, count, average execution speed, average pending time and permission-denied count for reads, writes, connects and broadcasts (no permission-denied count for broadcasts) |
| Bandwidth | Path, total, count and average of downloaded and uploaded bytes |
| Unindexed queries | Path, the index rule to add and the count |

| Operation | Meaning |
| --- | --- |
| `concurrent-connect` / `concurrent-disconnect` | A realtime client connects / disconnects; not used for REST |
| `realtime-write` | `set()` and `push()`; deletes appear with 0 bytes |
| `realtime-transaction` | Transactions, including retries |
| `realtime-update` | Updates of specific data |
| `listener-listen` / `listener-unlisten` | A client starts / stops listening |
| `listener-broadcast` | Data sent to listening clients; one per update, however many clients receive it |
| `rest-read` | `GET` |
| `rest-write` | `PUT` and `POST`; `DELETE` appears with 0 bytes |
| `rest-transaction` | Requests with ETag or `if-match` |
| `rest-update` | `PATCH` |
| `on-disconnect-put` / `on-disconnect-update` / `on-disconnect-cancel` | Registering or cancelling disconnect operations |
| `run-on-disconnect` | Aggregated run of a client's disconnect operations |

## Notes

- You must be an editor or owner of the project.
- Raw output contains personal data such as IP addresses. Store and share it accordingly.
- Do not estimate billing from the profile: it leaves out protocol and SSL overhead.
- High pending time means requests are queued, because of too many requests (shard the data) or long-running operations.
- More than 25 children of a path are collapsed into a parent path marked `$wildcard`. A write at the root makes related downloads appear at the root.
- An unindexed query makes the client download the whole location and filter it locally.
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/src/commands/database-profile.ts (flags, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/usage/profile (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Index your data](./security-indexing-data.md)
- [Monitor usage and performance](./usage-monitor-usage.md)
