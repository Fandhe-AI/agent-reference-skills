---
source: https://firebase.google.com/docs/hosting/quickstart
---

# Get started with Firebase Hosting

Install the Firebase CLI, initialize Hosting in a local directory, and deploy to the `web.app` and `firebaseapp.com` subdomains.

## Signature / Usage

You need a [Firebase project](https://firebase.google.com/docs/web/setup) and the [Firebase CLI](https://firebase.google.com/docs/cli#install_the_firebase_cli).

### Initialize your project

Run from the root of your local project directory:

```
firebase init hosting
```

During initialization:

1. **Select a Firebase project** to connect to your local project directory. It becomes the "default" project; add others with [project aliases](https://firebase.google.com/docs/cli#project_aliases).
2. **Specify the public root directory** (default `public`), which contains all publicly served static files. Firebase creates the directory, `index.html`, and `404.html` if they are missing. You can [change it later](./full-config.md) in `firebase.json`.
3. **Choose a configuration for your site.** For a one-page app, Firebase adds [rewrite configurations](./full-config.md) for you.

If the CLI detects an SSR web framework such as Next.js or Angular Universal, it may recommend [Firebase App Hosting](https://firebase.google.com/docs/app-hosting); you can continue with Hosting (classic) for static-only deploys.

Initialization adds a `firebase.json` configuration file ([reference](./full-config.md)) and a `.firebaserc` file that stores your project aliases.

### Deploy to your site

```
firebase deploy --only hosting
```

To also [deploy other resources](https://firebase.google.com/docs/cli#partial_deploys), use a comma-separated list (for example, `--only hosting,functions`). The command deploys to:

- `PROJECT_ID.web.app`
- `PROJECT_ID.firebaseapp.com`

See [test and preview deploys](https://firebase.google.com/docs/hosting/test-preview-deploy). Before launch, set up [budget alerts](https://firebase.google.com/docs/projects/billing/budget-alerts), monitor usage, and review the [launch checklist](https://firebase.google.com/support/guides/launch-checklist).

## Notes

- `PROJECT_ID.web.app` assumes that the default site ID equals the project ID, which is not guaranteed for sites created automatically; see [FAQ and troubleshooting](./faq-and-troubleshooting.md).
- Deploying publishes every file in the public directory that `ignore` does not exclude. Do not put keys or `.env` files there.
- The official page's section with a prompt to paste into an AI assistant is not included.
- Source: https://firebase.google.com/docs/hosting/quickstart (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure hosting behavior](./full-config.md)
- [Connect a custom domain](./custom-domain.md)
- [Manage channels, releases, and versions](./manage-hosting-resources.md)
