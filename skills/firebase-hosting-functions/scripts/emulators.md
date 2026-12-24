---
source: https://firebase.google.com/docs/emulator-suite/install_and_configure
---

# Run the Emulators

Commands for the Local Emulator Suite: set up, start, run a script, and keep data.

## Signature / Usage

### Set up

```bash
firebase init emulators
```

### Start

```bash
firebase emulators:start
firebase emulators:start --only functions,firestore
```

### Run a test script and stop

Adapted (not in the official docs): a `demo-` project, so that no real resources are used.

```bash
firebase emulators:exec --project demo-test --only functions,firestore "npm test"
```

### Keep data between runs

```bash
firebase emulators:start --import=./emulator-data --export-on-exit
```

Export while the emulators run:

```bash
firebase emulators:export ./emulator-data
```

### Debug functions

```bash
firebase emulators:start --inspect-functions
```

## Notes

- With a real project ID, products without a running emulator use **production** data.
- An export can contain test accounts with their passwords in plain text (the Auth emulator stores `passwordHash` as `fakeHash:salt=SALT:password=PASSWORD`). Do not commit it if it comes from real data.
- `--export-on-exit` replaces the earlier export in the directory.
- Source: https://firebase.google.com/docs/emulator-suite/install_and_configure (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Install and configure](../references/emulator-suite/install_and_configure.md)
- [Firebase CLI commands](../references/cli/commands.md)
