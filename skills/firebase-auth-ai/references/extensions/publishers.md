---
source: https://firebase.google.com/docs/extensions/publishers
---

# Build an extension (overview)

An extension performs tasks in response to HTTP requests or events from Firebase and Google products. Authors combine Cloud Functions code, metadata, and documentation, then install it in their own project or publish it to the Extensions Hub.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but after that date you can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration. Extension users: see [Migrate as a user](./users-migrate.md). Extension authors: see [Migrate as a publisher](./publishers-migrate.md).

## Signature / Usage

Parts of an extension: Cloud Functions code (JavaScript or TypeScript), metadata that describes the extension, and documentation that helps users configure and use it.

```text
example-extension
├── functions
│   ├── integration-tests
│   │   ├── extensions
│   │   │   └── example-extension.env
│   │   ├── firebase.json
│   │   └── integration-test.spec.js
│   ├── index.js
│   └── package.json
├── README.md
├── PREINSTALL.md
├── POSTINSTALL.md
├── CHANGELOG.md
├── icon.png
└── extension.yaml
```

- `functions/`: the code that runs in response to triggers.
- `extension.yaml`: metadata such as triggers, IAM access roles, and user-configurable parameters.
- `PREINSTALL.md`, `POSTINSTALL.md`, `CHANGELOG.md`: the minimum documentation. An icon is also recommended. The console, CLI, and Extensions Hub display these files.

## Options / Props

| Trigger source | Detail |
| --- | --- |
| Manual | HTTP triggers (any service that supports webhooks); callable functions (called from iOS, Android, or web client SDKs) |
| Analytics | Analytics logs an event |
| App Distribution | An alert is triggered |
| Authentication | Users create and delete accounts |
| Cloud Firestore | Documents are created, updated, or deleted |
| Cloud Storage | Objects are uploaded, archived, or deleted |
| Crashlytics, Performance Monitoring, Test Lab | An alert is triggered |
| Realtime Database | Data is created, updated, or deleted |
| Remote Config | A parameter is updated |
| Cloud Pub/Sub | Events posted to a configurable topic |
| Cloud Scheduler | Functions that run on a set schedule |
| Cloud Tasks | Queued functions, used for install, update, and reconfigure lifecycle events |
| Eventarc | Events published to a configurable channel; an extension can also publish its own events for user functions |

## Notes

- Source: https://firebase.google.com/docs/extensions/publishers (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- A triggered function can use any Firebase or Google Cloud service that has a [supported IAM role](./publishers-access.md), third-party or custom services with a web API, and most JavaScript libraries (for example TensorFlow.js and Express.js).
- Topic guides: [functions](./publishers-functions.md), [parameters](./publishers-parameters.md), [access](./publishers-access.md), [lifecycle events](./publishers-lifecycle-events.md), [user hooks](./publishers-user-hooks.md), [user documentation](./publishers-user-documentation.md), [publishing](./publishers-upload-and-publish.md), and the [extension.yaml reference](https://firebase.google.com/docs/extensions/reference/extension-yaml).

## Related

- [Get started tutorial](./publishers-get-started.md)
- [Migrate as a publisher](./publishers-migrate.md)
- [Firebase Extensions overview](./overview.md)
