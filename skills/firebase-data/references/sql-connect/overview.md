---
source: https://firebase.google.com/docs/sql-connect
---

# SQL Connect

A managed GraphQL API on Cloud SQL for PostgreSQL. You declare a schema, predefined queries and mutations, and get type-safe SDKs. Formerly named Data Connect; CLI commands, files and packages keep that name.

## Signature / Usage

A schema type creates a table:

Snippet taken from https://firebase.google.com/docs/sql-connect/authorization-and-security

```graphql
type User @table(key: "uid") {
  uid: String!
  name: String
  birthday: Date
  createdAt: Timestamp! @default(expr: "request.time")
}
```

A predefined operation is what clients call:

Snippet taken from https://firebase.google.com/docs/sql-connect/authorization-and-security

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

### Steps

1. Prototype the schema locally with the emulator.
2. Write the queries and mutations for your clients.
3. Generate type-safe SDKs and use them in the app.
4. Deploy schema and operations, then the clients.

## Options / Props

| Term | Meaning |
| --- | --- |
| Service | Top-level resource: one managed GraphQL API |
| Schema | Data model in `.gql` files plus the data source; one per service |
| Connector | A set of queries and mutations; several per service, for example one per app |
| Core SDK | Handles the connection; not aware of the schema |
| Generated SDK | Typed functions for your operations on top of the core SDK |

| Feature | Description |
| --- | --- |
| Migrations | SQL is generated from schema changes |
| Authentication | `@auth` directive and server-side expressions |
| Vector search | PostgreSQL vectors for AI features |
| Emulator | Local database without a deployment |
| VS Code extension, console | Run ad hoc operations with IAM credentials |

## Notes

- Clients cannot send their own queries. Operations are stored on the server when you deploy, and the client calls them by name.
- An operation without `@auth` is `NO_ACCESS`: clients cannot run it, only administrators, for example through the Admin SDK.
- This skill covers the Web and Node.js SDKs.
- Source: https://firebase.google.com/docs/sql-connect/authorization-and-security (default access level, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Quickstart](./quickstart.md)
- [Authorization and security](./authorization-and-security.md)
- [Configuration files](./configuration-reference.md)
- [Admin SDK](./admin-sdk.md)
