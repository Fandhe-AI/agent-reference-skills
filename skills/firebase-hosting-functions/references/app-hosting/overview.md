---
source: https://firebase.google.com/docs/app-hosting
---

# Firebase App Hosting

App Hosting streamlines building and deploying dynamic web apps, with GitHub integration and integration with Authentication, Cloud Firestore, Firebase AI Logic, and other Firebase products. It has preconfigured support for Next.js and Angular and broader support for other web frameworks. It requires the Blaze pricing plan.

## Signature / Usage

Create a backend from the Firebase console, or with the CLI:

Snippet taken from https://firebase.google.com/docs/app-hosting/configure
```bash
firebase apphosting:backends:create --project PROJECT_ID
```

Flow:

1. Authorize and install the Firebase GitHub app on your repository.
2. Create a backend with a repository and a live branch. A default rollout policy sends 100% of traffic to a new version when you push to that branch.
3. On a commit, Developer Connect notifies App Hosting, which creates a build. Cloud Build (with Google Cloud buildpacks) detects the framework and produces a container, stored in Artifact Registry.
4. App Hosting adds a Cloud Run revision, and after it is verified healthy, moves all new requests to it.
5. Requests go through Google Cloud Load Balancer with Cloud CDN; uncached requests reach the Cloud Run service.

## Options / Props

| Capability | Description |
| --- | --- |
| GitHub integration | A git commit is enough to roll out a new version |
| Google Cloud backing | Builds with Cloud Build, serves on Cloud Run, caches in Cloud CDN, keeps secrets in Cloud Secret Manager; Google Cloud Terms of Service apply |
| Console integration | Monitor builds and rollouts, read logs and metrics, add a custom domain, trigger rollouts |

## Notes

- The backend has a free subdomain, and every push to the live branch starts a rollout by default. Protect the live branch accordingly.
- Source: https://firebase.google.com/docs/app-hosting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started with App Hosting](./get-started.md)
- [About App Hosting](./about-app-hosting.md)
- [App Hosting and other serverless products](./product-comparison.md)
