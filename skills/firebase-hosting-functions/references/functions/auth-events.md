---
source: https://firebase.google.com/docs/functions/auth-events
---

# Authentication triggers

Run functions when Firebase Authentication user accounts are created or deleted, for example to send welcome and farewell emails.

## Signature / Usage

> [!WARNING]
> **Preview:** The triggers described here are in a **Preview** release. The functionality might change in backward-incompatible ways or have limited support, and is not subject to any SLA or deprecation policy.

### Trigger a function on user creation

Use the [`onUserCreated`](https://firebase.google.com/docs/reference/functions/2nd-gen/node/firebase-functions.identity#identityonusercreated) event handler from the `firebase-functions/v2/identity` subpackage (also exported as `firebase-functions/identity`):

```javascript
const {onUserCreated} = require("firebase-functions/identity");
const {defineSecret} = require("firebase-functions/params");
const {logger} = require("firebase-functions");
const {sendWelcomeEmail} = require("./utils/myEmailService");

const emailApiKey = defineSecret("EMAIL_API_KEY");

exports.newUserWelcome = onUserCreated(
  {secrets: [emailApiKey]},
  async (event) => {
    const {uid, email, displayName} = event.data;

    if (!email) {
      logger.log(`User ${uid} does not have an email address.`);
      return;
    }

    await sendWelcomeEmail(email, displayName);
  },
);
```

Authentication accounts trigger user creation events when:

- A user creates an email account and password.
- A user signs in for the first time using a federated identity provider.
- The developer creates an account using the Admin SDK.
- A user signs in to a new anonymous auth session for the first time.

A Cloud Functions event is *not* triggered when a user signs in for the first time using a custom token.

### Configure trigger options and multi-tenancy

Pass an options object (`AuthOptions`) as the first parameter. With [Identity Platform multi-tenancy](https://cloud.google.com/identity-platform/docs/multi-tenancy), scope the trigger with `tenantId`:

Adapted (not in the official docs): the imports and the secret definition that the snippet needs, including `IS_NOT_TENANT`, are added, and users without an email address are skipped.
```javascript
const {onUserCreated, IS_NOT_TENANT} = require("firebase-functions/identity");
const {defineSecret} = require("firebase-functions/params");
const {sendWelcomeEmail} = require("./utils/myEmailService");

const emailApiKey = defineSecret("EMAIL_API_KEY");

/**
 * Sends a welcome email scoped to a specific tenant in Identity Platform.
 */
exports.sendWelcomeEmailToTenant = onUserCreated(
  {
    secrets: [emailApiKey],
    // Only trigger when a user is a member of this tenant
    tenantId: "my-tenant-id",
  },
  async (event) => {
    const {email, displayName} = event.data;
    if (!email) return;
    // Customize the email for this tenant
    await sendWelcomeEmail(email, displayName, event.tenantId);
  },
);
/**
 * Sends a welcome email only to users not associated with any tenant.
 */
exports.sendWelcomeEmailNoTenant = onUserCreated(
  {
    secrets: [emailApiKey],
    // Only trigger when a user is NOT a member of a tenant
    tenantId: IS_NOT_TENANT,
  },
  async (event) => {
    const {email, displayName} = event.data;
    if (!email) return;

    // Send a generic welcome email
    await sendWelcomeEmail(email, displayName);
  },
);
```

- **Default project (no tenant)**: set `tenantId` to `IS_NOT_TENANT`.
- **Specific tenant**: provide the full tenant ID string, or a parameterized value (`defineString`).
- **All tenants and users**: omit `tenantId`.

`onUserCreated` and `onUserDeleted` accept the options below in addition to the standard 2nd gen options.

### Trigger a function on user deletion

Use the [`onUserDeleted`](https://firebase.google.com/docs/reference/functions/2nd-gen/node/firebase-functions.identity#identityonuserdeleted) event handler:

```javascript
const {onUserDeleted} = require("firebase-functions/identity");
const {defineSecret} = require("firebase-functions/params");
const {logger} = require("firebase-functions");
const {sendGoodbyeEmail} = require("./utils/myEmailService");

const emailApiKey = defineSecret("EMAIL_API_KEY");

exports.deletedUserFarewell = onUserDeleted(
  {secrets: [emailApiKey]},
  async (event) => {
    const {uid, email, displayName} = event.data;
    if (!email) {
      logger.log(`User ${uid} does not have an email address.`);
      return;
    }

    await sendGoodbyeEmail(email, displayName);
  },
);
```

It takes the same options as `onUserCreated`, such as `{ tenantId: IS_NOT_TENANT }`.

> [!CAUTION]
> **Caution:** Deleting multiple users at once using the Firebase Admin SDK (`getAuth().deleteUsers([uid1, uid2])`) doesn't fire user deletion events. Delete users one at a time if you want `onUserDeleted` to fire for each user.

### Trigger blocking functions

With Firebase Authentication with Identity Platform, [blocking functions](./auth-blocking-events.md) execute custom code synchronously and can prevent a user from registering or signing in, or update the user's information and claims. The triggers on this page run asynchronously after the event.

### Best practices for 2nd gen triggers

When implementing 2nd gen authentication triggers, keep the following best
practices in mind:

- **Account for concurrency**: Cloud Functions (2nd gen) instances process concurrent requests (defaulting to 80 concurrent requests when CPU ≥ 1). Ensure that your function doesn't rely on global mutable state between concurrent executions.
- **Design for idempotency**: Event delivery in 2nd gen is at-least-once using Eventarc. Ensure that your functions are idempotent; for example, verify that a welcome email hasn't already been sent or a database entry initialized before performing side effects.
- **Scope multi-tenant functions** : If your app uses Identity Platform multi-tenancy, verify whether your functions should handle events across all tenants or only specific ones. Use `IS_NOT_TENANT` (`tenantId: IS_NOT_TENANT` in Node.js) to prevent tenant users from triggering functions intended only for the primary project.
- **Manage regions and resource allocation** : Specify the function location (`region`) to minimize network latency between your authentication provider and your function execution environment.
- **Use Firebase CLI v15.34.1 or later for local emulation** : When testing 2nd gen Authentication triggers locally with the Firebase Local Emulator Suite, use `firebase-tools` version `15.34.1` or later to ensure the Auth Emulator emits the 2nd gen CloudEvent payload format.

## Options / Props

| Option | Description |
|---|---|
| `tenantId` | Tenant ID string, parameterized value, or `IS_NOT_TENANT`. |
| `region`, `concurrency`, `cpu`, `memory`, `timeoutSeconds` | Standard 2nd gen runtime options. |
| `minInstances`, `maxInstances`, `secrets` | Standard 2nd gen runtime options. |

| Event field | Description |
|---|---|
| `event.data` | The [`UserRecord`](https://firebase.google.com/docs/reference/admin/node/firebase-admin.auth.userrecord) of the user, for example `uid`, `email`, `displayName`. |
| `event.id` | A unique identifier for the event. |
| `event.type` | Such as `google.firebase.auth.user.v2.created` or `google.firebase.auth.user.v2.deleted`. |
| `event.time` | When the event occurred (ISO 8601 string). |
| `event.subject` | The resource subject that the event relates to. |
| `event.project` | The Google Cloud project ID. |
| `event.tenantId` | The Identity Platform tenant ID of the user, if applicable. |

## Notes

- `email` and `displayName` are optional: anonymous and phone users have no email address.
- 2nd gen also supports 1st gen compatibility destructuring (`const { user, context } = event;`); see [Upgrade 1st gen functions](./2nd-gen-upgrade.md).
- Delivery is at-least-once: before sending an email or writing data, record `event.id` or the `uid` so that a redelivery does not repeat the side effect.
- The trigger types are marked `@beta` in `firebase-functions` 7.4.1.
- `sendWelcomeEmail` and `sendGoodbyeEmail` are placeholders for your mail service (`./utils/myEmailService`). `EMAIL_API_KEY` is the name of a secret, not a value.
- Adapted: the official text writes `admin.auth().deleteUsers()`; the modular Admin SDK uses `getAuth()` from `firebase-admin/auth`.
- Source: https://firebase.google.com/docs/functions/auth-events (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Auth blocking triggers](./auth-blocking-events.md)
- [Configure your environment](./config-env.md)
- [Run functions locally](./local-emulator.md)
- [Cloud Functions use cases](./use-cases.md)
