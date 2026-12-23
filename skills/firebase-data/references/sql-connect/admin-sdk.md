---
source: https://firebase.google.com/docs/sql-connect/admin-sdk
---

# Admin SDK

Run operations from a trusted Node.js server: generated functions, ad hoc GraphQL and bulk writes.

## Signature / Usage

```js
import { initializeApp } from 'firebase-admin/app';
import { getDataConnect } from 'firebase-admin/data-connect';

// If you'd like to use OAuth2 flows and other credentials to log in,
// visit https://firebase.google.com/docs/admin/setup#initialize-sdk
// for alternative ways to initialize the SDK.

const app = initializeApp();

const dataConnect = getDataConnect({
    serviceId: 'serviceId',
    location: 'us-west2'
});
```

Use the emulator:

```bash
export DATA_CONNECT_EMULATOR_HOST="127.0.0.1:9399"
```

### Generated SDK

Add the generator to `connector.yaml`, then generate:

Snippet taken from https://firebase.google.com/docs/sql-connect/generate-admin-sdk

```yaml
connectorId: default
generate:
  adminNodeSdk:
    outputDir: ../../dataconnect-generated/admin-generated
    package: "@dataconnect/admin-generated"
    packageJsonDir: ../..
```

```bash
firebase dataconnect:sdk:generate
```

Call the generated functions:

```ts
import { initializeApp } from "firebase-admin/app";
import { getDataConnect } from "firebase-admin/data-connect";
import {
  connectorConfig,
  getSongs,
} from "@dataconnect/admin-generated";

const adminApp = initializeApp();
const adminDc = getDataConnect(connectorConfig);

const songs = await getSongs(
  adminDc,
  { limit: 4 },
  { impersonate: { unauthenticated: true } }
);
```

### Act as the calling user

A callable function verifies the token for you:

Adapted (not in the official docs): the first argument is `adminDc` instead of `undefined`, so that `impersonate` is not lost. See Notes.

```ts
import { initializeApp } from "firebase-admin/app";
import { getDataConnect } from "firebase-admin/data-connect";
import { HttpsError, onCall } from "firebase-functions/https";
import {
  connectorConfig,
  getMyFavoriteSongs,
} from "@dataconnect/admin-generated";

initializeApp();
const adminDc = getDataConnect(connectorConfig);

export const callableExample = onCall(async (req) => {
    const authClaims = req.auth?.token;
    if (!authClaims) {
        throw new HttpsError("unauthenticated", "Unauthorized");
    }

    const favoriteSongs = await getMyFavoriteSongs(
        adminDc,
        { impersonate: { authClaims } }
    );

    // ...
});
```

In a plain HTTP function, verify it yourself:

Adapted (not in the official docs): the first argument is `adminDc` instead of `undefined`, so that `impersonate` is not lost. See Notes.

```ts
import { initializeApp } from "firebase-admin/app";
import { getAuth } from "firebase-admin/auth";
import { getDataConnect } from "firebase-admin/data-connect";
import { onRequest } from "firebase-functions/https";
import {
  connectorConfig,
  getMyFavoriteSongs,
} from "@dataconnect/admin-generated";

initializeApp();
const auth = getAuth();
const adminDc = getDataConnect(connectorConfig);

export const httpExample = onRequest(async (req, res) => {
    const token = req.header("authorization")?.replace(/^bearer\s+/i, "");
    if (!token) {
        res.sendStatus(401);
        return;
    }
    let authClaims;
    try {
        authClaims = await auth.verifyIdToken(token);
    } catch {
        res.sendStatus(401);
        return;
    }

    const favoriteSongs = await getMyFavoriteSongs(
        adminDc,
        { impersonate: { authClaims } }
    );

    // ...
});
```

### Ad hoc GraphQL

Adapted (not in the official docs): the query declares its variable (`$id: String!`), the type import is added, and the two results have different names.

```ts
import type { GraphqlOptions } from "firebase-admin/data-connect";

// User can be publicly accessible, or restricted to admins
const query = "query getProfile($id: String!) { user(id: $id) { id name } }";

interface UserData {
  user: {
    id: string;
    name: string;
  };
}

export interface UserVariables {
  id: string;
}

const options: GraphqlOptions<UserVariables> = { variables: { id: "QVBJcy5ndXJ1" } };

// executeGraphql
const gqlResponse = await dataConnect.executeGraphql<UserData, UserVariables>(query, options);

// executeGraphqlRead (similar to previous sample but only for read operations)
const gqlReadResponse = await dataConnect.executeGraphqlRead<UserData, UserVariables>(query, options);

// gqlResponse -> { "data": { "user": { "id": "QVBJcy5ndXJ1", "name": "Fred" } } }
```

Nested inserts need `@allow` on the variable:

Adapted (not in the official docs): `user { id }` is added to the `@allow` fields, because the data contains it.

```js
// Custom GraphQL mutation with nested relational insert (one-to-many)
const customMutation = `
  mutation CustomBatchInsert(
    $data: [Movie_Data!]!
    @allow(fields: "title genre reviews_on_movie { rating reviewText user { id } }")
  ) {
    movie_insertMany(data: $data)
  }
`;
const variables = {
  data: [
    {
      title: "Interstellar",
      genre: "Sci-Fi",
      reviews_on_movie: [
        {
          rating: 5,
          reviewText: "Visually stunning and emotionally powerful.",
          user: { id: "user-789" }
        }
      ]
    }
  ]
};
const response = await dataConnect.executeGraphql(customMutation, { variables });
```

### Bulk writes

Adapted (not in the official docs): each call is shown without the repeated `const resp`.

```js
// Methods of the bulk operations API
// dc is a SQL Connect admin instance from getDataConnect

await dc.insert("movie" /*table name*/, data[0]);
await dc.insertMany("movie" /*table name*/, data);
await dc.upsert("movie" /*table name*/, data[0]);
await dc.upsertMany("movie" /*table name*/, data);
```

## Options / Props

| Method | Access |
| --- | --- |
| Generated functions | Operations of your connector |
| `executeGraphql(query, options?)` | Any query or mutation |
| `executeGraphqlRead(query, options?)` | Queries only |
| `executeQuery(name, variables?, options?)` / `executeMutation(...)` | Deployed operations by name |
| `insert`, `insertMany`, `upsert`, `upsertMany` | Bulk writes to a table |

| Operation | Call that keeps `impersonate` |
| --- | --- |
| Without variables | `operation(adminDc, { impersonate })` |
| With variables | `operation(adminDc, variables, { impersonate })` |

| `impersonate` | Effect |
| --- | --- |
| Omitted | Full access; `@auth` is ignored, also `NO_ACCESS` |
| `{ unauthenticated: true }` | Only `PUBLIC` operations |
| `{ authClaims: { sub: "<uid>", ... } }` | Checks run as this user |

## Notes

- Impersonate whenever a request comes from a user. **Only pass claims from a verified token.** Claims from a request body would let a caller act as any user.
- Corrected: the official examples call `getMyFavoriteSongs(undefined, { impersonate })`. For an operation without variables, `validateAdminArgs()` of `firebase-admin` 14.7.0 then reads `undefined` as the options and drops `impersonate`, so the operation runs with full access. This was measured with that function alone, without a connection to Firebase. `(adminDc, variables, { impersonate })` loses it as well if the operation has no variables. For an operation with variables, `(undefined, { impersonate })` keeps it. Whether the types of a generated SDK reject the wrong form was not checked.
- The two examples assume that `getMyFavoriteSongs` has no variables and filters by `auth.uid`. If an operation gains or loses its variables, check the position of the options in every call.
- Mark administrative operations `@auth(level: NO_ACCESS)` so that clients cannot run them.
- In nested data, leave out the foreign key of the parent (`movieId`); it is filled in. Use an array for one-to-many and an object for one-to-one relations.
- Every request is one round trip to Cloud SQL, so batches are faster. Very large batches exceed the length limit of an SQL statement.
- The examples assume tables such as `User` (`id`, `name`), `Movie` (`title`, `genre`) and `Review` (`movie`, `user`, `rating`, `reviewText`). The generated functions belong to your own operations.
- Pass values as `variables`. Do not build the query string from user input.
- After a change of the queries or mutations, generate the SDK again and redeploy the services that use it.
- Client and admin SDKs generate functions with the same names. Check the import path, or use an alias.
- Corrected: the official query `query getProfile(id: AuthID)` is not valid GraphQL, because a variable needs a `$`. The `@allow` description says that the directive locks down the fields of the variable, but the official example leaves out `user`.
- Source: https://firebase.google.com/docs/sql-connect/generate-admin-sdk (generator settings, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/directive (`@allow`, retrieved 2026-12-23)
- Source: https://www.npmjs.com/package/firebase-admin/v/14.7.0 (type definitions, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/admin-sdk (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Authorization and security](./authorization-and-security.md)
- [Configuration files](./configuration-reference.md)
