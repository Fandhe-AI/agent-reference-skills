---
source: https://firebase.google.com/docs/sql-connect/queries-guide
---

# Queries: filters and relations

Predefined queries on the generated fields. The examples use the tables `Movie`, `User`, `Review`, `Actor`, `MovieActor` and `MovieMetadata` of [Schemas](./schemas-guide.md).

## Signature / Usage

### List and filter

```graphql
query ListMoviesByGenre($genre: String!) @auth(level: PUBLIC) {
  movies(where: { genre: { eq: $genre } }) {
    id
    title
  }
}
```

### One record

By ID:

Adapted (not in the official docs): `imageUrl` is left out, because the example schema has no such field.

```graphql
query GetMovieById($id: UUID!) @auth(level: PUBLIC) {
  movie(id: $id) {
    id
    title
    genre
  }
}
```

By key scalar:

```graphql
query GetMovie($myKey: Movie_Key!) {
  movie(key: $myKey) { title }
}
```

Variables of the request:

Adapted (not in the official docs): only the `variables` object is shown.

```json
{
  "myKey": {"id": "xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx"}
}
```

### Order and page

```graphql
query Movies11to20 {
  movies(orderBy: [{ rating: DESC }], limit: 10, offset: 10) {
    # graphql: list the fields from the results to return
    title
  }
}
```

### Several lookups with aliases

Adapted (not in the official docs): uses the `Review` fields of the example schema, selects fields, and reverses the order instead of using `last`.

```graphql
query ReviewRatingSpread($movieId: UUID!) {
  highest: review(
    first: {
      where: {movieId: {eq: $movieId}},
      orderBy: [{rating: DESC}]
    }
  ) { rating }
  lowest: review(
    first: {
      where: {movieId: {eq: $movieId}},
      orderBy: [{rating: ASC}]
    }
  ) { rating }
}
```

### Filters

```graphql
query ListMoviesWithoutDescription {
  movies(where: { description: { isNull: true }}) {
    id
    title
  }
}
```

```graphql
query ListMoviesByRating($minRating: Int!, $maxRating: Int!) {
  movies(where: { rating: { ge: $minRating, lt: $maxRating }}) {
    id
    title
  }
}
```

```graphql
query ListMoviesByTag($tag: String!) {
  movies(where: { tags: { includes: $tag }}) {
    # graphql: list the fields from the results to return
    id
    title
  }
}
```

```graphql
query ListMoviesByGenreAndGenre($minRating: Int!, $genre: String) {
  movies(
    where: { _or: [{ rating: { ge: $minRating } }, { genre: { eq: $genre } }] }
  ) {
    # graphql: list the fields from the results to return
    title
  }
}
```

Text:

Adapted (not in the official docs): the `{...}` placeholders are replaced with `{ title }`, and the unused `$regex` variable is used.

```graphql
query MoviesTitleSearch($prefix: String, $suffix: String, $contained: String, $regex: String) {
  prefixed: movies(where: {title: {startsWith: $prefix}}) { title }
  suffixed: movies(where: {title: {endsWith: $suffix}}) { title }
  contained: movies(where: {title: {contains: $contained}}) { title }
  matched: movies(where: {title: {pattern: {regex: $regex}}}) { title }
}
```

### Relations

Rows that point to this record (`_on_`):

Adapted (not in the official docs): the movie field is `title`, as in the schema.

```graphql
query MyReviews @auth(level: USER) {
  user(key: {id_expr: "auth.uid"}) {
    reviews: reviews_on_user {
      movie { title }
      rating
    }
  }
}
```

One-to-one:

Adapted (not in the official docs): the generated name of a one-to-one relation is singular.

```graphql
query GetMovieMetadata($id: UUID!) @auth(level: PUBLIC) {
  movie(id: $id) {
    movieMetadata_on_movie {
      director
    }
  }
}
```

Through a join table (`_via_`):

```graphql
query GetMovieCast($movieId: UUID!, $actorId: UUID!) @auth(level: PUBLIC) {
  movie(id: $movieId) {
    mainActors: actors_via_MovieActor(where: { role: { eq: "main" } }) {
      name
    }
    supportingActors: actors_via_MovieActor(
      where: { role: { eq: "supporting" } }
    ) {
      name
    }
  }
  actor(id: $actorId) {
    mainRoles: movies_via_MovieActor(where: { role: { eq: "main" } }) {
      title
    }
    supportingRoles: movies_via_MovieActor(
      where: { role: { eq: "supporting" } }
    ) {
      title
    }
  }
}
```

## Options / Props

| Argument of a list field | Meaning |
| --- | --- |
| `where` | Filter |
| `orderBy` | List of `{ field: ASC }` or `{ field: DESC }` |
| `limit`, `offset` | Page; `limit` defaults to 100 |
| `distinct`, `having` | See the aggregation page |

| Filter | Operators |
| --- | --- |
| All fields except lists | `eq`, `ne`, `in`, `nin`, `isNull` |
| Numbers, dates, strings | `gt`, `ge`, `lt`, `le` |
| `String` | `contains`, `startsWith`, `endsWith`, `pattern: { like \| regex, ignoreCase }` |
| Lists | `includes`, `excludes`, `includesAll`, `excludesAll` |
| Server values | `eq_expr`, `lt_expr`, ... for example `{eq_expr: "auth.uid"}` |
| Relative dates and times | `gt_date`, `ge_time`, ... for example `{ge_time: {now: true, sub: {days: 7}}}` |
| Logic | `_and`, `_or`, `_not` |

| Single record argument | Meaning |
| --- | --- |
| `id`, `key` | Primary key |
| `first: { where, orderBy }` | First match |

## Notes

- **A query without `@auth` is `NO_ACCESS`.** Several examples have none, as in the official docs: only the Admin SDK and the console can run them. Choose a level before clients use them.
- The tag filter needs a `tags: [String]` field on `Movie`.
- A lookup of a missing record returns `null`, not an error. Use `@check` to reject it.
- A list returns at most 100 rows if you give no `limit`. Page through longer lists.
- Corrected: the official pages filter `actors_on_movies(where: { movie: { key: { eq: $myKey } } })`. The generated filter types have no `key`, and the relation field is not named like this. Use the `_via_` field, or `movieActors(where: { movieId: { eq: $id } })`.
- Corrected: the official example with `last:` is not in the query reference, which lists only `id`, `key` and `first`. It also filters by `genre` and sorts by `popularity`, which the `Review` table does not have.
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/query (arguments and default limit, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/input_object (filter operators, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/object (relation names, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/queries-guide (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Aggregation and enums](./queries-guide-2.md)
- [Schemas](./schemas-guide.md)
- [Authorization and security](./authorization-and-security.md)
