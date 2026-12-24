---
source: https://firebase.google.com/docs/sql-connect/custom-resolvers
---

# Custom resolvers

Extra fields for queries and mutations, implemented as a Cloud Function. They connect other databases and services. Experimental public preview.

## Signature / Usage

```bash
firebase init dataconnect:resolver
```

### Schema

```graphql
# dataconnect/schema_resolver/schema.gql

type PublicProfile {
  name: String!
  photoUrl: String!
  bioLine: String!
}

type Query {
  # This field will be backed by your Cloud Function.
  publicProfile(userId: String!): PublicProfile
}

type Mutation {
  # This field will be backed by your Cloud Function.
  updatePublicProfile(
    userId: String!, name: String, photoUrl: String, bioLine: String
  ): PublicProfile
}
```

### Function

Adapted (not in the official docs): shortened to the query resolver.

```ts
import {
  FirebaseContext,
  onGraphRequest,
} from "firebase-functions/dataconnect/graphql";

const opts = {
  // Points to the schema you defined earlier, relative to the root of your
  // Firebase project.
  schemaFilePath: "dataconnect/schema_resolver/schema.gql",
  resolvers: {
    query: {
      // This resolver function populates the data for the "publicProfile" field
      // defined in your GraphQL schema located at schemaFilePath.
      publicProfile(
        _parent: unknown,
        args: Record<string, unknown>,
        _contextValue: FirebaseContext,
        _info: unknown
      ) {
        const userId = args.userId;

        // Here you would use the user ID to retrieve the user profile from your data
        // store. In this example, we just return a hard-coded value.

        return {
          name: "Ulysses von Userberg",
          photoUrl: "https://example.com/profiles/12345/photo.jpg",
          bioLine: "Just a guy on a mountain. Ski fanatic.",
        };
      },
    },
  },
};

export const resolver = onGraphRequest(opts);
```

### Operations

```graphql
mutation SetPublicProfile(
  $id: String!, $name: String, $photoUrl: String, $bioLine: String
) @auth(expr: "vars.id == auth.uid") {
  updatePublicProfile(userId: $id, name: $name, photoUrl: $photoUrl, bioLine: $bioLine) {
    name
    photoUrl
    bioLine
  }
}
```

Check data in Cloud SQL before the resolver runs:

```graphql
# Send a "nudge" to a friend as a reminder. This will only let the user send a
# nudge if $friendId is in the user's friends list.
mutation SendNudge($friendId: String!) @auth(level: USER_EMAIL_VERIFIED) {
  # Step 1: Query and check
  query @redact {
    userFriend(
      key: {userId_expr: "auth.uid", friendId: $friendId}
    # This checks that $friendId is in the user's friends list.
    ) @check(expr: "this != null", message: "You must be friends to nudge") {
      friend {
        # This checks that the friend is accepting nudges.
        acceptNudges @check(expr: "this == true", message: "Not accepting nudges")
      }
    }
  }
  # Step 2: Act
  sendEmail(id: $friendId, content: "You've been nudged!")
}
```

### Deploy

```bash
firebase deploy --only functions
```

```bash
firebase deploy --only dataconnect
```

### Read SQL data inside the resolver

Adapted (not in the official docs): the imports and `initializeApp()` are added, an unverified email address is rejected, a rejected token is logged, and the query runs as the calling user, so that its `@auth` rules apply.

```ts
import { initializeApp } from "firebase-admin/app";
import { getAuth } from "firebase-admin/auth";
import {
  FirebaseContext,
  onGraphRequest,
} from "firebase-functions/dataconnect/graphql";
import { getChatMessage } from "@dataconnect/admin-generated";

initializeApp();

const opts = {
  schemaFilePath: "dataconnect/schema_resolver/schema.gql",
  resolvers: {
    mutation: {
      async forwardChatToEmail(
        _parent: unknown,
        args: Record<string, unknown>,
        _contextValue: FirebaseContext,
        _info: unknown
      ) {
        const chatMessageId = args.chatMessageId as string;

        let decodedToken;
        try {
          decodedToken = await getAuth().verifyIdToken(_contextValue.auth.token ?? "");
        } catch (error) {
          console.warn("ID token rejected:", (error as { code?: string }).code);
          return false;
        }

        const email = decodedToken.email;
        if (!email || !decodedToken.email_verified) {
          return false;
        }

        const response = await getChatMessage(
          { chatMessageId },
          { impersonate: { authClaims: decodedToken } }
        );
        const messageContent = response.data.chatMessage?.content;
        if (!messageContent) {
          return false;
        }

        // Here you call the cloud service of your choice to send the email with
        // the message content.

        return true;
      }
    },
  },
};
export const resolver = onGraphRequest(opts);
```

## Options / Props

| `onGraphRequest` option | Meaning |
| --- | --- |
| `schemaFilePath` or `schema` | Schema file or SDL string; exactly one |
| `resolvers.query`, `resolvers.mutation` | Functions `(parent, args, context, info)`; at least one group |
| `path` | URL path, default `graphql` |
| HTTPS options | For example `region`, `secrets`, `invoker`; not `cors` |

| Limit | Instead |
| --- | --- |
| No `_expr` values in resolver arguments | Pass a variable and compare it in `@auth(expr: "vars.id == auth.uid")` |
| No input object types | Scalars and enums |
| In a mutation, SQL fields must come before resolver fields | Order the fields this way |
| No `@transaction` | Do both writes in the function, and undo on failure |

| Requirement | Version |
| --- | --- |
| Firebase CLI | 15.9.0 or later |
| `firebase-functions` | 7.1.0 or later |

## Notes

- **Keep the function private.** By default only SQL Connect may call it. With `invoker: "public"`, anyone could call the resolver directly and skip `@auth` and `@check`.
- The examples also assume a `UserFriend` table (`user`, `friend`), a boolean `acceptNudges` on `User`, and a `getChatMessage` query on a table of chat messages.
- Resolvers get no verified user. Check `context.auth.token` yourself if the function decides by user.
- Fields of a query run in any order. To check first and act second, write a mutation; its fields run in order.
- A generated admin function without `impersonate` ignores `@auth`. `getChatMessage` has a variable, so the options are the argument after the variables. For the form without variables, see [Admin SDK](./admin-sdk.md). In the official example, a user could forward any chat message whose ID they know.
- The `getChatMessage` query must itself limit access, for example with a filter on `auth.uid`.
- The two mutation examples need two more fields in `type Mutation` of the resolver schema, for example `sendEmail(id: String!, content: String!): Boolean` and `forwardChatToEmail(chatMessageId: UUID!): Boolean`. The resolver above returns `false` for a rejected token, an email address that is missing or not verified, and an empty message. An error of the `getChatMessage` query, such as a rejection by its `@auth`, is not caught, so the field fails with an error. A schema with only mutations still needs a `Query` type with at least one field, as GraphQL requires.
- Source: https://www.npmjs.com/package/firebase-functions/v/7.4.1 (options and context, retrieved 2026-12-23)
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/src/deploy/functions/release/fabricator.ts (default invoker, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/custom-resolvers (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Functions triggers](./extend-data-connect-with-functions.md)
- [Authorization and security](./authorization-and-security.md)
- [Admin SDK](./admin-sdk.md)
