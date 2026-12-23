---
source: https://firebase.google.com/docs/cli
---

# Setup commands

Install the SDKs and the Firebase CLI, choose a project, and deploy functions.

## Signature / Usage

### Install

```bash
npm install firebase
```

```bash
npm install firebase-admin --save
```

```bash
npm install -g firebase-tools
```

### Sign in and choose a project

```bash
firebase login
```

```bash
firebase projects:list
```

```bash
firebase use PROJECT_ID
```

### Credentials for the Admin SDK outside Google Cloud

```bash
export GOOGLE_APPLICATION_CREDENTIALS="KEY_FILE_PATH"
```

### Functions for alerts and events

Store a value in Secret Manager. The command asks for the value:

```bash
firebase functions:secrets:set DISCORD_WEBHOOK_URL
```

Deploy one function:

```bash
firebase deploy --only functions:FUNCTION_NAME
```

## Notes

- This skill was checked against `firebase` 13.5.1, `firebase-admin` 14.7.0, `firebase-functions` 7.4.1, and `firebase-tools` 16.0.1.
- `firebase use` applies to the current directory. Check the active project before a command that publishes or deletes.
- Keep the key file out of the repository. On Google Cloud no key file is needed.
- The commands were compared with the `firebase-tools` 16.0.1 source but not run.
- Source: https://firebase.google.com/docs/cli (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/admin/setup (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Web push sample](../samples/web-push-with-fcm.md)
- [Remote Config commands](./remote-config.md)
