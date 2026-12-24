---
source: https://firebase.google.com/docs/sql-connect/cel-reference
---

# Expressions (CEL)

Common Expression Language in `@auth(expr:)`, `@check(expr:)`, `@refresh(onMutationExecuted:)` and `<field>_expr` values.

## Signature / Usage

### Variables

Both forms are equivalent:

```graphql
mutation StringType($v: String!) @auth(expr: "vars.v == 'hello'")
mutation StringType($v: String!) @auth(expr: "request.variables.v == 'hello'")
```

```graphql
mutation Update($id: UUID!, $status: Any) @auth(expr: "has(vars.status)")
```

### response

Result of an embedded query:

```graphql
mutation CheckTodoPriority(
  $uniqueListName: String!
) {
  # This query is identified as `response.query`
  query @check(expr: "response.query.todoList.priority == 'high'", message: "This list is not for high priority items!") {
    # This field is identified as `response.query.todoList`
    todoList(first: { where: { name: { eq: $uniqueListName } } }) {
      # This field is identified as `response.query.todoList.priority`
      priority
    }
  }
}
```

Result of an earlier step:

```graphql
mutation CreateTodoListWithFirstItem(
  $listName: String!,
  $itemContent: String!
) @transaction {
  # Step 1
  todoList_insert(data: {
    id_expr: "uuidV4()",
    name: $listName,
  })
  # Step 2:
  todo_insert(data: {
    listId_expr: "response.todoList_insert.id" # <-- Grab the newly generated ID from the partial response so far.
    content: $itemContent,
  })
}
```

### this

On a list, `this` is the whole list:

```graphql
mutation UpdateMovieTitle2($movieId: UUID!, $newTitle: String!) @auth(level: USER) @transaction {
  # Step 1: Query and check
  query {
    moviePermissions( # Now we query for a list of all matching MoviePermissions.
      where: {movieId: {eq: $movieId}, userId: {eq_expr: "auth.uid"}}
    # This time we execute the @check on the list, so `this` is the list of objects.
    # We can use the `.exists` macro to check if there is at least one matching entry.
    ) @check(expr: "this.exists(p, p.role == 'editor')", message: "You must be an editor of this movie to update title") {
      role
    }
  }
  # Step 2: Act
  movie_update(id: $movieId, data: {
    title: $newTitle
  })
}
```

## Options / Props

| Binding | Contents | Available in |
| --- | --- | --- |
| `request.operationName` | Name of the running operation | `@auth`, `@check`, `@refresh` |
| `vars` = `request.variables` | Operation variables | `@auth`, `@check`, `@refresh` |
| `auth` = `request.auth` | `uid` and `token`; `null` without sign-in | `@auth`, `@check`, `@refresh` |
| `response` | Results so far | `@check`, `<field>_expr` in mutations |
| `this` | Value of the field | `@check` only |
| `mutation.variables`, `mutation.auth` | Data of the triggering mutation | `@refresh` only |

| Operators, highest precedence first |
| --- |
| `a[i]` `a()` `a.f` |
| `!a` `-a` |
| `a/b` `a%b` `a*b` |
| `a+b` `a-b` |
| `a>b` `a>=b` `a<b` `a<=b` |
| `a in b` |
| `type(a) == t` |
| `a==b` `a!=b` |
| `a && b` |
| `a \|\| b` |
| `a ? true_value : false_value` |

| `auth.token` field | Meaning |
| --- | --- |
| `email`, `email_verified` | Address, and whether the user has verified it |
| `phone_number`, `name` | If present |
| `sub` | User ID |
| `firebase.identities` | IDs at each provider, for example `auth.token.firebase.identities["google.com"][0]` |
| `firebase.sign_in_provider` | `custom`, `password`, `phone`, `anonymous`, `google.com`, `facebook.com`, `github.com`, `twitter.com` |
| `firebase.tenant` | Tenant ID, if any |
| Custom claims | By name, for example `auth.token.adminClaim` |

## Notes

- The to-do examples assume the tables `TodoList` (`id`, `name`, `priority`) and `Todo` (`content`, and a reference named `list`). The movie example uses the tables of [Authorization and security](./authorization-and-security.md).
- The one-line `mutation` examples show only the header. A complete operation needs a body in braces.
- `CheckTodoPriority` and `CreateTodoListWithFirstItem` have no `@auth`, so only the Admin SDK can run them. Add a level and an ownership check before clients use them.
- If a field appears several times below a list, `this` is tested for each occurrence.
- `this` is never undefined: on a path where an ancestor is `null` or `[]`, the expression is not evaluated. If this happens on all paths, so that the field is nowhere in the response, `@check` fails unless `optional` is true. If other paths reach the field, only those are checked.
- The official page also lists `alg`, `iss`, `aud`, `iat` and `exp`. Its values describe custom tokens, which are exchanged for an ID token at sign-in, so do not use them in expressions without a test.
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/directive (`@check` and `optional`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/cel-reference (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Authorization and security](./authorization-and-security.md)
- [Admin SDK](./admin-sdk.md)
