---
source: https://firebase.google.com/docs/hosting/cloud-run
---

# Serve dynamic content with Cloud Run

Deploy a containerized app to Cloud Run and direct Firebase Hosting requests to it with a `run` rewrite.

## Signature / Usage

### Before you begin

Cloud Run requires a [Cloud Billing account](https://cloud.google.com/billing/docs/how-to/manage-billing-account) on the project; associating one with a Spark project upgrades it to Blaze. Enable the [Cloud Run API](https://console.cloud.google.com/apis/library/run.googleapis.com?project=_), [install and initialize](https://cloud.google.com/sdk/docs/) the Cloud SDK, and check the configured project:

```
gcloud config list
```

### Write the sample application (Node.js)

```
mkdir helloworld-nodejs
```

```
cd helloworld-nodejs
```

`package.json`:

```javascript
{
  "name": "knative-serving-helloworld",
  "version": "1.0.0",
  "description": "Simple hello world sample in Node",
  "main": "index.js",
  "scripts": {
    "start": "node index.js",
    "check": "node --check index.js"
  },
  "engines": {
    "node": ">=24"
  },
  "author": "",
  "license": "Apache-2.0",
  "dependencies": {
    "express": "^5.3.0"
  }
}
```

`index.js`:

```javascript
const express = require('express');
const app = express();

app.get('/', (req, res) => {
  console.log('Hello world received a request.');

  const target = process.env.TARGET || 'World';
  res.send(`Hello ${target}!\n`);
});

const port = process.env.PORT || 8080;
app.listen(port, () => {
  console.log('Hello world listening on port', port);
});
```

The server listens on the port defined by the `PORT` environment variable.

### Containerize and upload to Artifact Registry

Create a `Dockerfile` in the same directory:

Adapted (not in the official docs): the base image is Node.js 24, matching the LTS version that the comment names, and the fence language is `dockerfile`.
```dockerfile
# Use the official lightweight Node.js 24 LTS image.
# https://hub.docker.com/_/node
FROM node:24-bookworm-slim

# Create and change to the app directory.
WORKDIR /usr/src/app

# Copy application dependency manifests to the container image.
# A wildcard is used to ensure both package.json AND package-lock.json are copied.
# Copying this separately prevents re-running npm ci on every code change.
COPY package*.json ./

# Install production dependencies.
RUN npm ci --omit=dev

# Copy local code to the container image.
COPY . ./

# Run the web service on container startup.
CMD [ "node", "index.js" ]
```

Adapted (not in the official docs): `npm install` creates the `package-lock.json` that `npm ci` requires. Run it in the sample directory before the build.
```bash
npm install
```

Build the image with Cloud Build from the directory that contains the Dockerfile:

```
gcloud builds submit --tag gcr.io/PROJECT_ID/helloworld
```

### Deploy to Cloud Run

```
gcloud run deploy --image gcr.io/PROJECT_ID/helloworld
```

When prompted, select a region (for example `us-central1`), confirm the service name (for example `helloworld`), and decide on [unauthenticated invocations](https://cloud.google.com/run/docs/securing/authenticating#public): a public website or API rewritten by Hosting needs `Y`. The command prints the service URL. Note the region and service name for the rewrite, and consider a [maximum instance limit](https://cloud.google.com/run/docs/about-instance-autoscaling#max-instances) to prevent unexpected scaling.

### Direct Hosting requests to your container

> [!CAUTION]
> **Cloud Run ingress requirements:** native `firebase.json` rewrites to Cloud Run require the service's Ingress setting to be **All**. With **Internal** or **Internal and Cloud Load Balancing**, rewrites fail with `403 Forbidden`. For restricted ingress, route through a [Global External Application Load Balancer](https://cloud.google.com/load-balancing/docs/https) with a [Serverless NEG](https://cloud.google.com/load-balancing/docs/negs/serverless-neg-concepts), where Cloud Run limits responses to 32 MB.

Add the rewrite under the `hosting` section of `firebase.json`, then deploy:

```
"hosting": {
  // ...

  // Add the "rewrites" attribute within "hosting"
  "rewrites": [ {
    "source": "/helloworld",
    "run": {
      "serviceId": "helloworld",  // "service name" (from when you deployed the container image)
      "region": "us-central1",    // optional (if omitted, default is us-central1)
      "pinTag": true              // optional (see note below)
    }
  } ]
}
```

```
firebase deploy --only hosting
```

The container is then reachable at your `web.app` and `firebaseapp.com` subdomains and custom domains, at the rewritten path (for example `PROJECT_ID.web.app/helloworld`). Supported methods are `GET`, `POST`, `HEAD`, `PUT`, `DELETE`, `PATCH`, and `OPTIONS`; others like `REPORT` or `PROPFIND` are not supported.

**`pinTag` in a `run` block** pins the static resources and config to the latest Cloud Run revision at deploy time; rolling back the site also rolls back the revision. It relies on [Cloud Run tags](https://cloud.google.com/run/docs/rollouts-rollbacks-traffic-migration#tags) (1000 per service, 2000 per region), so after hundreds of deploys the oldest versions of a site may stop working.

> [!NOTE]
> **Note:** Firebase Hosting has a 60-second request timeout; longer requests receive `504`.

You can also [test the container locally](https://cloud.google.com/run/docs/testing/local).

## Options / Props

| Field of `rewrites[].run` | Description |
|---|---|
| `serviceId` | Cloud Run service name used when deploying the image. |
| `region` | Optional; default is `us-central1`. |
| `pinTag` | Optional; pins the revision to the Hosting deploy. |

| Regions | Values |
|---|---|
| Recommended (colocated with Hosting) | `us-west1`, `us-central1`, `us-east1`, `europe-west1`, `asia-east1` |
| Rewrites supported: Asia and Australia | `asia-east1`, `asia-east2`, `asia-northeast1`, `asia-northeast2`, `asia-northeast3`, `asia-south1`, `asia-south2`, `asia-southeast1`, `asia-southeast2`, `asia-southeast3`, `australia-southeast1`, `australia-southeast2` |
| Rewrites supported: Europe and Middle East | `europe-central2`, `europe-north1`, `europe-southwest1`, `europe-west1`, `europe-west12`, `europe-west2`, `europe-west3`, `europe-west4`, `europe-west6`, `europe-west8`, `europe-west9`, `me-central1`, `me-central2`, `me-west1` |
| Rewrites supported: Americas | `northamerica-northeast1`, `northamerica-northeast2`, `southamerica-east1`, `southamerica-west1`, `us-central1`, `us-east1`, `us-east4`, `us-east5`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4` |

## Notes

- Adapted: `npm ci` requires a `package-lock.json`, which the official steps do not create, so `npm install` is added before the build.
- Add a `.dockerignore` so that `node_modules`, `.env`, and key files are not copied into the image.
- The official build command uses a `gcr.io` image name. Container Registry has been replaced by Artifact Registry; `gcr.io` names work only where the project serves that domain from Artifact Registry. A `REGION-docker.pkg.dev/PROJECT_ID/REPOSITORY/helloworld` name targets a repository that you create.
- Allowing unauthenticated invocations makes the service public on its `run.app` URL too; authenticate requests in the app where needed.
- Adapted: the official Dockerfile says "Node.js 24 LTS" but uses `node:25-bookworm-slim`; Node.js 25 reached end of life on 2026-06-01.
- Corrected: the official page lists `us-west1`, `us-central1`, `us-east1`, `europe-west1`, and `asia-east1` twice in the supported list, and writes `serviceID` for `serviceId`.
- For Cloud Run itself (IAM, ingress, deployment options), see the `gcp-run` skill. Go, Python, and Java samples are not included.
- Source: https://firebase.google.com/docs/hosting/cloud-run (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure hosting behavior](./full-config.md)
- [Manage cache behavior](./manage-cache.md)
- [Serve dynamic content with Cloud Functions](./functions.md)
