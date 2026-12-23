---
source: https://firebase.google.com/docs/emulator-suite/use_hosting
---

# Prototype with the Hosting emulator

Prototype static sites, web apps, and HTTPS functions locally without storage or access charges.

## Signature / Usage

```bash
firebase emulators:start
```

Open the URL that the CLI returns (usually `http://localhost:5000`) and refresh after changes. To reach it from other devices:

```json
"emulators": {
    // ...

    "hosting": {
      "port": 5000,
      "host": "0.0.0.0"
    }
  }
```

## Notes

- By default the app uses *real* project resources; connect it to [emulated ones](./connect_and_prototype.md) if you need that.
- `"host": "0.0.0.0"` exposes the emulator to every device that can reach the machine. Use it only on a trusted network.
- CI: the official page says that only the Hosting emulator requires login for `emulators:exec`; if you do not need it, exclude it with `--only`. `firebase-tools` 16.0.1 only warns when you are not logged in.
- `firebase login:ci` tokens, `--token`, and `FIREBASE_TOKEN` are deprecated in `firebase-tools` 16.0.1. Use a service account key with `GOOGLE_APPLICATION_CREDENTIALS`, kept in the CI secret store. The official instructions to put a token in the build script are omitted.
- Source: https://firebase.google.com/docs/emulator-suite/use_hosting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Test locally, preview, and deploy](../hosting/test-preview-deploy.md)
- [Install and configure the Local Emulator Suite](./install_and_configure.md)
