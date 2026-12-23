---
source: https://firebase.google.com/docs/app-hosting/get-started
---

# Get started with App Hosting

Connect a GitHub repository with a Next.js (13.5.x+) or Angular (18.2.x+) app and deploy on every commit to the live branch.

## Signature / Usage

In the Firebase console, go to **Hosting & Serverless > App Hosting** and click **Get started** (or **Create backend**). The CLI alternative is:

Snippet taken from https://firebase.google.com/docs/app-hosting/configure
```bash
firebase apphosting:backends:create --project PROJECT_ID
```

Without an app of your own, fork [apphosting-adapters](https://github.com/firebase/apphosting-adapters) and use `/starters/nextjs/basic` or `/starters/angular/basic`.

Steps in the console: upgrade to Blaze if prompted, choose the primary region, connect GitHub and pick the repository, set the settings below, then **Finish and deploy**. The URL has the form `backend-id--project-id.us-central1.hosted.app` and can take about five minutes to work. Then push a change to the live branch to start a new rollout, and watch it in the console.

## Options / Props

| Setting | Description |
| --- | --- |
| Root directory | Directory of the app, usually where `package.json` is (default `/`) |
| Live branch | Branch deployed to the live URL, for example `main` |
| Automatic rollouts | Enabled by default |
| Backend name | Name of the backend |
| Runtime | The newest recommended Node.js version is preselected; [ABIU](./frameworks-tooling.md) is on by default, choose "Not specified" to opt out |
| Web app | Create a new Firebase web app |

## Notes

- The official page starts with a prompt to paste into an AI coding agent. It is not included here.
- To deploy without a GitHub connection, see [Alternative ways to deploy](./alt-deploy.md).
- Source: https://firebase.google.com/docs/app-hosting/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure a backend](./configure.md)
- [Manage rollouts and releases](./rollouts.md)
- [Connect a custom domain](./custom-domain.md)
