---
source: https://firebase.google.com/docs/firestore/vector-search
---

# Vector search

K-nearest-neighbor (KNN) search over embeddings stored in documents. Firestore does not generate embeddings; use a service such as Agent Platform.

## Signature / Usage

Store a vector (Node.js server library):

```js
import {
  Firestore,
  FieldValue,
} from "@google-cloud/firestore";

const db = new Firestore();
const coll = db.collection('coffee-beans');
await coll.add({
  name: "Kahawa coffee beans",
  description: "Information about the Kahawa coffee beans.",
  embedding_field: FieldValue.vector([1.0 , 2.0, 3.0])
});
```

Compute embeddings in a Cloud Function:

Adapted (not in the official docs): a deleted document is skipped and `calculateEmbedding` is awaited.

```ts
/**
 * A vector embedding will be computed from the
 * value of the `content` field. The vector value
 * will be stored in the `embedding` field. The
 * field names `content` and `embedding` are arbitrary
 * field names chosen for this example.
 */
async function storeEmbedding(event: FirestoreEvent<any>): Promise<void> {
  if (!event.data.after.exists) {
    return;
  }

  // Get the previous value of the document's `content` field.
  const previousDocumentSnapshot = event.data.before as QueryDocumentSnapshot;
  const previousContent = previousDocumentSnapshot.get("content");

  // Get the current value of the document's `content` field.
  const currentDocumentSnapshot = event.data.after as QueryDocumentSnapshot;
  const currentContent = currentDocumentSnapshot.get("content");

  // Don't update the embedding if the content field did not change
  if (previousContent === currentContent) {
    return;
  }

  // Call a function to calculate the embedding for the value
  // of the `content` field.
  const embeddingVector = await calculateEmbedding(currentContent);

  // Update the `embedding` field on the document.
  await currentDocumentSnapshot.ref.update({
    embedding: embeddingVector,
  });
}
```

Create a vector index (`gcloud`):

```bash
gcloud firestore indexes composite create \
--collection-group=collection-group \
--query-scope=COLLECTION \
--field-config field-path=vector-field,vector-config='vector-configuration' \
--database=database-id
```

With a `color` field for pre-filtering:

```bash
gcloud firestore indexes composite create \
--collection-group=collection-group \
--query-scope=COLLECTION \
--field-config=order=ASCENDING,field-path="color" \
--field-config field-path=vector-field,vector-config='{"dimension":"1024", "flat": "{}"}' \
--database=database-id
```

Query, then pre-filter:

```ts
import {
  Firestore,
  FieldValue,
  VectorQuery,
  VectorQuerySnapshot,
} from "@google-cloud/firestore";

// Requires a single-field vector index
const vectorQuery: VectorQuery = coll.findNearest({
  vectorField: 'embedding_field',
  queryVector: [3.0, 1.0, 2.0],
  limit: 10,
  distanceMeasure: 'EUCLIDEAN'
});

const vectorQuerySnapshot: VectorQuerySnapshot = await vectorQuery.get();
```

```ts
// Similarity search with pre-filter
// Requires composite vector index
const preFilteredVectorQuery: VectorQuery = coll
    .where("color", "==", "red")
    .findNearest({
      vectorField: "embedding_field",
      queryVector: [3.0, 1.0, 2.0],
      limit: 5,
      distanceMeasure: "EUCLIDEAN",
    });

const vectorQueryResults = await preFilteredVectorQuery.get();
```

Return the distance, or apply a threshold:

```ts
const vectorQuery: VectorQuery = coll.findNearest(
    {
      vectorField: 'embedding_field',
      queryVector: [3.0, 1.0, 2.0],
      limit: 10,
      distanceMeasure: 'EUCLIDEAN',
      distanceResultField: 'vector_distance'
    });

const snapshot: VectorQuerySnapshot = await vectorQuery.get();

snapshot.forEach((doc) => {
  console.log(doc.id, ' Distance: ', doc.get('vector_distance'));
});
```

```ts
const vectorQuery: VectorQuery = coll.findNearest({
  vectorField: 'embedding_field',
  queryVector: [3.0, 1.0, 2.0],
  limit: 10,
  distanceMeasure: 'EUCLIDEAN',
  distanceThreshold: 4.5
});

const snapshot: VectorQuerySnapshot = await vectorQuery.get();

snapshot.forEach((doc) => {
  console.log(doc.id);
});
```

Field mask (include the distance field):

```ts
const vectorQuery: VectorQuery = coll
    .select('name', 'description', 'vector_distance')
    .findNearest({
      vectorField: 'embedding_field',
      queryVector: [3.0, 1.0, 2.0],
      limit: 10,
      distanceMeasure: 'EUCLIDEAN',
      distanceResultField: 'vector_distance'
    });
```

Manage indexes:

```bash
gcloud firestore indexes composite list --database=database-id
```

```bash
gcloud firestore indexes composite delete index-id --database=database-id
```

## Options / Props

| `findNearest` option | Description |
| --- | --- |
| `vectorField` | Field holding the embedding |
| `queryVector` | Query vector |
| `limit` | Number of neighbors |
| `distanceMeasure` | `EUCLIDEAN`, `COSINE` or `DOT_PRODUCT` |
| `distanceResultField` | Output field for the distance |
| `distanceThreshold` | At most for `EUCLIDEAN` / `COSINE`, at least for `DOT_PRODUCT` |

| Measure | When to use |
| --- | --- |
| `DOT_PRODUCT` | Unit-normalized vectors; usually the most efficient |
| `COSINE` | When normalization is unknown; ranges 0 to 2, near 0 is similar |
| `EUCLIDEAN` | Try alongside `COSINE` for non-normalized data |

## Notes

- Limits: up to 2048 dimensions; up to 1000 documents per query (Standard edition); no real-time snapshot listeners.
- Only Python, Node.js, Go and Java server client libraries support vector search, not the web SDK.
- The index type is `flat`. A vector index must exist first; a missing one produces an error suggesting a `gcloud` command. Indexes can also be managed with the Firebase CLI ([index file](./query-data-configure-indexes-json.md)).
- Pre-filters can use `and` / `or` composite filters with a composite vector index.
- Use the distance measure your model was trained with when known.
- The options-object form of `findNearest` is used here; the positional form `findNearest(field, vector, options)` is marked deprecated in the `@google-cloud/firestore` type definitions.
- Adapted: the official function does not await `calculateEmbedding` and reads `after` data for deleted documents.
- The Cloud Function example writes to `embedding`, while the other examples use `embedding_field`. The official page calls the names arbitrary. Use one name for the stored field, the vector index and `vectorField`, or the query does not find the stored vectors.
- `calculateEmbedding` is your own function; store the value as a vector (`FieldValue.vector`) so it can be searched.
- Source: https://firebase.google.com/docs/firestore/vector-search (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Generative AI](./solutions-generative-ai-index.md)
- [Cloud Functions triggers](./extend-with-functions-2nd-gen.md)
