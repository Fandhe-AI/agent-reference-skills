---
source: https://docs.cloud.google.com/iam/docs/roles-permissions
---

# Products owned by gcp-run

## Signature / Usage

Owner skill: `gcp-run` (status: 収録済み). gcloud groups: `app`, `functions`, `run`, `scheduler`, `tasks`, `workstations`.

| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |
|---|---|---|---|---|---|---|---|---|---|
| App Development Experience | — | — | — | `appdevelopmentexperience.` | 1 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/appdevelopmentexperience | 収録済み |
| App Engine | `appengine.googleapis.com` (v1, v1alpha, v1beta) | Provisions and manages developers' App Engine applications. | `app` | `appengine.` | 12 | — | — | https://cloud.google.com/appengine/docs/admin-api/ | 収録済み |
| App Engine flexible environment | — | — | — | `appengineflex.` | 1 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/appengineflex | 収録済み |
| Cloud Run | `run.googleapis.com` (v1, v2) | Deploy and manage user provided container images that scale automatically based on incoming requests. The Cloud Run Admin API v1 follows the Knative Serving API specification, while v2 is aligned with Google Cloud AIP-based API standards, as described in https://google.aip.dev/. | `run` | `run.` | 14 | — | — | https://cloud.google.com/run/ | 収録済み |
| Cloud Run functions | `cloudfunctions.googleapis.com` (v1, v2, v2alpha, v2beta) | Manages lightweight user-provided functions executed in response to events. | `functions` | `cloudfunctions.` | 7 | Cloud Functions | — | https://cloud.google.com/functions | 収録済み |
| Cloud Scheduler | `cloudscheduler.googleapis.com` (v1, v1beta1) | Creates and manages jobs run on a regular recurring schedule. | `scheduler` | `cloudscheduler.` | 4 | — | Deprecated (the legacy authentication method for jobs that target Pub/Sub only; Cloud Scheduler continues) | https://cloud.google.com/scheduler/ | 収録済み |
| Cloud Tasks | `cloudtasks.googleapis.com` (v2, v2beta2, v2beta3) | Manages the execution of large numbers of distributed requests. | `tasks` | `cloudtasks.` | 8 | — | — | https://cloud.google.com/tasks/ | 収録済み |
| Cloud Workstations | `workstations.googleapis.com` (v1, v1beta) | Allows administrators to create managed developer environments in the cloud. | `workstations` | `workstations.` | 9 | — | — | https://cloud.google.com/workstations | 収録済み |
| Serverless Integrations | — | — | — | `runapps.` | 5 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/runapps | 収録済み |

```bash
gcloud --help
gcloud app --help
```

The first command shows the top-level help, which lists the GA command groups; the second lists the commands of one group (replace `app` with another group in the list above; a group without GA commands needs `gcloud alpha` or `gcloud beta` before its name). Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).

## Notes

- Product list: IAM roles-permissions service pages (364 services) as of 2026-12-23.
- REST service, version list, Overview and Docs come from Discovery documents (googleapis/google-api-python-client@ff2498706a01); products without a Discovery document show "—".
- gcloud groups from `gcloud meta list-commands` (593.0.0); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.
- Lifecycle (Cloud Scheduler): Deprecated (the legacy authentication method for jobs that target Pub/Sub only; Cloud Scheduler continues). Dates: deprecated February 20, 2024; shutdown begins January 19, 2027 (gradual rollout across regions). Successor: the Cloud Scheduler service agent, which must have the Cloud Scheduler Service Agent role (`roles/cloudscheduler.serviceAgent`) in each project. Source: https://docs.cloud.google.com/scheduler/docs/deprecations (retrieved 2026-12-24).
- Lifecycle information covers only products confirmed against official pages as of 2026-11-14 (Cloud Scheduler: 2026-12-24) (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved 2026-12-23; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).

## Related

- [assignment.md](../gcloud-groups/assignment.md)
- [renamed-products.md](../renames/renamed-products.md)
