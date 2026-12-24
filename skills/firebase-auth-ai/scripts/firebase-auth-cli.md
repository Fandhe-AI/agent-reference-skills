---
source: https://firebase.google.com/docs/auth/import-export-users-cli
---

# Firebase CLI: Authentication

Commands to configure sign-in providers and to import or export users.

## Configure providers

Set up the `auth` section of `firebase.json`:

```bash
firebase init auth
```

This changes the sign-in configuration of the deployed project. Confirm the project first.

```bash
firebase deploy --only auth
```

## Import users

This writes users to the project, and overwrites an existing user that has the same UID. Confirm the project and test with a small file first. The hash options depend on the algorithm; see [the reference](../references/auth/import-export-users-cli.md).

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

## Export users

The file contains personal data and password hashes. Keep it out of version control.

```bash
firebase auth:export ACCOUNT_FILE --format=FILE_FORMAT
```

## Notes

- Source: https://firebase.google.com/docs/auth/import-export-users-cli (retrieved 2026-12-23; import and export)
- Source: https://firebase.google.com/docs/auth/configure-providers-cli (retrieved 2026-12-23; providers)

## Related

- [Import and export users](../references/auth/import-export-users-cli.md)
- [Configure providers](../references/auth/configure-providers-cli.md)
