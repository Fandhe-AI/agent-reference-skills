---
source: https://firebase.google.com/docs/auth/admin/manage-users
---

# Manage Users (Admin SDK)

Create, look up, update, delete, and list users from a trusted server, without client-side rate limits or the user's password. Requires a service account.

## Signature / Usage

Look up by `uid`, or with `getUserByEmail(email)` and `getUserByPhoneNumber(phoneNumber)`:

Adapted (not in the official docs): log only the UID, not the whole user record.
```javascript
getAuth()
  .getUser(uid)
  .then((userRecord) => {
    // See the UserRecord reference doc for the contents of userRecord.
    console.log(`Successfully fetched user data: ${userRecord.uid}`);
  })
  .catch((error) => {
    console.log('Error fetching user data:', error);
  });
```

Look up up to 100 mixed identifiers at once:

Adapted (not in the official docs): log only the UID, not the whole user record.
```javascript
getAuth()
  .getUsers([
    { uid: 'uid1' },
    { email: 'user2@example.com' },
    { phoneNumber: '+15555550003' },
    { providerId: 'google.com', providerUid: 'google_uid4' },
  ])
  .then((getUsersResult) => {
    console.log('Successfully fetched user data:');
    getUsersResult.users.forEach((userRecord) => {
      console.log(userRecord.uid);
    });

    console.log('Unable to find users corresponding to these identifiers:');
    getUsersResult.notFound.forEach((userIdentifier) => {
      console.log(userIdentifier);
    });
  })
  .catch((error) => {
    console.log('Error fetching user data:', error);
  });
```

Create (pass `uid` to choose your own ID):

```javascript
getAuth()
  .createUser({
    email: 'user@example.com',
    emailVerified: false,
    phoneNumber: '+11234567890',
    password: 'secretPassword',
    displayName: 'John Doe',
    photoURL: 'http://www.example.com/12345678/photo.png',
    disabled: false,
  })
  .then((userRecord) => {
    // See the UserRecord reference doc for the contents of userRecord.
    console.log('Successfully created new user:', userRecord.uid);
  })
  .catch((error) => {
    console.log('Error creating new user:', error);
  });
```

Update:

Adapted (not in the official docs): log only the UID, not the whole user record.
```javascript
getAuth()
  .updateUser(uid, {
    email: 'modifiedUser@example.com',
    phoneNumber: '+11234567890',
    emailVerified: true,
    password: 'newPassword',
    displayName: 'Jane Doe',
    photoURL: 'http://www.example.com/12345678/photo.png',
    disabled: true,
  })
  .then((userRecord) => {
    // See the UserRecord reference doc for the contents of userRecord.
    console.log('Successfully updated user', userRecord.uid);
  })
  .catch((error) => {
    console.log('Error updating user:', error);
  });
```

Delete one user, or many at once:

```javascript
getAuth()
  .deleteUser(uid)
  .then(() => {
    console.log('Successfully deleted user');
  })
  .catch((error) => {
    console.log('Error deleting user:', error);
  });
```

```javascript
getAuth()
  .deleteUsers([uid1, uid2, uid3])
  .then((deleteUsersResult) => {
    console.log(`Successfully deleted ${deleteUsersResult.successCount} users`);
    console.log(`Failed to delete ${deleteUsersResult.failureCount} users`);
    deleteUsersResult.errors.forEach((err) => {
      console.log(err.error.toJSON());
    });
  })
  .catch((error) => {
    console.log('Error deleting users:', error);
  });
```

List all users:

Adapted (not in the official docs): log only the UID, not the whole user record.
```javascript
const listAllUsers = (nextPageToken) => {
  // List batch of users, 1000 at a time.
  getAuth()
    .listUsers(1000, nextPageToken)
    .then((listUsersResult) => {
      listUsersResult.users.forEach((userRecord) => {
        console.log('user', userRecord.uid);
      });
      if (listUsersResult.pageToken) {
        // List next batch of users.
        listAllUsers(listUsersResult.pageToken);
      }
    })
    .catch((error) => {
      console.log('Error listing users:', error);
    });
};
// Start listing users from the beginning, 1000 at a time.
listAllUsers();
```

## Options / Props

`createUser` properties (all optional) and `updateUser` properties (omitted ones stay unchanged):

| Property | Type | Description |
| --- | --- | --- |
| `uid` | string | Create only. 1 to 128 characters; random if omitted |
| `email` | string | Valid email address |
| `emailVerified` | boolean | Default `false` on create |
| `phoneNumber` | string \| `null` | E.164. `null` clears it (update) |
| `password` | string | Raw password, at least 6 characters |
| `displayName` | string \| `null` | `null` clears it (update) |
| `photoURL` | string \| `null` | Valid URL. `null` clears it (update) |
| `disabled` | boolean | Default `false` on create |

## Notes

- Source: https://firebase.google.com/docs/auth/admin/manage-users (retrieved 2026-12-23)
- Operations throw on failure; see [errors](./admin-errors.md).
- `getUserByEmail` searches only the top-level email, not provider-specific emails.
- `deleteUsers(uids)` does not trigger `onDelete()` Cloud Functions handlers; delete one at a time if you need the events.
- Listed users include `passwordHash` / `passwordSalt` (URL-safe Base64) only if the caller has `firebaseauth.configs.getHashConfig`. Decode them with a URL-safe decoder for `importUsers`; the CLI `auth:export` uses standard Base64. Grant the permission through a custom IAM role, never through `Editor`.
- Adapted: the official examples log whole `UserRecord` objects, which can include `passwordHash` / `passwordSalt` and personal data; they log only the UID here.

## Related

- [Import users](./admin-import-users.md)
- [Manage MFA users](./admin-manage-mfa-users.md)
