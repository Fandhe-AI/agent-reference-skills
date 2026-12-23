---
source: https://firebase.google.com/docs/sql-connect/schemas-guide
---

# Schemas

GraphQL types with `@table` become PostgreSQL tables. Relations, keys and defaults are declared with directives.

## Signature / Usage

### Tables

```graphql
# Movies
type Movie @table(name: "movie", key: "id") {
  id: UUID! @col(name: "movie_id") @default(expr: "uuidV4()")
  title: String!
  releaseYear: Int
  genre: String @col(dataType: "varchar(20)")
  rating: Int
  description: String
}
```

```graphql
# Users
# Suppose a user can leave reviews for movies
type User @table {
  id: String! @default(expr: "auth.uid")
  username: String! @col(dataType: "varchar(50)")
}
```

### One-to-many: reviews

Snippet taken from https://firebase.google.com/docs/sql-connect/queries-guide

```graphql
type Review @table(name: "Reviews", key: ["movie", "user"]) {
  user: User!
  movie: Movie!
  rating: Int
  reviewText: String
  reviewDate: Date! @default(expr: "request.time")
}
```

This generates `review`, `reviews`, `reviews_on_movie` and `reviews_on_user`.

### Many-to-many: a join table

```graphql
# Actors
# Suppose an actor can participate in multiple movies and movies can have multiple actors
# Movie - Actors (or vice versa) is a many to many relationship
type Actor @table {
  id: UUID! @default(expr: "uuidV4()")
  name: String! @col(dataType: "varchar(30)")
}
```

```graphql
# Join table for many-to-many relationship for movies and actors
# The 'key' param signifies the primary keys of this table
# In this case, the keys are [movieId, actorId], the foreign key fields of the reference fields [movie, actor]
type MovieActor @table(key: ["movie", "actor"]) {
  movie: Movie!
  # movieId: UUID! <- implicitly added foreign key field
  actor: Actor!
  # actorId: UUID! <- implicitly added foreign key field
  role: String! # "main" or "supporting"
  # optional other fields
}
```

### One-to-one: @unique

```graphql
# Movie Metadata
# Movie - MovieMetadata is a one-to-one relationship
type MovieMetadata @table {
  # @unique ensures that each Movie only has one MovieMetadata.
  movie: Movie! @unique
  # Since it references to another table type, it adds a foreign key constraint.
  #  movie: Movie! @unique @ref(fields: "movieId", references: "id")
  #  movieId: UUID! <- implicitly added foreign key field
  director: String
}
```

### Enums

```graphql
enum AspectRatio {
   ACADEMY
   WIDESCREEN
   ANAMORPHIC
   IMAX
   "No information available on aspect ratio"
   UNAVAILABLE
}

type Movie
  @table {
  title: String! 
  genre: String
  description: String
  originalAspectRatio: AspectRatio! @default(value: WIDESCREEN)
  otherAspectRatios: [AspectRatio!]
  tags: [String]
  rating: Float
  imageUrl: String!
  releaseYear: Int
}
```

### Views

A read-only type on top of a `SELECT` statement:

Snippet taken from https://firebase.google.com/docs/reference/sql-connect/gql/directive

```graphql
type Restaurant @table {
  name: String!
}
type Review @table {
  restaurant: Restaurant!
  rating: Int!
}
type RestaurantStats @view(sql: """
  SELECT
    restaurant_id,
    COUNT(*) AS review_count,
    AVG(rating) AS average_rating
  FROM review
  GROUP BY restaurant_id
""") {
  restaurant: Restaurant @unique
  reviewCount: Int
  averageRating: Float
}
```

## Options / Props

| Directive | Purpose |
| --- | --- |
| `@table(name, singular, plural, key)` | Table, generated names and primary key. Without a key, `id: UUID! @default(expr: "uuidV4()")` is added |
| `@col(name, dataType, size)` | Column name, SQL type, vector length |
| `@default(value \| expr \| sql)` | Value on insert |
| `@ref(fields, references, constraintName)` | Foreign key; usually inferred |
| `@unique`, `@index` | Unique constraint, index |
| `@searchable` | Full-text search |
| `@view(name \| sql)` | SQL view |

| Generated from the schema | Names |
| --- | --- |
| Read | `movie`, `movies`, `movies_search` |
| Write | `movie_insert`, `movie_insertMany`, `movie_upsert`, `movie_upsertMany`, `movie_update`, `movie_updateMany`, `movie_delete`, `movie_deleteMany` |
| Relations | `reviews_on_movie` (many), `movieMetadata_on_movie` (one), `actors_via_MovieActor` (many-to-many) |
| Key scalar | `Movie_Key`, an object with the primary key fields |

| Type | Default PostgreSQL type | Other `dataType` values |
| --- | --- | --- |
| `String` | `text` | `bit(n)`, `varbit(n)`, `char(n)`, `varchar(n)` |
| `Int` | `int` | `int2` (`smallint`, `smallserial`), `int4` (`serial`) |
| `Int64` | `bigint` | `int8` (`bigserial`), `numeric` |
| `Float` | `float8` | `float4`, `numeric` |
| `Boolean`, `UUID`, `Date` | `boolean`, `uuid`, `date` | None listed |
| `Timestamp` | `timestamptz` | None listed |
| `Any` | `jsonb` | `json` |
| Enum, `Vector` | `enum`, `vector` | None listed |
| List | One-dimensional array; no nested arrays | None listed |

## Notes

- The tables from `Movie` to `MovieMetadata` form one schema, which the query and mutation pages use. The enum and view examples define `Movie` and `Review` again. They are separate schemas, because a type name can exist only once.
- Declare a relation on one side only. The other side is generated.
- A required reference (`movie: Movie!`) deletes the child rows with the parent. An optional one is set to `null`.
- Do not use `_` in field, type or enum names. Generated names use it.
- Only adding an enum value at the end is backward compatible. Comparisons such as `lt` follow the declared order.
- All fields of a view must be nullable, and SQL Connect does not check the SQL. Test every view.
- Omitted: the equivalent SQL listing of the official page. It uses `#` comments and misses commas, so PostgreSQL rejects it.
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/directive (directives, relations, delete behavior, views, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/mutation (generated mutation names, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/schemas-guide (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Queries](./queries-guide-1.md)
- [Mutations](./mutations-guide.md)
- [Deploy schemas and connectors](./manage-schemas-and-connectors.md)
