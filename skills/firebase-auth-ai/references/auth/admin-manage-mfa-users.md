---
source: https://firebase.google.com/docs/auth/admin/manage-mfa-users
---

# Manage Multi-Factor Users (Admin SDK)

Read and modify enrolled second factors with the Admin Node.js SDK (other Admin SDK languages are not supported). MFA requires upgrading to [Firebase Authentication with Identity Platform](https://firebase.google.com/docs/auth#identity-platform).

## Signature / Usage

Enrolled factors are on `userRecord.multiFactor.enrolledFactors` of a record from `getUser()` or `getUserByEmail()`.

List users and their second factors:

Adapted (not in the official docs): replaced the removed `admin.auth()` with `getAuth()`.

```javascript
getAuth().listUsers(1000, nextPageToken)
  .then((listUsersResult) => {
    listUsersResult.users.forEach((userRecord) => {
      // Multi-factor enrolled users second factors can be retrieved via:
      if (userRecord.multiFactor) {
        userRecord.multiFactor.enrolledFactors.forEach((enrolledFactor) => {
          console.log(userRecord.uid, enrolledFactor.toJSON());
        });
      }
    });
  })
  .catch((error) => {
    console.log('Error listing users:', error);
  });
```

Create a user with second factors:

Adapted (not in the official docs): replaced the removed `admin.auth()` with `getAuth()`.

```javascript
getAuth().createUser({
  uid: '123456789',
  email: 'user@example.com',
  emailVerified: true,
  password: 'password',
  multiFactor: {
    enrolledFactors: [
      // When creating users with phone second factors, the uid and
      // enrollmentTime should not be specified. These will be provisioned by
      // the Auth server.
      // Primary second factor.
      {
        phoneNumber: '+16505550001',
        displayName: 'Corp phone',
        factorId: 'phone',
      },
      // Backup second factor.
      {
        phoneNumber: '+16505550002',
        displayName: 'Personal phone',
        factorId: 'phone'
      },
    ],
  },
})
.then((userRecord) => {
  console.log(userRecord.multiFactor.enrolledFactors);
})
.catch((error) => {
  console.log(error);
});
```

Updating `enrolledFactors` replaces all current factors:

Adapted (not in the official docs): replaced `admin.auth()` with `getAuth()` and fixed the syntax error `updateUser(uid: '123456789', {`.

```javascript
getAuth().updateUser('123456789', {
  multiFactor: {
    enrolledFactors: [
      {
        // uid will be auto-generated.
        phoneNumber: '+16505550003',
        displayName: 'Spouse\'s phone',
        factorId: 'phone',
      },
      {
        // uid can also be specified. This is useful if a new second factor is added and an
        // existing enrolled second factor is kept unmodified.
        uid: 'existing-enrolled-mfa-uid',
        phoneNumber: '+16505550004',
        displayName: 'Personal phone',
        factorId: 'phone',
      },
      {
        phoneNumber: '+16505550005',
        displayName: 'Backup phone',
        factorId: 'phone',
        // Enrollment time can also be explicitly specified.
        enrollmentTime: new Date().toUTCString(),
      },
    ],
  },
})
.then((userRecord) => {
  console.log(userRecord.multiFactor.enrolledFactors);
})
.catch((error) => {
  console.log(error);
});
```

To add a factor and keep the existing ones, look the user up first:

Adapted (not in the official docs): replaced the removed `admin.auth()` with `getAuth()`.

```javascript
function enrollSecondFactor(userId, secondFactorPhoneNumber, secondFactorDisplayName) {
  return getAuth().getUser(userId)
    .then((userRecord) => {
      const updatedList = (userRecord.multiFactor &&
        userRecord.multiFactor.toJSON().enrolledFactors) || [];
      updatedList.push({
        phoneNumber: secondFactorPhoneNumber,
        displayName: secondFactorDisplayName,
        factorId: 'phone',
      });
      return getAuth().updateUser(userRecord.uid, {
        multiFactor: {
          enrolledFactors: updatedList,
        },
      });
    })
    .catch((error) => {
      console.log(error);
    });
}
```

Unenroll all factors with `null` or an empty array:

Adapted (not in the official docs): replaced `admin.auth()` with `getAuth()` and fixed the same syntax error.

```javascript
getAuth().updateUser('123456789', {
  multiFactor: {
    enrolledFactors: null,
  },
})
.then((userRecord) => {
  console.log(userRecord.multiFactor);
})
.catch((error) => {
  console.log(error);
});
```

## Options / Props

| Field | Description |
| --- | --- |
| `uid` | Factor ID. Do not set it when creating a user; on update, keep it to preserve a factor |
| `phoneNumber` | Phone number of the SMS factor |
| `displayName` | Label shown to the user |
| `factorId` | `'phone'` in these examples |
| `enrollmentTime` | UTC string; provisioned by the server on create |

## Notes

- Source: https://firebase.google.com/docs/auth/admin/manage-mfa-users (retrieved 2026-12-23)
- New users with second factors need `emailVerified: true` and a supported first factor. At most 5 second factors per user.
- `listUsers` returns batches ordered by `uid` (default and maximum 1000) with a `pageToken` until done.
- `updateUser(uid, properties)` is the signature; `firebase-admin` 14.0.0 removed the legacy `admin.*` namespace ([release notes](https://firebase.google.com/support/release-notes/admin/node)).
- Adapted: `updateUser(uid: '123456789', {` in the official examples is a syntax error.

## Related

- [TOTP MFA (Web)](./web-totp-mfa.md)
- [Manage users](./admin-manage-users.md)
