---
source: https://firebase.google.com/docs/sql-connect/indexing
---

# Indexes

PostgreSQL indexes from `@index`, `@unique` and `@searchable`. Primary keys and `@ref` relations get an index automatically.

## Signature / Usage

Single field:

```graphql
type Movie @table {
  id: UUID! @default(expr: "uuidV4()")
  title: String!
  genre: String @index
  releaseYear: Int @index
}
```

Composite index and a query that uses it:

```graphql
type Movie @table
  @index(fields: ["genre", "releaseYear"], order: [ASC, DESC]) {
  id: UUID! @default(expr: "uuidV4()")
  title: String!
  genre: String
  releaseYear: Int
}

# movieId is the implicit foreign key field for movie: Movie!
type Review @table
  @index(fields: ["movieId", "rating"], order: [ASC, DESC]) {
  id: UUID! @default(expr: "uuidV4()")
  movie: Movie!
  rating: Int
}
```

```graphql
query ListRecentMoviesByGenre($genre: String!, $minYear: Int!)
  @auth(level: PUBLIC) {
  movies(
    where: { genre: { eq: $genre }, releaseYear: { ge: $minYear } }
    orderBy: [{ releaseYear: DESC }]
    limit: 20
  ) {
    id
    title
    releaseYear
  }
}
```

Unique fields, a one-to-one relation and a composite constraint:

```graphql
type User @table {
  id: String! @default(expr: "auth.uid")
  username: String! @unique
  email: String @unique
}

type MovieMetadata @table {
  id: UUID! @default(expr: "uuidV4()")
  movie: Movie! @unique
  director: String
}

# Unlike table-level @index, table-level @unique accepts @ref field names.
type Review @table @unique(fields: ["movie", "user"]) {
  id: UUID! @default(expr: "uuidV4()")
  movie: Movie!
  user: User!
  rating: Int
  reviewText: String
}
```

```graphql
# Restricted to privileged callers (for example, the Admin SDK).
query GetUserByEmail($email: String!) @auth(level: NO_ACCESS) {
  user(first: { where: { email: { eq: $email } } }) {
    id
    username
  }
}
```

Array field and its query:

```graphql
type Movie @table {
  # Other Movie fields omitted.
  tags: [String] @index
}
```

```graphql
query ListMoviesByTags @auth(level: PUBLIC) {
  movies(where: { tags: { includesAll: ["sci-fi", "classic"] } }) {
    id
    title
  }
}
```

Two vector indexes on one field need names:

```graphql
type Movie @table {
  # Other Movie fields omitted.
  descriptionEmbedding: Vector @col(size: 768)
    @index(name: "movie_embed_cosine_idx", type: HNSW, vector_method: COSINE)
    @index(name: "movie_embed_l2_idx", type: HNSW, vector_method: L2)
}
```

Preview, migrate, deploy:

```bash
firebase dataconnect:sql:diff
firebase dataconnect:sql:migrate
firebase deploy --only dataconnect
```

## Options / Props

| Goal | Directive | Fields | Index type | Several fields |
| --- | --- | --- | --- | --- |
| Filter or sort | `@index` | Scalar (not `Vector`), enum, `@ref` field | `BTREE` | Yes |
| Uniqueness | `@unique` | Scalar, enum, `@ref` | Unique `BTREE` | Yes |
| Filter arrays | `@index` | `[Scalar]`, `[Enum]` | `GIN` | No |
| Vector search | `@index` | `Vector` | `HNSW` (default), `IVFFLAT` | No |
| Full-text search | `@searchable` | `String` | `GIN` | All `@searchable` fields |

| Argument | Meaning |
| --- | --- |
| `@index(name:)` | Default `TABLE_NAME_FIELD1_FIELD2_idx` |
| `@index(fields:, order:)` | Composite index; `order` needs one value for each field, `ASC` by default |
| `@index(type:, vector_method:)` | `vector_method`: `INNER_PRODUCT` (default), `COSINE`, `L2` |
| `@unique(indexName:)` | Default `TABLE_NAME_FIELD1_FIELD2_uidx` |

| Schema change | `COMPATIBLE` | `STRICT` | Effect |
| --- | --- | --- | --- |
| Add `@index` | Creates | Creates | Blocks writes during the build |
| Add `@unique` | Creates | Creates | Blocks writes; fails on duplicate rows |
| Remove `@index` | Index stays | Drops | Destructive |
| Remove `@unique` | Drops | Drops | Destructive |
| Change with the same name | Drops, then creates | Drops, then creates | No index during the rebuild, or if the creation fails |

## Notes

- Add indexes only for frequent filters, sorts and searches. Each index costs storage and slows writes.
- In a composite index, put equality fields before range and `orderBy` fields. Use GraphQL names such as `movieId`, not the `@ref` name and not `movie_id`.
- B-tree indexes do not help `contains` and `startsWith`. Use `@searchable`, or a `pg_trgm` index made in SQL.
- An array index helps `includes` and `includesAll`, not `excludes` and `excludesAll`.
- The `vector_method` of the index and the `method` of the query must be equal. Otherwise PostgreSQL scans the table.
- `IVFFLAT` builds faster on loaded rows and uses less memory. `HNSW` gives good recall on an empty table too.
- `@unique` allows several `NULL` rows and does not work on arrays. `_upsert` looks only at the primary key, not at `@unique` fields.
- `@index` does not work on `@view` types. On views, `@unique` creates no SQL index.
- Default names longer than 63 bytes are shortened. A longer custom name fails the compilation. All index names of a schema share one namespace.
- Partial, expression, covering, `BRIN` and `HASH` indexes need SQL. A `COMPATIBLE` migration keeps non-unique indexes made in SQL, a `STRICT` migration drops them. Both drop unique ones.
- For busy tables, create the index in PostgreSQL first with `CREATE INDEX CONCURRENTLY`, matching the output of `dataconnect:sql:diff`. A failed build leaves an invalid index that SQL Connect takes as present; check with `SELECT indexrelid::regclass FROM pg_index WHERE NOT indisvalid;`.
- `dataconnect:sql:migrate --non-interactive` applies a change with the same name without `--force`. Read the diff first.
- Source: https://firebase.google.com/docs/sql-connect/indexing (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Schemas](./schemas-guide.md)
- [Vector similarity search](./solutions-vector-similarity-search.md)
- [Full-text search](./solutions-full-text-search.md)
- [Deploy schemas and connectors](./manage-schemas-and-connectors.md)
