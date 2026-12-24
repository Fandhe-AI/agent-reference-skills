---
source: https://firebase.google.com/docs/storage/faq-and-troubleshooting
---

# FAQ and troubleshooting

Plan requirement, changes to default buckets since September 2024, and service account errors.

## Signature / Usage

API calls of a project on the Spark plan fail with 402 or 403:

Snippet taken from https://firebase.google.com/docs/storage/faqs-storage-changes-announced-sept-2024

```text
storage/quota-exceeded: Firebase Storage: Quota for bucket '{project-id}.appspot.com' exceeded, please view quota on https://firebase.google.com/pricing/. (storage/quota-exceeded)
```

```text
storage/unauthorized: User does not have permission to access {path}
```

Upgrade the project to the Blaze plan to regain access. The data stays in the bucket meanwhile.

## Options / Props

| Question | Answer |
| --- | --- |
| Which plan is required? | Blaze, for all buckets, since February 3, 2026. Upgrading needs the Owner role |
| Is there still no-cost usage? | Yes. See the table in the [overview](./overview.md) |
| Do I have to change code or move data? | No. An existing `PROJECT_ID.appspot.com` bucket keeps its name |
| What if I delete the `*.appspot.com` bucket? | You can restore it until its hard delete time. A new default bucket has the name `PROJECT_ID.firebasestorage.app` |
| Can Terraform create the default bucket? | Not through App Engine any more. Use `projects.defaultBucket.create` or the console |
| Does the bucket set the location of other resources? | Not for `*.firebasestorage.app` buckets |

| REST endpoint | Status |
| --- | --- |
| `projects.defaultBucket.create` | Requires Blaze; creates `*.firebasestorage.app` buckets |
| `projects.defaultLocation.finalize` | Shut down, returns `404: METHOD_NOT_FOUND` |
| `projects.availableLocations.list` | Shut down, returns `404: METHOD_NOT_FOUND` |

| Service account error (for example 412) | Fix |
| --- | --- |
| The Cloud Storage for Firebase API is disabled | Enable it in the Google Cloud console |
| `service-PROJECT_NUMBER@gcp-sa-firebasestorage.iam.gserviceaccount.com` is missing | Call the `AddFirebase` REST endpoint once, or add the account with the role `Cloud Storage for Firebase Service Agent` |

## Notes

- Do not remove the service account: apps can lose access to the buckets. `firebase-storage@system.gserviceaccount.com` is the old account, unsupported since September 19, 2022.
- Usage of an `*.appspot.com` bucket above the no-cost level is charged at App Engine prices, other default buckets at Google Cloud Storage prices.
- `storage/unauthorized` also means that the Security Rules denied the request. Check the plan first, then the rules.
- Set budget alerts when you upgrade. They notify you but do not cap the cost.
- Source: https://firebase.google.com/docs/storage/faqs-storage-changes-announced-sept-2024 (plan, bucket and API changes, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/usage/billing (budget alerts do not cap usage, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/storage/faq-and-troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Handle errors](./web-handle-errors.md)
- [Cloud Storage overview](./overview.md)
