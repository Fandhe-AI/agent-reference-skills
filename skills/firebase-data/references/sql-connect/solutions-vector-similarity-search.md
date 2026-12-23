---
source: https://firebase.google.com/docs/sql-connect/solutions-vector-similarity-search
---

# Vector similarity search

A `Vector` field stores embeddings with `pgvector`. SQL Connect can create them with Vertex AI and find the nearest rows.

## Signature / Usage

### Schema

Adapted (not in the official docs): the damaged `id` line and the `// ...` placeholder are fixed.

```graphql
type Movie @table {
  id: UUID! @col(name: "movie_id") @default(expr: "uuidV4()")
  title: String!
  description: String
  descriptionEmbedding: Vector! @col(size: 768)
}
```

### Store an embedding

```graphql
mutation createMovie($title: String!, $description: String!) {
  movie_insert(data: {
    title: $title,
    description: $description,
    descriptionEmbedding_embed: {model: "text-embedding-005", text: $description}
  })
}
```

Adapted (not in the official docs): the ID has the type of the schema.

```graphql
mutation updateDescription($id: UUID!, $description: String!) {
  movie_update(id: $id, data: {
    description: $description,
    descriptionEmbedding_embed: {model: "text-embedding-005", text: $description}
  })
}
```

### Search

Adapted (not in the official docs): the filter uses the `description` field, `method` is set to match the name of the query, and signed-in users only may run it.

```graphql
query searchMovieDescriptionUsingL2Similarity ($query: String!) @auth(level: USER) {
    movies_descriptionEmbedding_similarity(
      compare_embed: {model: "text-embedding-005", text: $query},
      method: L2,
      within: 2,
      where: {description: {ne: "No info available for this movie."}}, limit: 5)
      {
        id
        title
        description
        _metadata {
          distance
        }
      }
  }
```

From the app:

Adapted (not in the official docs): the import uses the generated package name, and the function name is spelled like the operation (`L2Similarity`).

```js
import { searchMovieDescriptionUsingL2Similarity } from '@dataconnect/generated';

const response = await searchMovieDescriptionUsingL2Similarity({ query });

// Use the response
```

### Your own embeddings

Adapted (not in the official docs): the filter uses the `description` field.

```graphql
query searchMovieDescriptionUsingL2Similarity($compare: Vector!, $within: Float, $excludesContent: String, $limit: Int) @auth(level: PUBLIC) {
    movies_descriptionEmbedding_similarity(
      compare: $compare,
      method: L2,
      within: $within,
      where: {description: {ne: $excludesContent}}, limit: $limit)
      {
        id
        title
        description
      }
  }
```

### Deploy

```bash
firebase deploy --only dataconnect
```

## Options / Props

| Argument of `<plural>_<field>_similarity` | Meaning |
| --- | --- |
| `compare_embed: { model, text }` | Creates the embedding of the search text |
| `compare` | Existing vector |
| `method` | `INNER_PRODUCT` (default), `COSINE`, `L2` |
| `within` | Largest distance |
| `where`, `limit`, `offset` | Filter and page; `limit` defaults to 100 |

| Item | Value |
| --- | --- |
| `@col(size:)` | Required for `Vector`; 768 for the Vertex AI models |
| `_metadata.distance` | Distance of a result, to tune `within` |
| Index types | `HNSW` (default), `IVFFLAT` |

## Notes

- Every `_embed` call is billed by Vertex AI, also from the emulator. With `PUBLIC`, anyone can cause cost, so require sign-in and App Check, and set a budget alert.
- Use the same model for stored and search embeddings. Vectors of different models cannot be compared.
- Distances differ between methods. Tune `within` again after a change of `method`.
- Generated SDKs cannot return a `Vector` field.
- Vertex AI is not available for all locations; see [Services and databases](./manage-services-and-databases.md).
- Deployment enables the extension on Cloud SQL. For a local PostgreSQL server, install `pgvector` and run `CREATE EXTENSION vector`.
- `createMovie` and `updateDescription` have no `@auth`, so only the Admin SDK can run them.
- Check the generated file for the exact spelling of the function; it follows the name of the operation.
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/query (arguments and defaults, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/directive (`@col` and `@index`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/solutions-vector-similarity-search (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Full-text search](./solutions-full-text-search.md)
- [Local emulator](./data-connect-emulator-suite.md)
- [Pricing](./pricing.md)
