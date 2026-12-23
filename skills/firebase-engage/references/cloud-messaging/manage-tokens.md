---
source: https://firebase.google.com/docs/cloud-messaging/manage-tokens
---

# Manage registrations (FIDs and registration tokens)

Best practices for storing, refreshing, pruning, and recovering FCM registrations.

## Signature / Usage

Delete a registration when FCM reports it as unregistered.

Adapted (not in the official docs): uses the Admin SDK modular API, checks `error.code` for the FID error code, rethrows other errors, and deletes the record in a transaction only if it still holds the failed FID.

```javascript
import { getMessaging } from 'firebase-admin/messaging';
import { getFirestore } from 'firebase-admin/firestore';

// Firebase Installation ID comes from the client FCM SDKs
const firebaseInstallationId = 'YOUR_FIREBASE_INSTALLATION_ID';

const message = {
    data: {
        // Information you want to send inside of notification
    },
    fid: firebaseInstallationId
};

// Send message to device with provided Firebase Installation ID
getMessaging().send(message)
.then((response) => {
    // Response is a message ID string.
})
.catch((error) => {
    // Delete registration for user if the Firebase Installation ID is not registered.
    if (error.code !== "messaging/installation-id-not-registered") {
        throw error;
    }
    // Get user ID from Firebase Auth or your own server
    const db = getFirestore();
    const ref = db.collection("fcmRegistrations").doc(user.uid);
    return db.runTransaction(async (tx) => {
        const doc = await tx.get(ref);
        // The app may have uploaded a new FID in the meantime; keep that one.
        if (doc.exists && doc.get("installationId") === firebaseInstallationId) {
            tx.delete(ref);
        }
    });
});
```

Remove registrations older than your staleness window with a daily scheduled function.

Adapted (not in the official docs): rewritten for 2nd gen `onSchedule` and the modular Admin Firestore API, awaits the deletions, skips records updated after the query, and compares against a Firestore `Timestamp`.

```javascript
const { onSchedule } = require('firebase-functions/v2/scheduler');
const { initializeApp } = require('firebase-admin/app');
const { getFirestore, Timestamp } = require('firebase-admin/firestore');

initializeApp();

const EXPIRATION_TIME = 1000 * 60 * 60 * 24 * 30;

exports.pruneRegistrations = onSchedule('every 24 hours', async (event) => {
  // Get all documents where the timestamp is not within the past month
  const staleRegistrationsResult = await getFirestore().collection('fcmRegistrations')
      .where("timestamp", "<", Timestamp.fromMillis(Date.now() - EXPIRATION_TIME))
      .get();
  // Delete devices with stale registrations
  const results = await Promise.allSettled(staleRegistrationsResult.docs.map(
      (doc) => doc.ref.delete({ lastUpdateTime: doc.updateTime })));
  const failed = results.filter((result) => result.status === 'rejected');
  if (failed.length > 0) {
    console.warn(failed.length + ' stale registrations were not deleted');
  }
});
```

## Options / Props

| Signal / rule | Description |
| --- | --- |
| Stale registration | Device not connected to FCM for over a month (default threshold; choose your own) |
| Android expiry | After 270 days of inactivity the registration is expired, garbage collected, and sends are rejected. Other platforms such as iOS rely on APNs and have no such expiry |
| `UNREGISTERED` (HTTP 404) | Invalid or expired registration; delete it |
| `INVALID_ARGUMENT` (HTTP 400) | Signals an invalid registration only if the payload is certainly valid |
| Timestamp | Store it with every upload of the FID, so the server knows when the app was last opened |
| Refresh (FID APIs) | No periodic job needed; upload the FID and the current time on every `onRegistered()`. On web, and wherever auto-initialization is off, call `register()` on every app startup |
| Refresh (deprecated token APIs) | Re-read and upload periodically (monthly is a good balance; no benefit more often than weekly) |

## Notes

- FCM is moving from registration tokens to FIDs; both are supported during the transition. Migration: [tokens to FIDs](https://firebase.google.com/docs/cloud-messaging/migrate/tokens-to-fids).
- Unsubscribe stale registrations from topics: resubscribe when the FID changes, and after your staleness window delete the FID-to-topic mapping with the Admin SDK.
- Deleted registrations cannot be restored and sends fail with `UNREGISTERED`. The app must get a new FID or token and resubscribe to topics. Active Android and Apple apps with auto-initialization usually recover within about seven days; on web only a `register()` (or `getToken()`) call refreshes it.
- A small, steady `UNREGISTERED` rate is normal; a sudden spike can indicate a bug, an unintended API call, or churn. Check backend jobs and IAM permissions.
- Before targeting an instance, check activity signals (Analytics, BigQuery, past failures, FID update within a month, and on Android the FCM Data API `droppedDeviceInactive`).
- Official example corrections (Admin SDK 14.7.0): the error property is `code`, not `errorCode`; a 404 for a `fid` target is surfaced as `messaging/installation-id-not-registered` and for a `token` target as `messaging/registration-token-not-registered` (use the latter if you send by token). The official page lists `INVALID_ARGUMENT` in a comment, but delete on it only when the payload is known to be valid.
- `user.uid` in the first example is a placeholder, as in the official snippet: look up the owner of the failed FID in your own records before deleting.
- The official pruning example uses the 1st gen `functions.pubsub.schedule` API, `admin.firestore()`, does not await the deletions, and compares a `Date.now()` number to a `serverTimestamp()` value. A broken duplicate fragment (`pruneTokens`) below it is not copied.
- Omitted: the Kotlin client examples (Android only); save the FID and a server timestamp in `fcmRegistrations`.
- Without `register()` on each startup, web clients never refresh the stored timestamp, and the pruning job above deletes registrations that still work.
- The examples store `installationId` and `timestamp` under the user ID, as the official Kotlin example does. That keeps one device per user; use one document per FID if a user can have several devices.
- `lastUpdateTime` makes the delete fail if the app refreshed the record after the query; such a rejection is expected and the next run checks the record again.
- Source: https://firebase.google.com/docs/cloud-messaging/manage-tokens (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Topic subscriptions](./manage-topic-subscriptions.md)
- [Error codes](./error-codes.md)
- [Message delivery reports](./understand-delivery.md)
