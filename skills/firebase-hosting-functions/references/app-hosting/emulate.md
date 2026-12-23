---
source: https://firebase.google.com/docs/app-hosting/emulate
---

# Test locally with the App Hosting emulator

The App Hosting emulator (part of the Local Emulator Suite) runs your web app locally with the environment variables and secrets of `apphosting.yaml`, overridden by `apphosting.emulator.yaml`. Other emulators you use are started before it.

## Signature / Usage

[Install the suite](../emulator-suite/install_and_configure.md), then select `App Hosting Emulator`:

```console
firebase init emulators
=== Emulators Setup
? Which Firebase emulators do you want to set up? Press Space to select emulators, then Enter to confirm your choices. (Press
<space> to select, <a> to toggle all, <i> to invert selection, and <enter> to proceed)
❯◯ App Hosting Emulator
 ◯ Firestore Emulator
 ◯ Database Emulator
 ◯ Hosting Emulator
 ◯ Pub/Sub Emulator
 ◯ Storage Emulator
 ◯ Eventarc Emulator
(Move up and down to reveal more choices)

? Specify your app's root directory relative to your project (./)

? The App Hosting emulator uses a file called apphosting.emulator.yaml to
override values in apphosting.yaml for local testing. This codebase does not
have one, would you like to create it? (Y/n)

? Which environment variables would you like to override? (Press <space> to
select, <a> to toggle all, <i> to invert selection, and <enter> to proceed)
❯◯ MEMCACHE_ADDR
 ◯ API_KEY

? What new value would you like for plaintext MEMCACHE_ADDR?

? What would you like to name the secret reference for API_KEY? (test-api-key)

? What new value would you like for secret TESTKEY [input is hidden]? [input is hidden]

? Your config has secret values. Please provide a comma-separated list of users
or groups who should have access to secrets for local development:

✔  Successfully set IAM bindings on secret test-api-key.
```

The flow asks for the app root directory (for [monorepos](./monorepos.md)), values to override, and who can read the secrets. The settings go into `firebase.json`; both keys are optional:

Adapted (not in the official docs): the `<command> [optional]` and `<path> [optional]` placeholders are replaced with example values so that the file is valid JSON.

```json
{
  "emulators": {
    "apphosting": {
      "startCommand": "npm run dev",
      "rootDirectory": "./"
    }
  }
}
```

Start all configured emulators:

```bash
firebase emulators:start
```

Secrets in `apphosting.emulator.yaml` are read at startup, so developers need access. Grant it to users or groups:

```bash
firebase apphosting:secrets:grantaccess test-api-key --emails my-team@my-company.com
```

If `start` times out for Angular, the dev server is probably on another port. Set `startCommand` to `ng serve` and set the port with `emulators.apphosting.port`, not with `--port` in the command:

```json
"emulators": {
    "apphosting": {
      "port": 5002,
      "rootDirectory": "./test-app",
      "startCommand": "ng serve"
    },
    "ui": {
      "enabled": true
    },
    ...
  }
```

## Options / Props

| `emulators.apphosting` key | Description |
| --- | --- |
| `startCommand` | Command that starts the app. Generated at initialization; if absent, the package manager's dev command |
| `rootDirectory` | App directory relative to `firebase.json`, for monorepos |
| `port` | Port of the app (default 5002) |
| `host` | Accepted by the schema, but `firebase-tools` 16.0.1 always uses the default host |

## Notes

- `apphosting.emulator.yaml` is meant to be committed. A variable that is a secret in `apphosting.yaml` must also be a secret there; unchanged secrets need no entry.
- The legacy `apphosting.local.yaml` can hold plaintext values for secrets (it avoids Secret Manager charges of $0.06 per extra secret per month). **Do not commit it.**
- Prefer Google Groups for secret access, and test-only keys without production data or real side effects. Rotate with `firebase apphosting:secrets:set`.
- JS SDK autoinit does not support pnpm in this emulator ([SDKs](./firebase-sdks.md)).
- Source: https://firebase.google.com/docs/app-hosting/emulate (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure a backend](./configure.md)
- [App Hosting emulator](../emulator-suite/use_app_hosting.md)
