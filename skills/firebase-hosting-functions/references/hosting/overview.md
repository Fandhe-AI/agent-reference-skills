---
source: https://firebase.google.com/docs/hosting
---

# Firebase Hosting

Firebase Hosting is production-grade web content hosting: static files and single-page apps on a global CDN, with dynamic content through Cloud Functions or Cloud Run.

## Signature / Usage

Though Firebase Hosting is optimized for static and
single-page web apps, you can also [pair Firebase Hosting with
Cloud Functions or Cloud Run](https://firebase.google.com/docs/hosting/serverless-overview) to
build and host dynamic content and microservices on Firebase.

### How does it work?

Using the [Firebase CLI](https://firebase.google.com/docs/cli), you deploy files from local directories
on your computer to our Hosting servers. Beyond serving static content, you
can use Cloud Functions for Firebase or Cloud Run to
[serve dynamic content and host microservices](https://firebase.google.com/docs/hosting/serverless-overview)
on your sites. All content is
served over an SSL connection from the closest edge server on our global CDN.

For serving your content, Firebase offers several domain and subdomain options:

- By default, every Firebase project has subdomains at no cost on the `web.app` and `firebaseapp.com` domains. These two sites serve the same deployed content and configuration.
- You can [create multiple sites](./multisites.md) if you have related sites and apps that serve different content but share the same Firebase project resources.
- You can [connect your own domain name](./custom-domain.md) to a Firebase-hosted site.

Firebase automatically provisions SSL certificates for all your domains.

### Implementation path

1. Install the [Firebase CLI](https://firebase.google.com/docs/cli).
2. Add your static assets to a local project directory and run `firebase init` to connect it to a Firebase project.
3. Optionally view, test, and share changes: `firebase emulators:start` emulates locally, and `firebase hosting:channel:deploy` deploys to a temporary preview URL.
4. Run `firebase deploy` to release. You can roll back with one click in the Firebase console.
5. Optionally link the site to a [Firebase Web App](https://firebase.google.com/docs/web/setup) to use Google Analytics and Performance Monitoring.

Snippet taken from https://firebase.google.com/docs/hosting/quickstart

```
firebase init hosting
```

Snippet taken from https://firebase.google.com/docs/hosting/quickstart
```
firebase deploy --only hosting
```

## Options / Props

| Capability | Description |
|---|---|
| Serve content over a secure connection | Zero-configuration SSL is built into Firebase Hosting, so content is always delivered securely. |
| Deliver content fast | Each file that you upload is cached on SSDs at CDN edges around the world and served as gzip or Brotli. We auto-select the best compression method for your content. No matter where your users are, the content is delivered fast. |
| Emulate and even share your changes before going live | View and test your changes on a locally hosted URL and interact with an emulated backend. Share your changes with teammates using temporary preview URLs. Hosting also provides a [GitHub integration](./github-integration.md) for easy iterations of your previewed content. |
| Deploy new versions with one command | Using the Firebase CLI, you can get your app up and running in seconds. Command line tools let you add deployment targets into your build process. And if you need to undo the deploy, Hosting provides one-click rollbacks. |

## Notes

- Corrected: the official "Key capabilities" table has no header row; `Capability` / `Description` is added.
- The default Hosting site is not necessarily created with a new project; see [FAQ and troubleshooting](./faq-and-troubleshooting.md).
- The official page also carries a promotion for AI agent tooling, which is not included here.
- Source: https://firebase.google.com/docs/hosting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started with Firebase Hosting](./quickstart.md)
- [Hosting use cases](./use-cases.md)
- [Configure hosting behavior](./full-config.md)
