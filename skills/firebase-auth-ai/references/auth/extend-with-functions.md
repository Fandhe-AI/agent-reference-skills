---
source: https://firebase.google.com/docs/auth/extend-with-functions
---

# Extend Authentication with Cloud Functions

Trigger functions in response to the creation and deletion of Firebase Authentication user accounts, for example to send welcome and farewell emails. These 2nd gen background triggers are in **Preview**.

## Signature / Usage

`onUserCreated` and `onUserDeleted` come from the identity subpackage of `firebase-functions` (the official page names both `firebase-functions/identity` and `firebase-functions/v2/identity`).

### On user creation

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

### Trigger options and multi-tenancy

Pass an options object (`AuthOptions`) as the first argument.

Adapted (not in the official docs): load `IS_NOT_TENANT`, which the official snippet uses without loading it.

```javascript
const {IS_NOT_TENANT} = require("firebase-functions/identity");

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

    // Send a generic welcome email
    await sendWelcomeEmail(email, displayName);
  },
);
```

### User attributes

```javascript
const {uid, email, displayName} = event.data;
```

### On user deletion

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

## Options / Props

| Name | Description |
| --- | --- |
| `tenantId` | A tenant ID string or parameter (`defineString`) limits the trigger to that tenant; `IS_NOT_TENANT` limits it to the default project; omitted, it fires for all tenants and default project users |
| `region`, `concurrency`, `cpu`, `memory`, `timeoutSeconds`, `minInstances`, `maxInstances`, `secrets` | Standard 2nd gen options |
| `event.data` | The created or deleted user (`UserRecord`) |
| `event.id`, `event.type`, `event.time`, `event.subject`, `event.project`, `event.tenantId` | Event metadata |

## Notes

- Source: https://firebase.google.com/docs/auth/extend-with-functions (retrieved 2026-12-23)
- **Preview**: the triggers may change in backward-incompatible ways or have limited support, and are not subject to any SLA or deprecation policy.
- User creation events fire when a user creates an email and password account, signs in for the first time with a federated provider, is created with the Admin SDK, or starts a new anonymous session. They do not fire for a first sign-in with a custom token.
- Deleting multiple users at once with the Admin SDK (`deleteUsers([uid1, uid2])`) fires no deletion events; delete users one at a time if you need them.
- Event delivery is at-least-once (Eventarc), so make functions idempotent, for example by checking that the welcome email wasn't already sent.
- Instances handle concurrent requests (80 by default when CPU is 1 or more); don't rely on mutable global state.
- To test 2nd gen Authentication triggers in the Emulator Suite, use `firebase-tools` 15.34.1 or later.
- `event.type` is for example `google.firebase.auth.user.v2.created` or `google.firebase.auth.user.v2.deleted`. 1st gen compatibility destructuring (`const { user, context } = event;`) is supported for migration.
- `./utils/myEmailService` is your own module, and `EMAIL_API_KEY` is a secret managed with `defineSecret`.
- These triggers run after the event. To block or modify sign-up and sign-in, use [blocking functions](./extend-with-blocking-functions.md).
- Adapted: the multi-tenancy snippet uses `IS_NOT_TENANT` without loading it; `firebase-functions` 7.4.1 exports it from the identity subpackage.

## Related

- [Blocking functions](./extend-with-blocking-functions.md)
- [Users in Firebase projects](./users.md)
