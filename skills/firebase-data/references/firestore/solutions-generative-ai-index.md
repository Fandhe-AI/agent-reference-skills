---
source: https://firebase.google.com/docs/firestore/solutions/generative-ai-index
---

# Generative AI with Firestore

Firestore supports vector search so you can store embeddings next to your data instead of copying them to a separate vector database.

## Signature / Usage

Store an embedding (Node.js):

```javascript
const db = new Firestore();
let collectionRef = db.collection("beans");
await collectionRef.add({
  name: "Kahawa coffee beans",
  type: "arabica",
  description: "Information about the Kahawa coffee beans.",
  embedding_field: FieldValue.vector([0.1, 0.3, ..., 0.2]), // a vector with 768 dimensions
});
```

## Options / Props

| Step / feature | Summary |
| --- | --- |
| Generate embeddings | Use a service such as the text-embeddings API |
| Create a vector index | Firestore KNN vector index; during the preview release it is created with the `gcloud` tool |
| Vector search | Pass the query embedding and a distance function |
| LangChain | Firestore as vector store, document loader or chat history |
| Genkit | Open source framework for AI apps using Firestore |

## Notes

- The official text names the search call `find_nearest` (the Python name); in Node.js it is `findNearest` (see [pricing](./pricing.md)).
- The embedding in the snippet is elided with `...`.
- Source: https://firebase.google.com/docs/firestore/solutions/generative-ai-index (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Indexes](./query-data-index-overview.md)
