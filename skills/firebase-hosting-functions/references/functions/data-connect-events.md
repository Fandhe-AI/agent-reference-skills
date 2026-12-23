---
source: https://firebase.google.com/docs/functions/data-connect-events
---

# SQL Connect triggers

Run code after a Firebase SQL Connect mutation is executed (`onMutationExecuted`).

## Signature / Usage
### Basic mutation trigger
You can trigger a function whenever a SQL Connect mutation is executed using the `onMutationExecuted` event handler. This trigger occurs upon execution of a [mutation](https://firebase.google.com/docs/sql-connect/mutations-guide).
```javascript
import { onMutationExecuted } from "firebase-functions/dataconnect";
import { logger } from "firebase-functions";

export const logMutation = onMutationExecuted(
  {
    /* Trigger on all mutations, spanning all services and connectors
       in us-central1 */
  },
  (event) => {
    logger.info("A mutation was executed!", {
      data: event.data,
    });
  }
);
```
When triggering off of all mutations in your project, you must not perform any mutations in the trigger handler or you will cause an infinite loop. If you want to perform mutations in an event trigger, use the filtering options described below, and take care that the mutation does not trigger itself.
### Function location
The [function location](https://firebase.google.com/docs/functions/locations) must match the [SQL Connect service location](https://firebase.google.com/docs/sql-connect/manage-services-and-databases) for events to trigger the function. By default, the function region is `us-central1`.
```javascript
import { onMutationExecuted } from "firebase-functions/dataconnect";

export const onMutationRegionOption = onMutationExecuted(
  {
    region: "europe-west1"  // Set if SQL Connect service location is not us-central1
  },
  (event) => { /* ... */ }
);
```
### Filter events
The `onMutationExecuted` handler can be configured with options to filter events based on specific attributes. This is useful when you only want to trigger your function for certain mutations.

You can filter by `service`, `connector`, and `operation`:
```javascript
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
    logger.info("A new user was created!", event.data);
    // Add logic here: for example, sending a welcome email.
  }
);
```
### Wildcards and capture groups
You can use wildcards and capture groups to filter your triggers on multiple values. Any groups captured are available in `event.params` to use. See [Understand path patterns](https://cloud.google.com/eventarc/docs/path-patterns#apply_a_path_pattern) for more information.

For example, `operation: "User*"` matches a pattern and `operation: "{op=User*}"` also captures it as `event.params.op`.
### Access user authentication information
You can access user authentication information about the principal that triggered the event. For more information about the data available in the authentication context, see [Auth Context](https://github.com/cloudevents/spec/blob/main/cloudevents/extensions/authcontext.md).
```javascript
import { onMutationExecuted } from "firebase-functions/dataconnect";

export const onMutation = onMutationExecuted(
  { operation: "MyMutation" },
  (event) => {
    // mutationExecuted event provides authType and authId:
    // event.authType
    // event.authId
  }
);
```
### Access event data
- **`payload.variables`**: An object containing the variables that were passed to the mutation.
- **`payload.data`**: An object containing the data that was returned by the mutation.
- **`payload.errors`**: An array of any errors that occurred during the mutation's execution. If the mutation was successful, this array will be empty.
```typescript
import { onMutationExecuted } from "firebase-functions/dataconnect";
import { logger } from "firebase-functions";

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

    logger.info("Processing mutation with variables:", mutationVariables);
    logger.info("Mutation returned:", returnedData);

    // ... your custom logic here
  }
);
```

## Options / Props
### Auth context values
| **Mutation initiated by** | **authtype** | **authid** |
|---|---|---|
| Authenticated end user | `app_user` | Firebase Auth token UID |
| Unauthenticated end user | `unauthenticated` | empty |
| Admin SDK impersonating an end user | `app_user` | Firebase Auth token UID of the impersonated user |
| Admin SDK impersonating an unauthenticated request | `unauthenticated` | empty |
| Admin SDK with full permissions | `admin` | empty |
### Event attributes
| Attribute | Type | Description |
|---|---|---|
| `id` | `string` | A unique identifier for the event. |
| `source` | `string` | The connector resource that produced the event (for example, `//firebasedataconnect.googleapis.com/projects/*/locations/*/services/*/connectors/*`). |
| `specversion` | `string` | The `CloudEvents` specification version (e.g., "1.0"). |
| `type` | `string` | The type of the event: `google.firebase.dataconnect.connector.v1.mutationExecuted`. |
| `time` | `string` | The timestamp (ISO 8601 format) for when the event was produced. |
| `subject` | `string` | Optional. Extra information about the event context, like the operation name. |
| `params` | `object` | A map of captured path patterns. |
| `authType` | `string` | An enum representing the type of principal that triggered the event. |
| `authId` | `string` | A unique identifier of the principal that triggered the event. |
| `data` | `MutationEventData` | The payload of the SQL Connect event. |

## Notes
- The function region must match the SQL Connect service location; the default is `us-central1`.
- There is no "before" snapshot, so use event filters and make sure a mutation can never trigger itself.
- The table uses `unauthenticated`, but the `AuthType` type for SQL Connect events in `firebase-functions` 7.4.1 is `"app_user" | "admin" | "unknown"`, so comparing `event.authType` with `"unauthenticated"` is a TypeScript error.
- The payload of `event.data.payload.variables` can contain personal data; avoid logging it in production.
- Source: https://firebase.google.com/docs/functions/data-connect-events (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Retry asynchronous functions](./retries.md)
- [Cloud Firestore triggers](./firestore-events.md)
- [Realtime Database triggers](./database-events.md)
