---
source: https://firebase.google.com/docs/app-hosting/product-comparison
---

# App Hosting and other serverless products

App Hosting is one of several serverless options. It manages the full stack, from CDN to server-side rendering, for modern framework-based web apps.

## Signature / Usage

Firebase Hosting deploys static content from the CLI:

Snippet taken from https://firebase.google.com/docs/hosting/quickstart
```bash
firebase deploy --only hosting
```

App Hosting starts by creating a backend:

Snippet taken from https://firebase.google.com/docs/app-hosting/configure
```bash
firebase apphosting:backends:create --project PROJECT_ID
```

- **Cloud Run**: backend services in containers with maximum configurability.
- **Cloud Run functions**: single-purpose, event-driven functions.
- **Cloud Functions for Firebase**: like Cloud Run functions, with easier integration with Firebase products.
- **App Hosting**: framework-based web apps with SSR or generative AI features.
- **Firebase Hosting**: static sites and single-page apps.

## Options / Props

| Feature | Hosting | App Hosting |
| --- | --- | --- |
| Automatic deployment of server-rendered apps | Experimental | Yes |
| Request timeout | 1m | 5m |
| Cache timeout | 1hr | 1hr |
| Stale-While-Revalidate | No | Yes |
| Terms of Service | [Firebase](https://firebase.google.com/terms) | [Cloud](https://cloud.google.com/terms) |
| Static content origin replicas | 3 | N/A |
| Dynamic content regions | 3 | 6 |
| Continuous deployment | [Limited](../hosting/github-integration.md) | Built-in |
| Build process | Local environment | Reproducible environment |
| Preview content | [Yes](../hosting/test-preview-deploy.md) | No |
| Fault tolerance | Global outage | Regional outage |
| Emulator | Yes | Yes |

## Notes

- App Hosting is not a drop-in replacement for Firebase Hosting. For a static site or single-page app, Hosting may be better for cost and performance.
- Apps deployed to Hosting with the CLI frameworks experiment are recommended to move to App Hosting.
- Cloud Run, Cloud Run functions, Cloud Functions for Firebase, and App Hosting need a billing account and have a no-cost tier. Hosting has a no-cost tier without a billing account.
- Source: https://firebase.google.com/docs/app-hosting/product-comparison (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Firebase App Hosting](./overview.md)
- [App Hosting costs](./costs.md)
- [Serve dynamic content and host microservices](../hosting/serverless-overview.md)
