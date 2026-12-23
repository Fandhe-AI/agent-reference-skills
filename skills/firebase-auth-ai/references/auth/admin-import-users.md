---
source: https://firebase.google.com/docs/auth/admin/import-users
---

# Import Users (Admin SDK)

Bulk import users from another authentication system or Firebase project with `importUsers()`, including password hashes, OAuth providers, and custom claims.

## Signature / Usage

Build up to 1000 records per call:

```javascript
// Up to 1000 users can be imported at once.
const userImportRecords = [
  {
    uid: 'uid1',
    email: 'user1@example.com',
    passwordHash: Buffer.from('passwordHash1'),
    passwordSalt: Buffer.from('salt1'),
  },
  {
    uid: 'uid2',
    email: 'user2@example.com',
    passwordHash: Buffer.from('passwordHash2'),
    passwordSalt: Buffer.from('salt2'),
  },
  //...
];
```

Specify the hash algorithm so users can sign in; on successful sign-in Firebase re-hashes the password with its own algorithm. The result reports failures per user.

```javascript
getAuth()
  .importUsers(userImportRecords, {
    hash: {
      algorithm: 'HMAC_SHA256',
      key: Buffer.from('secretKey'),
    },
  })
  .then((userImportResult) => {
    // The number of successful imports is determined via: userImportResult.successCount.
    // The number of failed imports is determined via: userImportResult.failureCount.
    // To get the error details.
    userImportResult.errors.forEach((indexedError) => {
      // The corresponding user that failed to upload.
      console.log(
        'Error ' + indexedError.index,
        ' failed to import: ',
        indexedError.error
      );
    });
  })
  .catch((error) => {
    // Some unrecoverable error occurred that prevented the operation from running.
  });
```

### Firebase scrypt (migrating from another Firebase project)

Get the project's parameters from **Security > Authentication > Users > Password Hash Parameters**.

```javascript
getAuth()
  .importUsers(
    [
      {
        uid: 'some-uid',
        email: 'user@example.com',
        // Must be provided in a byte buffer.
        passwordHash: Buffer.from('base64-password-hash', 'base64'),
        // Must be provided in a byte buffer.
        passwordSalt: Buffer.from('base64-salt', 'base64'),
      },
    ],
    {
      hash: {
        algorithm: 'SCRYPT',
        // All the parameters below can be obtained from the Firebase Console's users section.
        // Must be provided in a byte buffer.
        key: Buffer.from('base64-secret', 'base64'),
        saltSeparator: Buffer.from('base64SaltSeparator', 'base64'),
        rounds: 8,
        memoryCost: 14,
      },
    }
  )
  .then((results) => {
    results.errors.forEach((indexedError) => {
      console.log(`Error importing user ${indexedError.index}`);
    });
  })
  .catch((error) => {
    console.log('Error importing users :', error);
  });
```

### Users without passwords

For phone, custom token, or OAuth users, omit the hash options.

```javascript
getAuth()
  .importUsers([
    {
      uid: 'some-uid',
      displayName: 'John Doe',
      email: 'johndoe@gmail.com',
      photoURL: 'http://www.example.com/12345678/photo.png',
      emailVerified: true,
      phoneNumber: '+11234567890',
      // Set this user as admin.
      customClaims: { admin: true },
      // User with Google provider.
      providerData: [
        {
          uid: 'google-uid',
          email: 'johndoe@gmail.com',
          displayName: 'John Doe',
          photoURL: 'http://www.example.com/12345678/photo.png',
          providerId: 'google.com',
        },
      ],
    },
  ])
  .then((results) => {
    results.errors.forEach((indexedError) => {
      console.log(`Error importing user ${indexedError.index}`);
    });
  })
  .catch((error) => {
    console.log('Error importing users :', error);
  });
```

## Options / Props

`hash` options by algorithm. Pass `key`, `saltSeparator`, `passwordHash`, and `passwordSalt` as byte buffers.

| Algorithm | Parameters |
| --- | --- |
| `SCRYPT` (modified Firebase scrypt) | `key` (signer key), `saltSeparator` (optional), `rounds`, `memoryCost` |
| `STANDARD_SCRYPT` | `memoryCost`, `parallelization`, `blockSize` (normally 8), `derivedKeyLength` |
| `HMAC_MD5`, `HMAC_SHA1`, `HMAC_SHA256`, `HMAC_SHA512` | `key` |
| `MD5` | `rounds` 0 to 8192 |
| `SHA1`, `SHA256`, `SHA512` | `rounds` 1 to 8192 (1 for a single hash) |
| `PBKDF_SHA1`, `PBKDF2_SHA256` | `rounds` 0 to 120000 |
| `BCRYPT` | No parameters and no per-user salt |

## Notes

- Source: https://firebase.google.com/docs/auth/admin/import-users (retrieved 2026-12-23)
- Argon2 hashes are currently supported only by the Admin Java SDK.
- No duplicate checking is done for speed. Importing an existing `uid` **replaces** that user; a duplicated `email` or other field creates an additional user. Ensure unique fields are unique.
- The whole list is attempted even if some users fail.
- In `providerData`, `uid` is the ID at the provider (for example Google), not the Firebase `uid`.
- The Firebase CLI offers `auth:import` for file-based imports: [import and export users with the CLI](./import-export-users-cli.md)

## Related

- [Manage users](./admin-manage-users.md)
