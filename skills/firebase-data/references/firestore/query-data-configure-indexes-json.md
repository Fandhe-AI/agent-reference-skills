---
source: https://firebase.google.com/docs/firestore/query-data/configure-indexes-json
---

# Index configuration file

Define composite, vector and single-field index settings in `firestore.indexes.json` and deploy with the Firebase CLI.

## Signature / Usage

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

Deploy with `firebase deploy --only firestore:indexes`; export with `firebase firestore:indexes` (add `--database=DATABASE_ID` for other databases).

Enable a TTL policy and disable indexing on the field:

```json
{
  "fieldOverrides": [
    {
      "collectionGroup": "posts",
      "fieldPath": "ttlField",
      "ttl": true,
      "indexes": []
    }
  ]
}
```

Enable TTL and keep the default indexing:

```json
{
  "fieldOverrides": [
    {
      "collectionGroup": "yourCollectionGroup",
      "fieldPath": "yourFieldPath",
      "ttl": true,
      "indexes": [
        { "order": "ASCENDING", "queryScope": "COLLECTION" },
        { "order": "DESCENDING", "queryScope": "COLLECTION" },
        { "arrayConfig": "CONTAINS", "queryScope": "COLLECTION" }
      ]
    }
  ]
}
```

## Options / Props

| `indexes[]` property | Required | Values |
| --- | --- | --- |
| `collectionGroup` | yes | Collection ID |
| `queryScope` | yes | `COLLECTION`, `COLLECTION_GROUP` |
| `apiScope` | no | `ANY_API` (default, only value) |
| `density` | no | `SPARSE_ALL` (only value) |
| `fields[].fieldPath` | yes | Field path |
| `fields[].order` / `arrayConfig` / `vectorConfig` | one of | `ASCENDING` or `DESCENDING` / `CONTAINS` / `{ "dimension": n, "flat": {} }` |

| `fieldOverrides[]` property | Required | Values |
| --- | --- | --- |
| `collectionGroup`, `fieldPath` | yes | Target field |
| `ttl` | no | Set a TTL policy on the field |
| `indexes[]` | yes | Each with `queryScope` and `order` or `arrayConfig`; an empty array disables indexing |

## Notes

- A field object can carry only one of `order`, `arrayConfig` and `vectorConfig`.
- Some properties are edition specific (this is the Standard edition schema).
- If you edit indexes in the console, update the local file too.
- `firebase deploy --only firestore:indexes` compares the project with the file. It asks whether to delete indexes and field overrides that are not in the file, keeps them with `--non-interactive`, and deletes them without a question with `--force`. Export the current ones with `firebase firestore:indexes` first.
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/src/firestore/api.ts (deletion of indexes, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/firestore/query-data/configure-indexes-json (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Indexes](./query-data-index-overview.md)
- [Vector search](./vector-search.md)
