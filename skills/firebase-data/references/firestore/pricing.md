---
source: https://firebase.google.com/docs/firestore/pricing
---

# Pricing

You are charged for document reads / writes / deletes, index entries read by queries, storage (including metadata and indexes) and network bandwidth. Amounts below are as of the retrieval date; check the [official pricing page](https://cloud.google.com/firestore/pricing).

## Signature / Usage

A vector search with `limit: 5` that returns 5 documents and reads 1550 kNN index entries is billed as 5 document reads plus 16 reads for index entries:

```javascript
// Requires single-field vector index
const vectorQuery: VectorQuery = db.collection('cities').findNearest('embedding_field', FieldValue.vector([3.0, 1.0, 2.0]), {
  limit: 5,
  distanceMeasure: 'EUCLIDEAN'
});
```

## Options / Props

| Free tier | Quota |
| --- | --- |
| Stored data | 1 GiB |
| Document reads | 50,000 per day |
| Document writes | 20,000 per day |
| Document deletes | 20,000 per day |
| Outbound data transfer | 10 GiB per month |

| Traffic from within Google Cloud | Price |
| --- | --- |
| Inbound; within a region; between regions of the same multi-region | Free |
| Between US regions (per GiB) | $0.01 (first 10 GiB per month free) |
| Other inter-region traffic | Google Cloud outbound internet data transfer rates |

## Notes

- Exactly one database per project gets the free quota (the first one created; if deleted, the next one created). Quotas reset daily around midnight Pacific time. TTL deletes, PITR data, backups, restores and clones have no free usage and require billing.
- Storage and bandwidth use GiB (2^30 bytes); charges accrue daily.

### Reads

- Index entries: one read per batch of up to 1000 entries; for kNN vector search, one read per batch of up to 100 vector index entries.
- Queries with up to one range field are not charged for index entries (equality on `age` plus a range on `start_date` is free). Two range fields are charged. A field in `orderBy` counts as a range field when there is another range field, and `__name__` always counts as one, even with only an equality filter.
- Aggregation queries (`count()`, `sum()`, `avg()`) are billed by index entries read, with a minimum of one document read: 0 to 1000 entries is one read, 1500 entries is two.
- Every query costs at least one document read, even with no results. Listing collection IDs and similar requests cost one read per request.
- Offsets bill each skipped document (offset 10 returning 1 document is 11 reads). Cursors, page tokens and limits add no cost.
- Listeners: a read is charged when a result document is added, updated or removed because it changed (not when it is deleted). With offline persistence, a listener disconnected for more than 30 minutes is billed as a new query; without persistence, every reconnect is billed as a new query.

### Writes, deletes and Security Rules

- Each `set` or `update` is one write.
- `exists()`, `get()` and `getAfter()` in Security Rules bill the dependent documents read, once per document and once per request. For listeners, rule evaluation is charged when the query is issued, when results update, when the device reconnects, when rules change and when dependent documents change.

### Storage, PITR, backups

- Storage includes document IDs, field names and values (names are stored per field) and index entries; size is measured daily and averaged over the month.
- PITR storage is billed separately in GiB-months and you may be charged up to 1 day even if you disable it within a day. Backups are billed by size times the proportion of the month retained (day boundaries in America/Los_Angeles); restores by backup size in GiB.
- Query Explain: the default mode costs one read; analyze mode costs the same as running the query.
- Network bandwidth depends on response size, database location and destination; protocol overhead and requests denied by rules are not counted. Requests from outside Google Cloud and non-US inter-region traffic pay internet egress.
- Set budgets and alerts in the Google Cloud console and watch the Usage tab of the Firebase console.
- For operational cost topics, see the `gcp-databases-nosql` skill.
- Source: https://firebase.google.com/docs/firestore/pricing (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Queries](./query-data-queries.md)
- [Aggregation queries](./query-data-aggregation-queries.md)
