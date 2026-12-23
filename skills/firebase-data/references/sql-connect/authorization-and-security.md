---
source: https://firebase.google.com/docs/sql-connect/authorization-and-security
---

# Authorization and security

Every operation declares who may run it with `@auth`. Filters and `@check` decide which data the user can reach.

## Signature / Usage

The examples up to "Roles stored in the database" use this schema:

```graphql
type User @table(key: "uid") {
  uid: String!
  name: String
  birthday: Date
  createdAt: Timestamp! @default(expr: "request.time")
}

type Post @table {
  author: User!
  text: String!
  # "one of 'draft', 'public', or 'pro'"
  visibility: String! @default(value: "draft")
  # "the time at which the post should be considered published. defaults to
  # immediately"
  publishedAt: Timestamp! @default(expr: "request.time")
  createdAt: Timestamp! @default(expr: "request.time")
  updatedAt: Timestamp! @default(expr: "request.time")
}
```

### Data of the current user

```graphql
# Create a new post as the current user
mutation CreatePost($text: String!, $visibility: String) @auth(level: USER) {
  post_insert(data: {
    # set the author's uid to the current user uid
    authorUid_expr: "auth.uid"
    text: $text
    visibility: $visibility
  })
}
```

```graphql
# Update one of the current user's posts
mutation UpdatePost($id: UUID!, $text: String, $visibility: String) @auth(level:USER) {
  post_update(
    # only update posts whose author is the current user
    first: { where: {
      id: {eq: $id}
      authorUid: {eq_expr: "auth.uid"}
    }}
    data: {
      text: $text
      visibility: $visibility
      # insert the current server time for updatedAt
      updatedAt_expr: "request.time"
    }
  )
}
```

```graphql
# Delete one of the current user's posts
mutation DeletePost($id: UUID!) @auth(level: USER) {
  post_delete(
    # only delete posts whose author is the current user
    first: { where: {
      id: {eq: $id}
      authorUid: {eq_expr: "auth.uid"}
    }}
  )
}
```

```graphql
# Common display information for a post
fragment DisplayPost on Post {
  id, text, createdAt, updatedAt
  author { uid, name }
}
```

```graphql
# List all posts belonging to the current user
query ListMyPosts @auth(level: USER) {
  posts(where: {
    authorUid: {eq_expr: "auth.uid"}
  }) {
    # See the fragment above
    ...DisplayPost
    # also show visibility since it is user-controlled
    visibility
  }
}
```

### Public data and claims

```graphql
# List all posts marked as 'public' visibility
query ListPublicPosts @auth(level: PUBLIC) {
  posts(where: {
    # Test that visibility is "public"
    visibility: {eq: "public"}
    # Only display articles that are already published
    publishedAt: {lt_expr: "request.time"}
  }) {
    # see the fragment above
    ...DisplayPost
  }
}
```

```graphql
# List all public or pro posts, only permitted if user has "pro" plan claim
query ProListPosts @auth(expr: "auth.token.plan == 'pro'") {
  posts(where: {
    # display both public posts and "pro" posts
    visibility: {in: ["public", "pro"]},
    # only display articles that are already published
    publishedAt: {lt_expr: "request.time"},
  }) {
    # see the fragment above
    ...DisplayPost
    # show visibility so pro users can see which posts are pro
    visibility
  }
}
```

### Roles stored in the database

These examples use a `Movie` table and another `User` table, whose key is `id`. The generated foreign keys are therefore `movieId` and `userId`:

Snippet taken from https://firebase.google.com/docs/sql-connect/schemas-guide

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

# Users
# Suppose a user can leave reviews for movies
type User @table {
  id: String! @default(expr: "auth.uid")
  username: String! @col(dataType: "varchar(50)")
}
```

```graphql
# MoviePermission
# Suppose a user has an authorization role with respect to records in the Movie table
type MoviePermission @table(key: ["movie", "user"]) {
  movie: Movie! # implies another field: movieId: UUID!
  user: User!
  role: String!
}
```

```graphql
mutation UpdateMovieTitle($movieId: UUID!, $newTitle: String!) @auth(level: USER) @transaction {
  # Step 1: Query and check
  query @redact {
    moviePermission( # Look up a join table called MoviePermission with a compound key.
      key: {movieId: $movieId, userId_expr: "auth.uid"}
    # Step 1a: Use @check to test if the user has any role associated with the movie
    # Here the `this` binding refers the lookup result, i.e. a MoviePermission object or null
    # The `this != null` expression could be omitted since rejecting on null is default behavior
    ) @check(expr: "this != null", message: "You do not have access to this movie") {
      # Step 1b: Check if the user has the editor role for the movie
      # Next we execute another @check; now `this` refers to the contents of the `role` field
      role @check(expr: "this == 'editor'", message: "You must be an editor of this movie to update title")
    }
  }
  # Step 2: Act
  movie_update(id: $movieId, data: {
    title: $newTitle
  })
}
```

A query can use the same check:

Adapted (not in the official docs): the access level is `USER` instead of `PUBLIC`, because the check needs `auth.uid`.

```graphql
query GetMovieEditors($movieId: UUID!) @auth(level: USER) {
  moviePermission(key: { movieId: $movieId, userId_expr: "auth.uid" }) @redact {
    role @check(expr: "this == 'admin'", message: "You must be an admin to view all editors of a movie.")
  }
  moviePermissions(where: { movieId: { eq: $movieId }, role: { eq: "editor" } }) {
    user {
      id
      username
    }
  }
}
```

### Verified email addresses

```graphql
mutation CreatePost($text: String!, $visibility: String) @auth(expr: "auth.token.email_verified && auth.token.email.endsWith('@example.com')") {
  post_insert(data: {
    # set the author's uid to the current user uid
    authorUid_expr: "auth.uid"
    text: $text
    visibility: $visibility
  })
}
```

### Acknowledge an open operation

```graphql
query listItem @auth(level: PUBLIC, insecureReason: "This operation is safe to expose to the public.")
  {
    items {
      id name
    }
  }
```

## Options / Props

| Level | Who | Same as `@auth(expr: ...)` |
| --- | --- | --- |
| `PUBLIC` | Everyone | `"true"` |
| `USER_ANON` | Signed-in users, including anonymous ones | `"auth != null"` |
| `USER` | Signed-in users except anonymous ones | `"auth != null && auth.token.firebase.sign_in_provider != 'anonymous'"` |
| `USER_EMAIL_VERIFIED` | Users with a verified email address | `"auth != null && auth.token.email_verified"` |
| `NO_ACCESS` (default) | Admin SDK only | `"false"` |

| Directive | Purpose |
| --- | --- |
| `@auth(level:)` or `@auth(expr:)` | Access to the operation; use exactly one of the two arguments |
| `@auth(insecureReason:)` | Suppresses the deployment warning |
| `@check(expr:, message:, optional:)` | Aborts if the expression is false or the field is not present |
| `@redact` | Leaves the field out of the response and the generated SDK |
| `@transaction` | Rolls back all steps if one fails |

| Avoid | Do instead |
| --- | --- |
| User ID or token data as an operation argument | Compare with `auth.uid` and `auth.token` on the server |
| `USER` without a filter; it lets every user read all rows | Add a `where` filter or `@check` |
| `PUBLIC` or `USER` while prototyping | `NO_ACCESS`; the console and VS Code can still run it |
| Trusting `auth.token.email` | Also check `auth.token.email_verified` |

## Notes

- Put `@transaction` on every mutation that checks before it writes. Without it, earlier steps are not rolled back.
- `@check` fails by default when an ancestor is `null` or empty and the field is never reached. `optional: true` turns that into a pass.
- `visibility` is a plain string that the client sends. Validate it if only some users may publish `pro` content.
- `firebase deploy` warns about new or changed operations with `PUBLIC`, and with the `USER*` levels if `auth.uid` is not used.
- Enable App Check so that only your app can call the operations. It does not replace `@auth`.
- Omitted: the official `ProTeaser` query. Its comment promises the 2 oldest posts, but `orderBy: [{publishedAt: DESC}]` returns the newest.
- Source: https://firebase.google.com/docs/sql-connect/schemas-guide (`Movie` and `User` tables, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/directive (`@auth`, `@check`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/authorization-and-security (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Expressions (CEL)](./cel-reference.md)
- [Admin SDK](./admin-sdk.md)
