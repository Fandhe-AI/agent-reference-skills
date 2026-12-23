---
source: https://docs.expo.dev/eas/simulators/reference/security-and-data/
---

# Security and data

Account roles control who creates and reads sessions; secret URLs and tokens give direct access to the device.

> **Warning**: anyone with a controller token, preview token, public link, or artifact download URL can use it without further checks.

## Signature / Usage

Add the dotenv file that holds the session token to `.gitignore`, and check `EXPO_TOKEN` handling in CI. A private preview link has this form:

```text
https://expo.dev/accounts/<account>/projects/<project>/simulator-sessions/<session-id>/preview
```

## Options / Props

| Action | Role |
| --- | --- |
| Start or stop | Runner or higher |
| Delete a finished session | Developer or higher |
| View sessions | any role that can view the project, including View Only |

| Secret | Access |
| --- | --- |
| Controller token (`.env.eas-simulator`, `remoteConfig`, expo.dev page) | control while the session runs |
| Preview token (`webPreviewToken`) | can build a public link, even for private-link sessions |
| Artifact `downloadUrl` | download without login (redirect signed for one hour) |
| Metro tunnel URL | fetch the JavaScript bundle while running |

## Notes

- A View Only member can read a running session's controller tokens. Use a robot user with Runner for automation; sessions stop if the starting user is deleted.
- `eas simulator:get` and the GraphQL API still return stored connection details after stop, but the endpoints no longer exist. If a token leaks, stop the session.
- Retention: job logs 30 days after creation, artifacts 30 days after upload; deleting a session or project removes them. One artifact up to about 5 GiB.
- Without local egress, traffic exits from Expo infrastructure.
- Source: https://docs.expo.dev/eas/simulators/reference/security-and-data/ (docs/pages/eas/simulators/reference/security-and-data.mdx at main commit 6c77f16, retrieved 2026-12-23).
- Source: https://docs.expo.dev/eas/simulators/how-it-works/security-model/ (docs/pages/eas/simulators/how-it-works/security-model.mdx at main commit 6c77f16, retrieved 2026-12-23).

## Related

- [Share and embed](./share-and-embed.md)
- [Sessions and billing](./sessions-and-billing.md)
