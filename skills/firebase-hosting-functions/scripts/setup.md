---
source: https://firebase.google.com/docs/cli
---

# Set Up the CLI, a Project, and SDKs

Commands to install the Firebase CLI, sign in, connect a directory to a project, and install the SDKs.

## Signature / Usage

### Install and sign in

```bash
npm install -g firebase-tools
firebase login
firebase projects:list
```

### Connect the directory to a project

```bash
firebase init
firebase use --add
firebase use
```

If you run `firebase init` again for a service, it overwrites the section of that service in `firebase.json` with the default configuration. Commit or back up `firebase.json` and rules files first.

### Install the SDKs

Web app:

```bash
npm install firebase
```

Server:

```bash
npm install firebase-admin --save
```

### Show the web configuration

```bash
firebase apps:list WEB
firebase apps:sdkconfig WEB APP_ID
```

## Notes

- `firebase use` without arguments shows the active project. Check it before every deployment.
- In CI, use Application Default Credentials, not `firebase login:ci`, which is deprecated.
- Source: https://firebase.google.com/docs/cli (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Firebase CLI](../references/cli/overview.md)
- [Web setup](../references/web-setup/setup.md)
- [Admin SDK setup](../references/admin-setup/setup.md)
