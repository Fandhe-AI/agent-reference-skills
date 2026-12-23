---
source: https://firebase.google.com/docs/functions/version-comparison
---

# Cloud Functions version comparison

Differences between Cloud Functions for Firebase 1st gen and 2nd gen.

## Signature / Usage
### Import difference
Snippet taken from https://firebase.google.com/docs/functions/2nd-gen-upgrade
```javascript
const functions = require("firebase-functions/v1");
```
Snippet taken from https://firebase.google.com/docs/functions/2nd-gen-upgrade
```javascript
// explicitly import each trigger
const {onRequest} = require("firebase-functions/v2/https");
const {onDocumentCreated} = require("firebase-functions/v2/firestore");
```
- **Cloud Functions (2nd gen)** , which deploys your functions as services on Cloud Run, allowing you to trigger them using Eventarc and Pub/Sub.
- **Cloud Functions (1st gen)**, the original version of functions with limited event triggers and configurability.

We recommend that you choose Cloud Functions (2nd gen) for new functions wherever possible. However, we plan to continue supporting Cloud Functions (1st gen).
### Cloud Functions (2nd gen)
Cloud Functions is Firebase's next-generation Functions-as-a-Service offering. Built on Cloud Run and Eventarc, Cloud Functions (2nd gen) brings enhanced infrastructure and broader event coverage to Cloud Functions, including:

- **Built on Cloud Run** : Functions are built with Cloud Build and deployed as Cloud Run services using the default [Cloud Run execution environment](https://cloud.google.com/run/docs/about-execution-environments). This gives you the ability to customize your function as you would a Cloud Run service. Refer to Cloud Run documentation to explore options for configuring your service, such as [memory limits](https://cloud.google.com/run/docs/configuring/services/memory-limits), [environment variables](https://cloud.google.com/run/docs/configuring/services/environment-variables), and so forth.
- **Longer request processing times** : Run longer-request workloads such as processing large streams of data from Cloud Storage or BigQuery.
- **Larger instance sizes**: Run larger in-memory, compute-intensive, and parallel workloads.
- **Improved concurrency**: Handle multiple concurrent requests with a single function instance to minimize cold starts and improve latency.
- **Traffic management**: Split traffic between different function revisions or roll a function back to a prior version.
- **Eventarc integration** : Native support for Eventarc triggers, bringing all 90+ event sources supported by Eventarc to Cloud Functions.
- **Broader CloudEvents support** : Support for industry-standard [CloudEvents](https://cloudevents.io/) in all language runtimes, providing a consistent developer experience.

See the comparison table below for details.

Because Cloud Functions deploys functions as services on Cloud Run, Cloud Functions shares resource quotas and limits with Cloud Run. See [Quotas](./quotas.md).

## Options / Props
| Feature | Cloud Functions (1st gen) | Cloud Functions |
|---|---|---|
| Image registry | Container Registry or Artifact Registry | Artifact Registry only |
| Request timeout | Up to 9 minutes | - Up to 60 minutes for HTTP-triggered functions - Up to 9 minutes for event-triggered functions |
| Service account\* | Google App Engine service account (PROJECT_ID@appspot.gserviceaccount.com) | Google Cloud default compute service account (PROJECT_NUMBER-compute@developer.gserviceaccount.com) |
| Instance size | Up to 8GB RAM with 2 vCPU | Up to 16GiB RAM with 4 vCPU |
| Concurrency | 1 concurrent request per function instance | Up to 1000 concurrent requests per function instance |

## Notes
- The code sample is borrowed from the upgrade guide because this page has no code of its own.
- Cloud Functions for Firebase (2nd gen) does not support Analytics events. 1st gen and 2nd gen functions can coexist in the same source file, so Analytics triggers can stay in 1st gen.
- The official pages disagree on 2nd gen memory: this page says up to 16GiB, while [Quotas and limits](./quotas.md) lists 32GiB as the maximum function memory.
- For pricing, see [Firebase pricing plans](https://firebase.google.com/pricing#cloud-functions); the Cloud Billing label `goog-managed-by: cloudfunctions` filters function costs.
- \* This is the default service account used to access Firebase or Cloud APIs from a running function. It is used by the Firebase Admin SDK when you [initialize without arguments](https://firebase.google.com/docs/admin/setup#initialize-sdk).
- Source: https://firebase.google.com/docs/functions/version-comparison (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Upgrade 1st gen Node.js functions to 2nd gen](./2nd-gen-upgrade.md)
- [Quotas and limits](./quotas.md)
- [Cloud Run functions and Firebase](./functions-and-firebase.md)
