---
source: https://firebase.google.com/docs/sql-connect/mutations-guide
---

# Mutations

Insert, upsert, update and delete, alone or as steps of one transaction.

## Signature / Usage

### Insert

```graphql
mutation SignUp($username: String!) @auth(level: USER) {
  user_insert(data: {
    id_expr: "auth.uid"
    username: $username
  })
}
```

```graphql
# Create a movie based on user input
mutation CreateMovie($title: String!, $releaseYear: Int!, $genre: String!, $rating: Int!) {
  movie_insert(data: {
    title: $title
    releaseYear: $releaseYear
    genre: $genre
    rating: $rating
  })
}
```

### Upsert

Adapted (not in the official docs): the duplicate `genre` is removed, and the primary key is a variable.

```graphql
mutation UpsertMovie($id: UUID!, $title: String!) {
  movie_upsert(data: {
    id: $id
    title: $title
    releaseYear: 2009
    genre: "Mystery/Thriller"
    rating: 5
  })
}
```

### Update

```graphql
mutation UpdateMovie(
  $id: UUID!,
  $genre: String!,
  $rating: Int!,
  $description: String!
) {
  movie_update(id: $id,
    data: {
      genre: $genre
      rating: $rating
      description: $description
    })
}
```

Change the existing value of many rows:

Adapted (not in the official docs): combines the `updateMany` and the `inc` examples, so that the ratings really increase.

```graphql
# Multiple updates (increase all ratings of a genre)
mutation IncreaseRatingForGenre($genre: String!, $ratingIncrement: Int!) {
  movie_updateMany(
    where: { genre: { eq: $genre } },
    data: {
      rating_update: {
        inc: $ratingIncrement
      }
    })
}
```

### Delete

```graphql
# Delete by key
mutation DeleteMovie($id: UUID!) {
  movie_delete(id: $id)
}
```

```graphql
# Multiple deletes
mutation DeleteUnpopularMovies($minRating: Int!) {
  movie_deleteMany(where: { rating: { le: $minRating } })
}
```

Fail if there is nothing to delete:

```graphql
# Delete by key, error if not found
mutation MustDeleteMovie($id: UUID!) @transaction {
  movie_delete(id: $id) @check(expr: "this != null", message: "Movie not found, therefore nothing is deleted")
}
```

### Rows of the current user

```graphql
# Add a movie to the user's favorites list
mutation AddFavoritedMovie($movieId: UUID!) @auth(level: USER) {
  favorite_movie_upsert(data: { userId_expr: "auth.uid", movieId: $movieId })
}

# Remove a movie from the user's favorites list
mutation DeleteFavoritedMovie($movieId: UUID!) @auth(level: USER) {
  favorite_movie_delete(key: { userId_expr: "auth.uid", movieId: $movieId })
}
```

### Use the result of an earlier step

```graphql
mutation CreateTodoListWithFirstItem(
  $listName: String!,
  $itemContent: String!
) @transaction {
  # Sub-step 1:
  todoList_insert(data: {
    id_expr: "uuidV4()", # <-- auto-generated. Or a column-level @default on `type TodoList` will also work
    name: $listName,
  })
  # Sub-step 2:
  todo_insert(data: {
    listId_expr: "response.todoList_insert.id" # <-- Grab the newly generated ID from the partial response so far.
    content: $itemContent,
  })
}
```

### Look up, check, then write

Adapted (not in the official docs): the filter uses `{ eq: ... }`, and the ID is read from `response.query`.

```graphql
mutation CreateTodoInNamedList(
  $listName: String!,
  $itemContent: String!
) @transaction {
  # Sub-step 1: Look up List.id by its name
  query
  @check(expr: "response.query.todoLists.size() > 0", message: "No such TodoList with the name!")
  @check(expr: "response.query.todoLists.size() < 2", message: "Ambiguous listName!") {
    todoLists(where: { name: { eq: $listName } }) {
      id
    }
  }
  # Sub-step 2:
  todo_insert(data: {
    listId_expr: "response.query.todoLists[0].id" # <-- Now we have the parent list ID to insert to
    content: $itemContent,
  })
}
```

## Options / Props

| Field | Arguments | Returns |
| --- | --- | --- |
| `<type>_insert`, `_upsert` | `data` | Key |
| `<type>_insertMany`, `_upsertMany` | `data` list | List of keys |
| `<type>_update` | `id`, `key` or `first`, and `data` | Key, or `null` if not found |
| `<type>_delete` | `id`, `key` or `first` | Key, or `null` if not found |
| `<type>_updateMany` | `where` or `all: true`, and `data` | Number of rows |
| `<type>_deleteMany` | `where`, or `all: true` | Number of rows |

| `data` field | Meaning |
| --- | --- |
| `<field>` | Value |
| `<field>_expr` | Server value: `auth.uid`, `request.time`, `uuidV4()`, `response...` |
| `<field>_update: { inc \| dec }` | `Int`, `Int64`, `Float`, `Date`, `Timestamp`; `null` counts as 0 or as now |
| `<field>_update: { append \| prepend \| add \| remove }` | Lists; `add` skips existing values |

| | Error in a step | Failed `@check` |
| --- | --- | --- |
| With `@transaction` | Everything is rolled back | Everything is rolled back |
| Without | Later steps still run | Stops; earlier steps stay |

## Notes

- **A mutation without `@auth` is `NO_ACCESS`.** The movie and to-do examples have none, as in the official docs. Before clients use them, add a level, and an ownership filter or `@check` as in [Authorization and security](./authorization-and-security.md). `USER` alone lets every user change every row.
- The movie and user examples use the tables of [Schemas](./schemas-guide.md). The to-do examples assume the tables `TodoList` (`id`, `name`) and `Todo` (`content`, and a reference named `list`).
- An insert, update or delete returns the key as one value. It takes no selection such as `{ key }`.
- An update or delete that matches nothing is not an error, and it does not roll back a transaction.
- An upsert finds the row by its primary key. If `data` has no key and the table generates one, each call inserts a new row. For a one-to-one table, make the reference the key: `@table(key: "movie")`.
- `favorite_movie_upsert` needs a table with `singular: "favorite_movie"` and `key: ["user", "movie"]`. By default, a type `FavoriteMovie` gives `favoriteMovie_upsert`.
- Corrected: the official text shows `movie_delete(...) { key }`. The field returns the key as one value, so the selection is left out.
- Corrected: the official to-do example reads `response.todoLists[0].id`. The list is inside the `query` step, so the path is `response.query.todoLists[0].id`.
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/mutation (arguments and return types, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/directive (`@transaction`, `@table`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/cel-reference (path of `response.query`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/mutations-guide (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Authorization and security](./authorization-and-security.md)
- [Seed and bulk data](./data-seeding-bulk-operations.md)
- [Expressions (CEL)](./cel-reference.md)
