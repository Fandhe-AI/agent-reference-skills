---
source: https://firebase.google.com/docs/extensions/official/firestore-bundle-builder
---

# Firestore Bundle Builder extension

`firestore-bundle-builder` deploys an HTTP function that serves [Cloud Firestore data bundles](https://firebase.google.com/docs/firestore/bundles) defined in Firestore documents, cached with Firebase Hosting CDN or Cloud Storage.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but you can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration, after that date. Users: see [migrate from extensions](./users-migrate.md).

## Signature / Usage

First create bundle specs (named queries and document paths) in Firestore with the extension's [admin dashboard](https://github.com/FirebaseExtended/experimental-extensions/tree/%40invertase/bundle-admin/firestore-bundle-server/admin-dashboard) (run locally, then open `localhost:3000`). Specs can define parameters for named queries, set through URL query params when calling the function.

Preferred: serve through Hosting CDN with a `firebase.json` rewrite. [Deploying the site](https://firebase.google.com/docs/hosting/test-preview-deploy) publishes it to the live channel; confirm the project first.

```json
{
  "hosting": {
    "ignore": ["firebase.json", "**/.*", "**/node_modules/**"],
    "rewrites": [
      {
        "source": "/bundles/*",
        "function": "ext-firestore-bundle-builder-serve"
      }
    ]
  }
}
```

Adapted (not in the official docs): `loadBundle` also takes the `Firestore` instance and bundle data, not a `Response`.

```ts
import { getFirestore, loadBundle } from "firebase/firestore";

// Download the bundle from the Firebase Hosting CDN:
const bundle = await fetch("/bundles/:bundleId");

// If not using a CDN, download the bundle directly:
// const bundle = await fetch('https://<location>-<project-id>.cloudfunctions.net/ext-firestore-bundle-builder-serve/:bundleId');

await loadBundle(getFirestore(), await bundle.arrayBuffer());
```

Read a document that the spec listed by path:

```javascript
import { getFirestore, doc, getDocFromCache } from "firebase/firestore";
// Bundle Document IDs: ['users/92x1NgSWYKUC4AG4s2nHGMR2ikZ2']

const ref = doc(getFirestore(), "users/92x1NgSWYKUC4AG4s2nHGMR2ikZ2");
const snapshot = await getDocFromCache(ref);
```

Run a named query from the bundle:

Adapted (not in the official docs): imports `getDocsFromCache` and handles the `null` result of `namedQuery`.

```ts
import { getFirestore, namedQuery, getDocsFromCache } from "firebase/firestore";
const query = await namedQuery(getFirestore(), "queryId");
if (!query) throw new Error("Named query not found in the loaded bundle");
const snapshot = await getDocsFromCache(query);
```

## Notes

- Source: https://firebase.google.com/docs/extensions/official/firestore-bundle-builder (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- Without Hosting, cache in Cloud Storage instead and call the function URL directly.
- A request may be answered from the client cache, the Hosting cache, or a Cloud Storage file. When all have expired or no bundle exists, the function queries Firestore and builds a new bundle on demand.
- Query IDs are the keys of the spec's `queries` property definitions. CDN URL form: `https://your-site-url.com/bundles/:bundleId`.
- The function name in the rewrite follows `ext-<instance-id>-serve`; it assumes the default instance ID.
- Reason for the adaptations: in `@firebase/firestore` 4.21.0 types, `loadBundle(firestore, bundleData)` accepts `ArrayBuffer`, `ReadableStream<Uint8Array>`, or `string`, and `namedQuery` returns `Promise<Query | null>`. The official snippet also omits the `getDocsFromCache` import.

## Related

- [Install extensions](./install-extensions.md)
- [How extension instances work](./overview-use-extensions.md)
