---
source: https://firebase.google.com/docs/sql-connect/solutions-full-text-search
---

# Full-text search

`@searchable` adds a PostgreSQL full-text index. The generated `<plural>_search` field queries it.

## Signature / Usage

```graphql
type Movie
  @table {

  # The fields you want to search over
  title: String! @searchable
  genre: String @searchable
  description: String @searchable
  tags: [String]

  # Some other fields that we won't search over
  rating: Float
  imageUrl: String!
  releaseYear: Int
}
```

```graphql
query SearchMovies($query: String) @auth(level: PUBLIC) {
  movies_search(query: $query) {
    id
    title
    imageUrl
    releaseYear
    genre
    rating
    tags
    description
  }
}
```

### Format and relevance

Adapted (not in the official docs): combines three official examples and replaces the `...` placeholders.

```graphql
query SearchMovies($query: String) @auth(level: PUBLIC) {
  movies_search(query: $query, queryFormat: PHRASE, relevanceThreshold: 0.05) {
    id
    title
    _metadata {
      relevance
    }
  }
}
```

### Another language

Adapted (not in the official docs): the `...` placeholder is removed.

```graphql
type Movie
  @table {
  title: String! @searchable(language: "french")
}
```

Languages of your database:

```sql
SELECT cfgname FROM pg_ts_config;
```

## Options / Props

| Argument | Meaning |
| --- | --- |
| `query` | Search text |
| `queryFormat` | See below |
| `relevanceThreshold` | Leaves out results below this value |
| `where`, `orderBy`, `limit`, `offset`, `distinct` | As in list fields. Default order: relevance, descending |

| `queryFormat` | Behavior |
| --- | --- |
| `QUERY` (default) | Like a web search: quotes, `AND`, `OR` |
| `PLAIN` | All words, in any place |
| `PHRASE` | The exact phrase |
| `ADVANCED` | All `tsquery` operators |

| Need | Use |
| --- | --- |
| Words in several columns, with word forms | Full-text search |
| Similar meaning | Vector search; one column, needs Vertex AI |
| Exact text or a pattern, short texts | `contains`, `pattern`; no index needed |

## Notes

- All searched columns of a table must have the same language. The default is `english`.
- To choose a threshold, run typical searches and look at `_metadata.relevance`.
- The index and a generated column need memory and storage.
- Corrected: the official page names the order argument `order`. The reference has `orderBy`.
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/query (arguments, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/enum (`Search_QueryFormat`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/solutions-full-text-search (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Vector similarity search](./solutions-vector-similarity-search.md)
- [Queries](./queries-guide-1.md)
- [Schemas](./schemas-guide.md)
