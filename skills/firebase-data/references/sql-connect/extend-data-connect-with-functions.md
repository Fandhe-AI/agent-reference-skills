---
source: https://firebase.google.com/docs/sql-connect/extend-data-connect-with-functions
---

# Cloud Functions triggers

`onMutationExecuted` runs a function after a mutation of a connector.

## Signature / Usage

Adapted (not in the official docs): logs the event ID instead of the event data.

```js
import { onMutationExecuted } from "firebase-functions/dataconnect";
import { logger } from "firebase-functions";

// Trigger this function only for the CreateUser mutation
// in the users connector of the myAppService service.
export const onUserCreate = onMutationExecuted(
  {
    service: "myAppService",
    connector: "users",
    operation: "CreateUser",
  },
  (event) => {
    logger.info("A new user was created!", event.id);
    // Add logic here: for example, sending a welcome email.
  }
);
```

### Region

```js
import { onMutationExecuted } from "firebase-functions/dataconnect";

export const onMutationRegionOption = onMutationExecuted(
  {
    region: "europe-west1"  // Set if SQL Connect service location is not us-central1
  },
  (event) => { /* ... */ }
);
```

### Patterns

```js
import { onMutationExecuted } from "firebase-functions/dataconnect";

// Trigger on all operations that match the pattern `User*`, on any service and
// connector. Capture the operation name in the variable `op`.
export const onMutationCaptureWildcards = onMutationExecuted(
  {
    operation: "{op=User*}",
  },
  (event) => {
    // `event.params.op` contains the operation name.
  }
);
```

### Variables and result

Adapted (not in the official docs): the variables and the result are not written to the log.

```ts
import { onMutationExecuted } from "firebase-functions/dataconnect";

export const processNewUserData = onMutationExecuted(
  {
    "service": "myAppService",
    "connector": "users",
    "operation": "CreateUser",
  },
  (event) => {
    // The variables passed to the mutation
    const mutationVariables = event.data.payload.variables;

    // The data returned by the mutation
    const returnedData = event.data.payload.data;

    // ... your custom logic here
  }
);
```

## Options / Props

| Option | Meaning |
| --- | --- |
| `service`, `connector`, `operation` | Filters: a name, a pattern (`User*`) or a capture (`{op=User*}`). Omitted: all |
| `region` | Must match the location of the service; default `us-central1` |

| `event` field | Contents |
| --- | --- |
| `data.payload.variables` | Variables of the mutation |
| `data.payload.data` | Result of the mutation |
| `data.payload.errors` | Errors; empty on success |
| `params` | Captured values |
| `authType` | `app_user`, `admin` or `unknown` in the types of `firebase-functions` 7.4.1. The official guide also lists `unauthenticated`, for users who are not signed in |
| `authId` | ID of the principal, if any |
| `id`, `time`, `type`, `source` | CloudEvent fields |

## Notes

- The trigger also runs for a mutation with errors. Check `payload.errors` before you act.
- Variables are client input. Validate them, and use `authId` to identify the user, not a variable.
- The official examples log all variables and results. They can contain personal data, so log an ID or selected fields only.
- A function can be called more than once for the same work, for example after a retry. Write it so that a repeated call gives the same result; `event.id` identifies the event.
- A function that runs another mutation can trigger itself. Set `operation` to avoid a loop.
- Source: https://www.npmjs.com/package/firebase-functions/v/7.4.1 (event types, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/functions/tips (idempotent functions, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/extend-data-connect-with-functions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Custom resolvers](./custom-resolvers.md)
- [Mutations](./mutations-guide.md)
- [Admin SDK](./admin-sdk.md)
