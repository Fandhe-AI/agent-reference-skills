---
source: https://firebase.google.com/docs/emulator-suite/use_extensions
---

# Evaluate extensions with the Extensions emulator

Run the functions of a Firebase extension locally before you install it in a project. The emulator is in beta.

## Signature / Usage

> [!IMPORTANT]
> `firebase-tools` 16.0.1 marks most `ext:*` commands (not, for example, `ext:uninstall` or `ext:migrate`) as deprecated. Commands such as `ext:install` warn: "Firebase Extensions will shut down on March 31, 2027. We recommend migrating active instances to function kits." Do not start new work with extensions.

1. Add the extension to the local manifest. The command asks for the parameters, and saves them in `firebase.json` and `extensions/`. It does not deploy.

   Adapted (not in the official docs): the `--local` flag is removed. It is deprecated in `firebase-tools` 16.0.1, because `ext:install` always writes to the manifest.

   ```bash
   firebase ext:install firebase/firestore-send-email
   ```

2. Start the suite. It downloads the extension source to `~/.cache/firebase/extensions`.

   ```bash
   firebase emulators:start
   ```

3. Trigger the extension: add data in the Emulator UI, or connect your app to the emulators.

For CI, run a script that writes the test data.

Adapted (not in the official docs): `./` is added, because the command runs in a shell, which does not search the current directory.

```bash
firebase emulators:exec ./my-test.sh
```

## Options / Props

| Trigger type | Extensions emulator |
| --- | --- |
| HTTP requests | Supported |
| Eventarc custom events | Supported |
| Firestore, Realtime Database, Storage, Authentication, Pub/Sub | Supported, with the emulator of that product |
| Other types | Not supported; install the extension in a test project |

## Notes

- An extension can call Google Cloud APIs that have no emulator. Those calls reach **live services** and can cost money. Read the description of the extension first, and use a demo project (`demo-` prefix) ([project types](./connect_auth.md)).
- A later `firebase deploy` installs the extensions that are in `firebase.json`. Remove the entry when you only wanted to evaluate it.
- IAM is not replicated. The emulator uses the account on your machine.
- `firebase ext:migrate` migrates an instance to a function kit; see the [shutdown and migration information](https://firebase.google.com/docs/extensions/faq-and-troubleshooting).
- Source: https://firebase.google.com/docs/emulator-suite/use_extensions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Connect the Cloud Functions emulator](./connect_functions.md)
- [Custom event triggers](../functions/custom-events.md)
- [Firebase CLI reference](../cli/overview.md)
