---
source: https://firebase.google.com/docs/hosting/use-cases
---

# Firebase Hosting use cases

What you can host with Firebase Hosting and which features support production workflows.

## Signature / Usage

### What can you host?

- **Single-page web apps, marketing websites, and static and dynamic assets**: static assets are served from SSD-backed storage and a global CDN, and you can [cache dynamic content](./manage-cache.md) on the CDN. All sites get an SSL certificate at no cost.
- **Microservices, APIs, and forms**: pair Hosting with [Cloud Functions](./functions.md) (for example with Express.js) or [Cloud Run](./cloud-run.md). A deep integration with [Cloud Firestore](https://firebase.google.com/docs/firestore) supports real-time forms and web apps.

### Production workflows and sites

- View and test changes locally with emulated backend resources, share temporary preview URLs, and deploy from pull requests with the [GitHub integration](./github-integration.md).
- [Multiple sites](./multisites.md) in one project each have their own content, configuration, and domains, and share the project's resources.
- [Link to Cloud Logging](https://firebase.google.com/docs/hosting/web-request-logs-and-metrics) to view, filter, chart, and export the CDN web request logs of each site.
- Automate continuous deployment with [Cloud Build](https://cloud.google.com/cloud-build/). For full-stack Next.js or Angular apps, see [Firebase App Hosting](https://firebase.google.com/docs/app-hosting).
- Build custom workflows with the [Hosting REST API](./api-deploy.md) or the [`firebase-tools` Node.js module](https://github.com/firebase/firebase-tools).

### Customize

Custom [404 pages, rewrites, headers, and caching](./full-config.md), and [localized content](./i18n-rewrites.md).

Snippet taken from https://firebase.google.com/docs/hosting/full-config
```
"hosting": {
  // ...

  // Serves index.html for requests to files or directories that do not exist
  "rewrites": [ {
    "source": "**",
    "destination": "/index.html"
  } ]
}
```

### Restrict access and counter DDoS attacks

With Express.js middleware you can add custom logic, such as access management by IP or protection from denial-of-service attacks, to your microservices, APIs, and other HTTPS endpoints.

## Notes

- The snippet is a fragment of `firebase.json`, the typical rewrite for a single-page app.
- Middleware runs only for requests that reach your function or container. Static files are served directly from Hosting and are public.
- The official page also lists deploying from the web-based IDEs StackBlitz and Glitch and calls App Hosting a "preview". These are omitted or not repeated here because they were not verified against the current state of those products.
- Source: https://firebase.google.com/docs/hosting/use-cases (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Firebase Hosting](./overview.md)
- [Serve dynamic content with Cloud Functions](./functions.md)
- [Serve dynamic content with Cloud Run](./cloud-run.md)
