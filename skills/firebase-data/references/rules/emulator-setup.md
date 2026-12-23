---
source: https://firebase.google.com/docs/rules/emulator-setup
---

# Set up the emulators for rules tests

Install the Firebase CLI and configure the Local Emulator Suite, then start the emulator for the product under test. It runs during all tests.

## Signature / Usage

```bash
firebase emulators:start --only firestore
```

```bash
firebase emulators:start --only database
```

```bash
firebase emulators:start --only storage
```

## Options / Props

| `--only` value | Emulator |
| --- | --- |
| `firestore` | Cloud Firestore |
| `database` | Realtime Database |
| `storage` | Cloud Storage |

## Notes

- Some Firebase emulators are in Preview: they may change incompatibly and have no SLA or deprecation policy.
- Source: https://firebase.google.com/docs/rules/emulator-setup (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Unit tests](./unit-tests.md)
- [Emulator reports](./emulator-reports.md)
