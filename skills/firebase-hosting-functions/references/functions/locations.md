---
source: https://firebase.google.com/docs/functions/locations
---

# Cloud Functions locations

Functions are regional. Choose regions by latency, availability, and the location of the services that the function uses.

## Signature / Usage

Cloud Functions is [*regional*](https://cloud.google.com/docs/geography-and-regions): the infrastructure that runs your function is located in specific regions and is managed by Google to be redundantly available across all the zones within those regions.

When selecting what regions to run your functions in, your primary
considerations should be latency and availability. You can
generally select regions close to your users, but you
should also consider the location of the
[other products and services](https://cloud.google.com/about/locations/#locations)
that your app uses. Using services across multiple regions can affect
your app's latency, as well as [pricing](https://firebase.google.com/pricing).

By default, the Firebase CLI deploys functions to a region based on your
project's configuration. For event-driven functions, it typically deploys to a
region in the triggering data source's region (like a Cloud Firestore database or
Cloud Storage bucket), and as a fallback deploys to `us-central1`.

After you deploy, you can verify the region in the Firebase console or by running `firebase functions:list`.

### Best practices for specifying a region

You are encouraged to set specific regions instead of relying on Firebase defaults, which might change over time. To set the region where a function runs, set the `region` parameter in the function definition:

```javascript
exports.firestoreAsia = onDocumentCreated(
  {
    document: "my-collection/{docId}",
    region: "asia-northeast1",
  },
  (event) => {},
);
```

For HTTPS and callable functions (2nd gen), you can specify multiple regions
by passing an array of region strings in `region` (for example,
`["us-west1", "us-east1"]`). Event-driven (background) triggers accept a single
region. Also note that, when specifying a region for many
background trigger types, you'll need to specify the correct event filter
along with the region. In the example above, this is the Cloud Firestore `document`
that emits the event. For a Cloud Storage trigger the event filter
could be `bucket`; for a Pub/Sub trigger it would be `topic`, and so on.

See
[change a function's region](./manage-functions.md)
for more information on changing the region for a function that's handling
production traffic.

### HTTP and client-callable functions

For HTTP and callable functions, we recommend that you first set your function to the
destination region, or closest to where most expected customers are located, and
then alter your original function to redirect its HTTP request to the new
function (they can have the same name). If clients of your HTTP function support
redirects, you can simply change your original function to return an HTTP
redirect status (301) along with the URL of your new function. If your clients
do not handle redirects well, you can *proxy* the request from the original
function to the new function by initiating a new request from the original
function to the new function. The final step is to ensure that all clients are
calling the new function.

### Client-side location selection for callable functions

Client callable setups should follow the same guidelines as HTTP functions. The client can also specify a region, and should do so if the function runs in a region other than the project's default:

Adapted (not in the official docs): the namespaced `firebase.app().functions()` call is replaced with the modular SDK.
```javascript
import { initializeApp } from "firebase/app";
import { getFunctions } from "firebase/functions";

const app = initializeApp(firebaseConfig);
const functions = getFunctions(app, "europe-west1");
```

### Background functions

Background functions adopt an at-least-once event delivery semantic, which means
that under some circumstances they may receive duplicate events. So, you should
implement functions to be
[idempotent](./tips.md). If your function
is already idempotent, then you can redeploy the function in the new region with
the same event trigger and remove the old function after you verify that the
new function is correctly receiving traffic. During this transition, both
functions will receive events. See
[change a function's region](./manage-functions.md)
for the recommended sequence of commands to change regions for functions.

If your function is not currently idempotent, or its idempotency does not extend beyond the region, implement idempotency before moving the function. See [retrying and idempotency](./retries.md).

Optimal region recommendations differ by event trigger type:

| Trigger Type | Region Recommendation |
|---|---|
| Cloud Firestore | Closest region to the Cloud Firestore instance location (see next section) |
| Realtime Database | Same region as the Realtime Database instance |
| Cloud Storage | Closest region to the Cloud Storage bucket location (see next section) |
| Others | If you are interacting with a Realtime Database instance, a Cloud Firestore instance, or a Cloud Storage bucket inside of the function, then the recommended region is the same as if you had a function triggered by one of those resources. Functions connected to Firebase Hosting can be in any region, but see [the hosting serverless overview](https://firebase.google.com/docs/hosting/serverless-overview#choosing_a_serverless_option) for recommendations. |

### Selecting regions based on Cloud Firestore and Cloud Storage locations

The available regions for functions do not always match precisely with the
regions available for your Cloud Firestore database and your Cloud Storage
buckets.

Note that if your function and your resource (database instance or Cloud Storage
bucket) are in different locations, then you could potentially experience
increased latency and
[billing costs](https://cloud.google.com/functions/pricing#networking).

Here's a mapping of the closest functions-supported regions for Cloud Firestore
and Cloud Storage, for cases where the same region is *not* supported:

| Region/Multi-region for Cloud Firestore and Cloud Storage | Nearest region for functions |
|---|---|
| `nam5` or `us-central` (multi-region) | `us-central1` |
| `eur3` or `europe-west` (multi-region) | `europe-west1` |
| `europe-west4` (Netherlands) | `europe-west1` |
| `asia-south1` (Mumbai) | `asia-east2` |
| `asia-south2` (Delhi) | `asia-east2` |
| `australia-southeast2` (Melbourne) | `australia-southeast1` |

### Pricing tiers

Cloud Functions is available with [Tier 1 pricing](https://cloud.google.com/functions/pricing) and [Tier 2 pricing](https://cloud.google.com/functions/pricing); the tables below list the regions of each tier.

## Options / Props

### Tier 1 pricing

| Region | Location | Supported product versions | CO~2~ emissions |
|---|---|---|---|
| `africa-south1` | Johannesburg | 2nd gen only |   |
| `asia-east1` | Taiwan | 1st gen, 2nd gen |   |
| `asia-east2` | Hong Kong | 1st gen only |   |
| `asia-northeast1` | Tokyo | 1st gen, 2nd gen |   |
| `asia-northeast2` | Osaka | 1st gen, 2nd gen |   |
| `europe-north1` | Finland | 2nd gen only | energy_savings_leaf |
| `europe-southwest1` | Madrid | 2nd gen only |   |
| `europe-west1` | Belgium | 1st gen, 2nd gen | energy_savings_leaf |
| `europe-west4` | Netherlands | 2nd gen only |   |
| `europe-west8` | Milan | 2nd gen only |   |
| `europe-west9` | Paris | 2nd gen only | energy_savings_leaf |
| `me-west1` | Tel Aviv | 2nd gen only |   |
| `europe-west2` | London | 1st gen only |   |
| `us-central1` | Iowa | 1st gen, 2nd gen | energy_savings_leaf |
| `us-east1` | South Carolina | 1st gen, 2nd gen |   |
| `us-east4` | Northern Virginia | 1st gen, 2nd gen |   |
| `us-east5` | Columbus | 2nd gen only |   |
| `us-south1` | Dallas | 2nd gen only |   |
| `us-west1` | Oregon | 1st gen, 2nd gen | energy_savings_leaf |

### Tier 2 pricing

| Region | Location | Supported product versions | CO~2~ emissions |
|---|---|---|---|
| `asia-east2` | Hong Kong | 2nd gen only |   |
| `asia-northeast3` | Seoul | 1st gen, 2nd gen |   |
| `asia-southeast1` | Singapore | 1st gen, 2nd gen |   |
| `asia-southeast2` | Jakarta | 1st gen, 2nd gen |   |
| `asia-south1` | Mumbai | 2nd gen only |   |
| `asia-south2` | Delhi, India | 2nd gen only |   |
| `australia-southeast1` | Sydney | 1st gen, 2nd gen |   |
| `australia-southeast2` | Melbourne | 2nd gen only |   |
| `europe-central2` | Warsaw | 1st gen, 2nd gen |   |
| `europe-west2` | London | 2nd gen only |   |
| `europe-west3` | Frankfurt | 1st gen, 2nd gen | energy_savings_leaf |
| `europe-west6` | Zurich | 1st gen, 2nd gen | energy_savings_leaf |
| `europe-west10` | Berlin | 2nd gen only |   |
| `europe-west12` | Turin | 2nd gen only |   |
| `me-central1` | Doha | 2nd gen only |   |
| `me-central2` | Dammam | 2nd gen only |   |
| `northamerica-northeast1` | Montreal | 1st gen, 2nd gen | energy_savings_leaf |
| `northamerica-northeast2` | Toronto | 2nd gen only | energy_savings_leaf |
| `southamerica-east1` | Sao Paulo | 1st gen, 2nd gen | energy_savings_leaf |
| `southamerica-west1` | Santiago, Chile | 2nd gen only |   |
| `us-west2` | Los Angeles | 1st gen, 2nd gen |   |
| `us-west3` | Salt Lake City | 1st gen, 2nd gen |   |
| `us-west4` | Las Vegas | 1st gen, 2nd gen |   |

## Notes

- Corrected: the official page says to pass "multiple comma-separated region strings" in `region`, which is the 1st gen `.region()` form. In `firebase-functions` 7.4.1 types, only `HttpsOptions.region` accepts an array; the `region` option of event-driven triggers is a single string.
- The "Low CO~2~" marker (shown by the official page as an icon) appears as the text `energy_savings_leaf`.
- The official page is internally inconsistent: the region mapping table lists `europe-west4`, `asia-south1`, `asia-south2`, and `australia-southeast2` as not supported by functions, while the tier tables list all four as supported for 2nd gen. The mapping is kept as published; prefer the same region when the tier tables list it for 2nd gen.
- Functions in a given region in a given project must have unique (case insensitive) names, but functions in different regions or projects may share a name.
- Corrected: the official Tier 2 link `https://firebase.google.com/functions/pricing` returns 404 (checked 2026-12-23); the page's Tier 1 link `https://cloud.google.com/functions/pricing` is used for both tiers.
- `firebaseConfig` in the client snippet is your app configuration object.
- Source: https://firebase.google.com/docs/functions/locations (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Manage functions](./manage-functions.md)
- [Call functions from your app](./callable.md)
- [Cloud Storage triggers](./gcp-storage-events.md)
