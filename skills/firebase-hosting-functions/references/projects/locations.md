---
source: https://firebase.google.com/docs/projects/locations
---

# Select locations

A Firebase project has no global location. You set the location for each product or resource.

## Signature / Usage

View the location of an App Hosting backend:

```bash
firebase apphosting:backends:get --project PROJECT_ID BACKEND_ID
```

Set the region of a function in its source code:

Adapted (not in the official docs): a minimal 2nd gen function with the `region` option.

```javascript
const { onRequest } = require("firebase-functions/https");

exports.date = onRequest({ region: "europe-west1", invoker: "private" }, (req, res) => {
  res.send(new Date().toISOString());
});
```

## Options / Props

### Default location and scope

| Product | Default | Set for each |
| --- | --- | --- |
| Cloud Functions | `us-central1` | Function |
| App Hosting | None, required | Backend |
| Cloud Firestore | None, required | Database instance |
| Realtime Database | None, required | Database instance |
| Cloud Storage for Firebase | None, required | Bucket |
| SQL Connect | None, required | Service instance, and its Cloud SQL instance |
| Google Analytics | None, required | Reporting location of the property |
| AI Logic with the Agent Platform Gemini API | `us-central1` | Backend initialization in the code |
| AI Logic with the Gemini Developer API | Always global | Not selectable |

### Where to see the location

| Product | Place |
| --- | --- |
| Cloud Functions | `region` in the source code; for scheduled functions, the last segment of the topic name in [Cloud Scheduler](https://console.cloud.google.com/cloudscheduler) |
| App Hosting | App Hosting page of the console, or the command above |
| Cloud Firestore, Realtime Database | **Data** tab of the product in the console |
| Cloud Storage | **Files** tab of the product in the console |
| SQL Connect | SQL Connect page of the console |

## Notes

- The locations of databases and buckets are part of their creation. Choose them before you store data.
- The "location for default Google Cloud resources" belongs to the App Engine app of the project and **cannot be changed**. It is shared by the default Cloud Firestore instance, a default bucket named `*.appspot.com`, and Cloud Scheduler jobs of 1st gen scheduled functions. Setting one sets all of them.
- Since October 30, 2024, new default buckets are named `*.firebasestorage.app` and are not associated with App Engine. Their location and the location of the default Cloud Firestore instance no longer affect each other.
- If the project already has a default `*.appspot.com` bucket, the location of its future default Cloud Firestore instance is already set, even if you delete the bucket, because the App Engine app cannot be deleted.
- Other database instances, other buckets, non-scheduled functions, and 2nd gen scheduled functions do not share this location.
- An [organization policy](https://cloud.google.com/resource-manager/docs/organization-policy/org-policy-constraints) can restrict locations. The Analytics reporting location does not decide where Google stores customer data.
- The link of the official page to the Cloud Storage **Files** tab opens Cloud Firestore. Open Storage in the console instead.
- Source: https://firebase.google.com/docs/projects/locations (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Function locations](../functions/locations.md)
- [About App Hosting](../app-hosting/about-app-hosting.md)
