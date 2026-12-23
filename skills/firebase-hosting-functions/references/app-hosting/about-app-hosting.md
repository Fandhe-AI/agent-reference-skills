---
source: https://firebase.google.com/docs/app-hosting/about-app-hosting
---

# About App Hosting

How App Hosting builds, deploys, and serves an app.

## Signature / Usage

A backend is created with the CLI (or the console):

Snippet taken from https://firebase.google.com/docs/app-hosting/configure
```bash
firebase apphosting:backends:create --project PROJECT_ID
```

- **Backend**: the managed resources that build and run your web app.
- **Build**: a revision of the app, typically tied to a git commit. It is built in Cloud Build and deployed to Cloud Run with 0% of traffic.
- **Rollout**: making a build serve traffic.
- **Live branch**: the GitHub branch deployed to the live URL.

Repository integration uses [Developer Connect](https://cloud.google.com/developer-connect/docs/overview). During backend creation you grant it the Secret Manager Admin role, authorize the Firebase GitHub app for the repository, and it stores a GitHub token in Secret Manager. Do not modify or delete that token. App Hosting also reports rollout status through GitHub checks.

At build and run time, the Admin SDK can be initialized with Application Default Credentials; see [Integrate Firebase SDKs](./firebase-sdks.md). Preconfigured support covers Next.js 13.5.x and higher and Angular 18.2.x and higher ([versions](./frameworks-tooling.md)); other frameworks work if they produce the [output bundle](https://github.com/firebase/apphosting-adapters#app-hosting-output-bundle).

## Options / Props

| Primary region | Location |
| --- | --- |
| `us-central1` | Iowa |
| `us-east4` | N. Virginia |
| `us-east5` | Columbus |
| `asia-east1` | Taiwan |
| `asia-southeast1` | Singapore |
| `europe-west4` | Netherlands |

## Notes

- Uncached content is served from the primary region, so place it close to users and data.
- The default service account `firebase-app-hosting-compute@PROJECT_ID.iam.gserviceaccount.com` applies to all backends and has minimal permissions for building, running, monitoring, and Admin SDK access. Add only the roles that the app needs (for example, `roles/aiplatform.user` for Vertex AI). See [App Hosting roles](https://firebase.google.com/docs/projects/iam/roles-predefined-product#app-hosting).
- Source: https://firebase.google.com/docs/app-hosting/about-app-hosting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [The build process](./build.md)
- [Configure a backend](./configure.md)
- [Firebase App Hosting](./overview.md)
