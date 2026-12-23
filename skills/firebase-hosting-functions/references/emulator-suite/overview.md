---
source: https://firebase.google.com/docs/emulator-suite
---

# Firebase Local Emulator Suite

The Local Emulator Suite runs local emulators of Firebase services so you can prototype and test without touching production data: Cloud Firestore, Realtime Database, Cloud Storage for Firebase, Authentication, Hosting, Cloud Functions (beta), Pub/Sub (beta), and Extensions (beta), with a UI.

## Signature / Usage

Set up the emulators that you want:

Snippet taken from https://firebase.google.com/docs/emulator-suite/install_and_configure
```bash
firebase init emulators
```

The Functions emulator supports HTTP, callable, and background functions triggered by Firestore, Realtime Database, Storage, Authentication, and Pub/Sub. Firestore, Realtime Database, and Storage emulators include Security Rules emulation. Uses include unit tests with the Test SDK (Node.js, mocha), integration tests through SDK and REST calls, manual testing, and evaluating Extensions while limiting billing cost.

Other tools: the [Functions shell](../functions/local-shell.md), [unit testing](../functions/unit-testing.md), and the console [Rules Playground](https://firebase.google.com/docs/rules/simulator).

## Options / Props

| Client | Firestore | Realtime Database | Storage | Auth | Functions | Pub/Sub |
| --- | --- | --- | --- | --- | --- | --- |
| Web SDK | Yes | Yes | Yes | Yes | Yes | N/A |
| Node.js Admin SDK | Yes | Yes | Yes | Yes | N/A | Yes |

## Notes

- The emulators are not self-hosted versions of Firebase: they are built for accuracy, not performance or security, and must not be used in production.
- When an emulator is not running or not configured, the app still talks to production services. Use a `demo-` project ID to avoid that ([Firestore emulator](./connect_firestore.md)).
- Source: https://firebase.google.com/docs/emulator-suite (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Install and configure the Local Emulator Suite](./install_and_configure.md)
- [Connect your app and prototype](./connect_and_prototype.md)
