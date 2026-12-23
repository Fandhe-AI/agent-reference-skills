---
source: https://firebase.google.com/docs/auth/import-export-users-cli
---

# Import and Export Users with the Firebase CLI

Import user accounts from CSV or JSON files with `firebase auth:import`, and export them with `firebase auth:export`.

## Signature / Usage

Get your project's password hash parameters from **Security > Authentication > Users** (menu above the list). For example:

```text
hash_config {
  algorithm: SCRYPT,
  base64_signer_key: <...sensitive...>,
  base64_salt_separator: <...sensitive...>,
  rounds: 8,
  mem_cost: 14,
}
```

### auth:import

```bash
firebase auth:import ACCOUNT_FILE      \
    --hash-algo=HASH_ALGORITHM         \
    --hash-key=KEY                     \
    --salt-separator=SALT_SEPARATOR    \
    --rounds=ROUNDS                    \
    --mem-cost=MEM_COST                \
    --parallelization=PARALLELIZATION  \
    --block-size=BLOCK_SIZE            \
    --dk-len=DK_LEN                    \
    --hash-input-order=HASH_INPUT_ORDER
```

### auth:export

```bash
firebase auth:export ACCOUNT_FILE --format=FILE_FORMAT
```

### JSON file format

Adapted (not in the official docs): add the two missing commas.

```text
{
  "users": [
    {
      "localId": UID,
      "email": EMAIL_ADDRESS,
      "emailVerified": EMAIL_VERIFIED,
      "passwordHash": BASE64_ENCODED_PASSWORD_HASH,
      "salt": BASE64_ENCODED_PASSWORD_SALT,
      "displayName": NAME,
      "photoUrl": PHOTO_URL,
      "createdAt": CREATED_AT_IN_MILLIS,
      "lastSignedInAt": LAST_SIGNEDIN_AT_IN_MILLIS,
      "phoneNumber": PHONE_NUMBER,
      "providerUserInfo": [
        {
          "providerId": PROVIDER_ID,
          "rawId": PROVIDER_UID,
          "email":  PROVIDER_EMAIL,
          "displayName": PROVIDER_NAME,
          "photoUrl": PROVIDER_PHOTO_URL
        },
        ...
      ]
    },
    ...
  ]
}
```

`PROVIDER_ID` is one of `google.com`, `facebook.com`, `github.com`, or `twitter.com`.

### CSV line example

```text
111, test@test.org, false, Jlf7onfLbzqPNFP/1pqhx6fQF/w=, c2FsdC0x, Test User, http://photo.com/123, , , , , 123, test@test.org, Test FB User, http://photo.com/456, , , , , , , , , 1486324027000, 1486324027000
```

## Options / Props

| Parameter | Description |
| --- | --- |
| `hash-algo` | Required to import password fields: `BCRYPT`, `SCRYPT`, `STANDARD_SCRYPT`, `HMAC_SHA512`, `HMAC_SHA256`, `HMAC_SHA1`, `HMAC_MD5`, `MD5`, `SHA512`, `SHA256`, `SHA1`, `PBKDF_SHA1`, `PBKDF2_SHA256` |
| `hash-key` | Base64 key; required for `SCRYPT` and the `HMAC_*` algorithms |
| `salt-separator` | Base64 salt separator; optional |
| `rounds` | Required for `SCRYPT`, `MD5`, `SHA512`, `SHA256`, `SHA1`, `PBKDF_SHA1`, `PBKDF2_SHA256` |
| `mem-cost` | Memory cost for `SCRYPT`, or CPU/memory cost for `STANDARD_SCRYPT` |
| `parallelization`, `block-size`, `dk-len` | Required for `STANDARD_SCRYPT` (`block-size` is normally 8) |
| `hash-input-order` | `SALT_FIRST` or `PASSWORD_FIRST`, for the `SHA*`, `MD5`, and `HMAC_*` algorithms |
| `--format` (export) | `csv` or `json`; ignored if the file name has that extension |

CSV columns, in order:

| Columns | Fields |
| --- | --- |
| 1 to 7 | UID (required), Email, Email Verified, Password Hash, Password Salt, Name, Photo URL |
| 8 to 11 | Google ID, Email, Display Name, Photo URL |
| 12 to 15 | Facebook ID, Email, Display Name, Photo URL |
| 16 to 19 | Twitter ID, Email, Display Name, Photo URL |
| 20 to 23 | GitHub ID, Email, Display Name, Photo URL |
| 24 to 26 | Creation time, last sign-in time (epoch milliseconds), phone number |

## Notes

- Source: https://firebase.google.com/docs/auth/import-export-users-cli (retrieved 2026-12-23)
- The hash parameters are sensitive. Don't commit them or print them in logs, and delete exported files (they contain password hashes) when you no longer need them.
- An account imported with an existing UID overwrites that account. UIDs must be unique across the project.
- Leave an empty field (any number of spaces) for each unspecified optional CSV value. Password hash and salt are base64 strings and require the Editor or Owner role.
- `SCRYPT` is Firebase's modified scrypt and `STANDARD_SCRYPT` is the standard algorithm. Specify `SCRYPT` when migrating between Firebase projects.
- `auth:export` exports only scrypt password hashes; other accounts have empty `passwordHash` and `salt`. Imported users are re-hashed with scrypt when they first sign in.
- `auth:export` writes standard Base64, while the Admin SDK `listUsers` returns URL-safe Base64. Before importing `listUsers` data, use a CLI version that accepts URL-safe Base64 or convert `-` to `+` and `_` to `/`.
- The JSON block shows the format, not a valid file: the placeholders need values, and this page adds the commas that the official block omits after `EMAIL_ADDRESS` and after `PHONE_NUMBER`.
- You can also import users with the [Admin SDK](./admin-import-users.md), without intermediate files.

## Related

- [Import users (Admin SDK)](./admin-import-users.md)
- [Manage users](./web-manage-users.md)
