---
source: https://firebase.google.com/docs/sql-connect/quickstart
---

# SQL Connect: movie reviews

Schema, a public query, a mutation for the current user, and the calls from the app.

Adapted (not in the official docs): the quickstart schema and operations with the `User` table of the schema guide, IDs in the query, and the calls of the generated SDK.

`dataconnect/schema/schema.gql`:

```graphql
type User @table {
  id: String! @default(expr: "auth.uid")
  username: String! @col(dataType: "varchar(50)")
}

type Movie @table {
  # Every table has an implicit primary key field that looks something like:
  #  id: UUID! @default(expr: "uuidV4()")
  title: String!
  imageUrl: String!
  genre: String
}

type Review @table(key: ["movie", "user"]) {
  user: User!
  movie: Movie!
  rating: Int
  reviewText: String
  reviewDate: Date! @default(expr: "request.time")
}
```

`dataconnect/example/operations.gql`:

```graphql
query ListMovies @auth(level: PUBLIC, insecureReason: "Anyone can list all movies and their reviews.") {
  movies {
    id title imageUrl genre
    reviews_on_movie {
      rating reviewText reviewDate
      user { username }
    }
  }
}

mutation UpsertUser($username: String!) @auth(level: USER) {
  user_upsert(data: { id_expr: "auth.uid", username: $username })
}

mutation AddReview($movieId: UUID!, $rating: Int!, $reviewText: String!) @auth(level: USER) {
  review_upsert(
    data: {
      userId_expr: "auth.uid"
      movieId: $movieId
      rating: $rating
      reviewText: $reviewText
    }
  )
}
```

App, after `firebase dataconnect:sdk:generate`:

```js
import { addReview, listMovies, upsertUser } from '@dataconnect/generated';

export async function review(movieId, rating, reviewText, username) {
  // The review refers to the user, so the user row must exist first
  await upsertUser({ username });
  await addReview({ movieId, rating, reviewText });

  const { data } = await listMovies();
  return data.movies.find((movie) => movie.id === movieId);
}
```

## Notes

- The user ID never comes from the client. `auth.uid` is filled in on the server.
- Call `initializeApp()` and sign the user in first. `USER` rejects anonymous users.
- `username` is public in this example. Tell your users, or leave it out of the query.
- `rating` accepts any integer. Add `@check` or a database constraint if the range matters.
- Source: https://firebase.google.com/docs/sql-connect/schemas-guide (User table, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/web-sdk (generated functions, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/quickstart (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Quickstart](../references/sql-connect/quickstart.md)
- [Authorization and security](../references/sql-connect/authorization-and-security.md)
- [Web SDK](../references/sql-connect/web-sdk.md)
