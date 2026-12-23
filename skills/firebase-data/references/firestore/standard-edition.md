---
source: https://firebase.google.com/docs/firestore/standard-edition
---

# Standard edition

Core operations over a hierarchical document model, with real-time listeners, offline persistence, single and multi-region configurations and serverless scaling.

## Signature / Usage

Every query needs an index. Composite indexes are defined manually, for example:

Snippet taken from https://firebase.google.com/docs/firestore/query-data/configure-indexes-json

```json
{
  "indexes": [
    {
      "collectionGroup": "posts",
      "queryScope": "COLLECTION",
      "fields": [
        {
          "fieldPath": "author",
          "arrayConfig": "CONTAINS"
        },
        {
          "fieldPath": "timestamp",
          "order": "DESCENDING"
        }
      ]
    },
    {
      "collectionGroup": "coffee-beans",
      "queryScope": "COLLECTION",
      "fields": [
        {
          "fieldPath": "embedding_field",
          "vectorConfig": {
            "dimension": 256,
            "flat": {}
          }
        }
      ]
    }
  ],
  "fieldOverrides": [

    {
      "collectionGroup": "posts",
      "fieldPath": "myBigMapField",
      "indexes": []
    }

  ]
}
```

## Options / Props

| Billed item (`us-central1`) | Price |
| --- | --- |
| Reads | $0.03 per 100k |
| Writes | $0.09 per 100k |
| Deletes | $0.01 per 100k |
| Daily free quota | 50,000 reads, 20,000 writes, 20,000 deletes |

## Notes

- A query without a suitable index fails instead of scanning. Single-field indexes are created automatically; client SDK errors link to the missing composite index.
- Query performance scales with the result size, not the data size.
- Real-time listeners are billed one read per document added or updated in the result set.
- Index writes are included in the document write (index storage is charged). Aggregation and vector queries charge for index entries read.
- Prices were read on 2026-12-23 and vary by location: see the [pricing page](https://cloud.google.com/firestore/pricing) and [Pricing](./pricing.md).
- Source: https://firebase.google.com/docs/firestore/standard-edition (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Indexes](./query-data-index-overview.md)
- [Pricing](./pricing.md)
