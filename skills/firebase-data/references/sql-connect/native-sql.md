---
source: https://firebase.google.com/docs/sql-connect/native-sql
---

# Native SQL

SQL statements inside named operations, for extensions, window functions and other features that GraphQL does not cover.

## Signature / Usage

### Read

```graphql
query GetMoviesByGenre($genre: String!, $limit: Int!) @auth(level: PUBLIC) {
  movies: _select(
    sql: """
      SELECT id, title, release_year, rating
      FROM movie
      WHERE genre = $1
      ORDER BY release_year DESC
      LIMIT $2
    """,
    params: [$genre, $limit]
  )
}
```

```graphql
query GetTotalReviewCount @auth(level: PUBLIC) {
  stats: _selectFirst(
    sql: "SELECT COUNT(*) as total_reviews FROM \"Reviews\""
  )
}
```

### Write

```graphql
mutation UpdateMovieRating(
  $movieId: UUID!,
  $newRating: Float!
) @auth(level: NO_ACCESS) {
  _execute(
    sql: """
      UPDATE movie
      SET rating = $2
      WHERE id = $1
    """,
    params: [$movieId, $newRating]
  )
}
```

Only the rows of the current user:

```graphql
mutation UpdateMyReviewText(
  $movieId: UUID!,
  $newText: String!
) @auth(level: USER) {
  updatedReview: _executeReturningFirst(
    sql: """
      UPDATE "Reviews"
      SET review_text = $2
      WHERE movie_id = $1 AND user_id = $3
      RETURNING movie_id, user_id, rating, review_text
    """,
    params: [$movieId, $newText, {_expr: "auth.uid"}]
  )
}
```

Several statements in one with a common table expression:

Adapted (not in the official docs): the user ID comes from `auth.uid` instead of a variable, so that nobody can write a review for another user.

```graphql
mutation CreateMovieCTE($movieId: UUID!, $reviewId: UUID!) @auth(level: USER) {
  _execute(
    sql: """
      WITH
      new_user AS (
        INSERT INTO "user" (id, username)
        VALUES ($2, 'Auto-Generated User')
        ON CONFLICT (id) DO NOTHING
        RETURNING id
      ),
      movie AS (
        INSERT INTO movie (id, title, image_url, release_year, genre)
        VALUES ($1, 'Auto-Generated Movie', 'https://placeholder.com', 2025, 'Sci-Fi')
        ON CONFLICT (id) DO NOTHING
        RETURNING id
      )
      INSERT INTO "Reviews" (id, movie_id, user_id, rating, review_text, review_date)
      VALUES (
        $3,
        $1,
        $2,
        5,
        'Good!',
        NOW()
      )
    """,
    params: [$movieId, {_expr: "auth.uid"}, $reviewId]
  )
}
```

### Dynamic SQL in a stored procedure

Create the procedure directly in PostgreSQL with a SQL client. The limits for `_execute` in the table below, such as no `CREATE` and no `--` comments, do not apply there.

```sql
-- SECURE: Use format() for identifiers and USING for data values
CREATE OR REPLACE PROCEDURE secure_update(
    target_table TEXT, new_value TEXT, row_id INT
)
LANGUAGE plpgsql AS $$
BEGIN
    -- Validate the dynamic table name against an allowlist
    IF target_table NOT IN ('orders', 'users', 'inventory') THEN
        RAISE EXCEPTION 'Invalid table name';
    END IF;

    -- Execute securely
    EXECUTE format('UPDATE %I SET status = $1 WHERE id = $2', target_table)
    USING new_value, row_id;
END;
$$;
```

## Options / Props

| Field | In | Returns |
| --- | --- | --- |
| `_select` | Query | List of rows |
| `_selectFirst` | Query | One row or `null` |
| `_execute` | Mutation | Number of rows; the only one that allows data-changing CTEs |
| `_executeReturning` | Mutation | List of rows from `RETURNING` |
| `_executeReturningFirst` | Mutation | One row or `null` |

| Argument | Rule |
| --- | --- |
| `sql` | String literal. A GraphQL variable is not allowed |
| `params` | Values for `$1`, `$2`, ... in order: literals, variables, `{_expr: "auth.uid"}` |

| Not allowed | Use |
| --- | --- |
| `--` comments | `/* ... */` |
| Named parameters | Positional parameters |
| `U&'...'` strings | `E'...'` or `$$...$$` |
| `CREATE`, `ALTER`, `DROP` | The GraphQL schema |

## Notes

- The examples assume the tables `movie`, `"user"` and `"Reviews"`, the last one named with `@table(name: "Reviews")`. The key column of `movie` is `id` here. With the `Movie` type of [Schemas](./schemas-guide.md) it is `movie_id`. `UpdateMovieRating` assumes a `Float` rating; for the `Int` field of that page, declare `$newRating: Int!`. The last mutation also needs an `id` column in `"Reviews"`.
- Results have no static types. Prefer generated fields, or `@view` for read-only reports.
- Use database names: `UserProfile.userId` is `user_profile.user_id`. Names with capitals, set by `@table(name)` or `@col(name)`, need double quotes.
- A parameter inside a comment is ignored. Remove it from `params` too, or the operation fails with `unused parameter`.
- Statements run with the rights of the SQL Connect service account. Row access is only limited by your `WHERE` clause.
- Never build SQL by joining strings in a procedure: `EXECUTE '...' || user_input` allows SQL injection.
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/scalar (`SQL_Query`, `SQL_Mutation` and `SQL_Params`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/native-sql (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Mutations](./mutations-guide.md)
- [Schemas and views](./schemas-guide.md)
- [Authorization and security](./authorization-and-security.md)
