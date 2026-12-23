---
source: https://docs.cloud.google.com/firestore/native/docs/query-insights
---

# Query insights

The Query insights dashboard (Google Cloud console, **Databases** > your database > **Query insights**) identifies the most frequently used and high-latency queries, tracks query stats over time and, for Enterprise edition databases, recommends composite indexes.

## Signature / Usage

Snippet taken from https://docs.cloud.google.com/firestore/native/docs/enterprise-indexing (the Query insights page has no code). Recommended indexes are never created automatically; create one manually, for example:

```bash
gcloud firestore indexes composite create \
--database='DATABASE_ID' \
--collection-group=COLLECTION \
--field-config=FIELD_CONFIGURATION \
--query-scope=collection-group \
--density=dense
```

## Options / Props

### Covered API methods

`listDocuments`, `listCollectionIds`, `runQuery`, `runAggregationQuery`, `partitionQuery` and `executePipeline`. Queries with equivalent structures are grouped under one normalized query. The selectable duration ranges from 1 minute to 30 days.

### Metrics

| Metric | Meaning |
|---|---|
| Normalized query text | Query structure as text |
| Execution count | Executions in the selected window |
| Error count | Errors in the selected window |
| Average execution duration (ms) | Average database processing time |
| Average number of results returned | Documents, collection IDs and aggregated buckets |
| Average number of documents scanned | Documents scanned in a query |
| Average number of index entries scanned | Index entries examined |
| Load by average time | Filter for top queries by average latency |
| Load by total (billable) read operations | Filter for top queries by total billable read operations |
| Index recommendations | Recommended composite indexes, used indexes and estimated workload impact (Enterprise edition) |

### Granularity and retention

| Interval | Granularity | Stored for |
|---|---|---|
| Up to 6 hours ago | 1 minute | 6 hours |
| Up to 4 days ago | 10 minutes | 4 days |
| Up to 30 days ago | 1 hour | 30 days (maximum retention) |

### Index recommendations

Enterprise edition only (Native mode and MongoDB compatibility; not Standard edition). An offline batch pipeline periodically extracts equality, sort and range predicates from historical top queries, generates candidate indexes (Equality > Sort > Range) and ranks them with the query engine's cost model.

| Impact tier | Meaning |
|---|---|
| HIGH | Converts full collection scans to selective index seeks |
| MEDIUM | Eliminates expensive operations such as in-memory sorting |
| LOW | Minor seek improvements |

To act on one, select a query shape, review the **Recommendations** card, click **Create index**, then **Create**, and follow the build on the **Indexes** page.

### Required roles

| Task | Role | Permissions |
|---|---|---|
| View Query insights | Datastore Viewer (`roles/datastore.viewer`) | `datastore.insights.get` |
| Create recommended indexes | Datastore Index Admin (`roles/datastore.indexAdmin`) | `datastore.indexes.create`, `datastore.indexes.update` |

## Notes

- Real-time listeners are not included in the statistics. Data is available within minutes of query execution.
- Recommendations are generated periodically from historical data, only suggest new composite indexes (no modification or deletion) and are based on normalized query templates rather than runtime values.
- Cost evaluation uses heuristics rather than live data sampling: a recommended index might not improve performance, and every index adds write and storage overhead.
- There's no additional cost for query insights or index recommendations.
- The source also lists broader roles for creating recommended indexes (Cloud Datastore Owner and the basic Editor and Owner roles); prefer the narrowest role above.
- Source: https://docs.cloud.google.com/firestore/native/docs/query-insights (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Snippet source: https://docs.cloud.google.com/firestore/native/docs/enterprise-indexing (retrieved 2026-12-24)

## Related

- [query-explain.md](./query-explain.md)
- [enterprise-indexing.md](./enterprise-indexing.md)
- [enterprise-index-overview.md](./enterprise-index-overview.md)
