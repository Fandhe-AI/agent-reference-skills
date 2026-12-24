---
source: https://firebase.google.com/docs/hosting/serverless-overview
---

# Serve dynamic content and host microservices

Firebase Hosting can direct HTTPS requests to Cloud Functions for Firebase or to containerized apps on Cloud Run.

## Signature / Usage

- [Cloud Functions for Firebase](./functions.md): write and deploy a function that Hosting triggers for matching requests.
- [Cloud Run](./cloud-run.md): deploy an application packaged in a container image and direct requests to it.

A `rewrites` entry in `firebase.json` connects a URL pattern to a function.

Snippet taken from https://firebase.google.com/docs/hosting/functions
Corrected: the missing comma after `"region": "us-central1"` in the official sample is added.
```json
"hosting": {
  // ...

  // Add the "rewrites" attribute within "hosting"
  "rewrites": [ {
    "source": "/bigben",
    "function": {
      "functionId": "bigben",
      "region": "us-central1",  // optional (see note below)
      "pinTag": true            // optional (see note below)
    }
  } ]
}
```

Use cases:

- Serve dynamic content: for example, point `/blog/<blog-post-id>` to a function that reads the post from a database.
- Build REST APIs: serve the site at `/` and send `/api` requests to a microservice.
- Cache dynamic content on the CDN ([cache behavior](./manage-cache.md)), which can also reduce execution cost.
- Prerender single-page apps to create dynamic `meta` tags for SEO and social sharing.

Co-locate the backend with the Hosting servers in `us-west1`, `us-central1`, `us-east1`, `europe-west1`, or `asia-east1`.

## Options / Props

| Consideration | Cloud Functions for Firebase | Cloud Run |
| --- | --- | --- |
| Setup | The Firebase CLI bundles initializing, building, and deploying into single commands | Containers are more customizable; setup, build, and deploy are discrete steps |
| Runtime environment | Node.js or Python; you can [choose the version](../functions/manage-functions.md) | You specify it when [building the container](./cloud-run.md) |
| Languages and frameworks | JavaScript, TypeScript, and Python, including web frameworks such as Express.js | Any language that Dockerfiles support |
| Timeout for a Hosting request | 60 seconds | 60 seconds |
| Concurrency | 2nd gen functions with at least 1 CPU can handle concurrent requests (default 80) | Up to 1,000 concurrent requests per container instance |
| Billing | Cloud Functions usage; no-cost quota, but a Cloud Billing account is required | Cloud Run usage plus container image storage; no-cost quota, but a Cloud Billing account is required |

## Notes

- Hosting applies a 60-second request timeout even though Cloud Functions and Cloud Run allow longer ones. A longer request gets HTTP `504`.
- Associating a Cloud Billing account with a Spark plan project upgrades it to the Blaze plan automatically.
- Corrected: the official table says Cloud Functions handles "1 request per function instance (no concurrency per instance)". That is the 1st gen behavior; 2nd gen supports concurrency, see [Manage functions](../functions/manage-functions.md).
- Corrected: the official table lists only Node.js, JavaScript, and TypeScript for Cloud Functions; `firebase-tools` 16.0.1 also deploys Python functions.
- Corrected: the official table names Container Registry storage for Cloud Run. Container Registry is shut down as of March 18, 2025 (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr); images are stored in Artifact Registry.
- Corrected: the official page recommends "the preview of" App Hosting. The [App Hosting documentation](../app-hosting/overview.md) does not describe it as a preview. Use App Hosting for full-stack Next.js or Angular apps with server-side rendering.
- Corrected: the `rewrites` sample, taken from [Serve dynamic content with Cloud Functions](https://firebase.google.com/docs/hosting/functions), lacks the comma after `"region": "us-central1"` there.
- Source: https://firebase.google.com/docs/hosting/serverless-overview (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Serve dynamic content with Cloud Functions](./functions.md)
- [Serve dynamic content with Cloud Run](./cloud-run.md)
- [App Hosting and other serverless products](../app-hosting/product-comparison.md)
