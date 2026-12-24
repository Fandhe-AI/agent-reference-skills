---
source: https://docs.cloud.google.com/iam/docs/roles-permissions
---

# Products owned by gcp-observability

## Signature / Usage

Owner skill: `gcp-observability` (status: 収録済み). gcloud groups: `app-topology`, `error-reporting`, `logging`, `monitoring`, `observability`, `service-health`, `trace`.

| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |
|---|---|---|---|---|---|---|---|---|---|
| App Topology | — | — | — | `apptopology.` | 2 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/apptopology | 収録済み |
| Cloud Debugger | — | — | — | `clouddebugger.` | 2 | — | Shut down | https://docs.cloud.google.com/iam/docs/roles-permissions/clouddebugger | 収録済み |
| Cloud Logging | `logging.googleapis.com` (v2) | Writes log entries and manages your Cloud Logging configuration. | `logging` | `logging.` | 11 | — | — | https://cloud.google.com/logging/docs/ | 収録済み |
| Cloud Monitoring | `monitoring.googleapis.com` (v1, v3) | Manages your Cloud Monitoring data and configurations. | `monitoring` | `monitoring.`, `opsconfigmonitoring.`, `stackdriver.` | 31 | — | — | https://cloud.google.com/monitoring/api/ | 収録済み |
| Cloud Profiler | `cloudprofiler.googleapis.com` (v2) | Manages continuous profiling information. | — | `cloudprofiler.` | 4 | — | — | https://cloud.google.com/profiler/ | 収録済み |
| Cloud Trace | `cloudtrace.googleapis.com` (v1, v2, v2beta1) | Sends application trace data to Cloud Trace for viewing. Trace data is collected for all App Engine applications by default. Trace data from other applications can be provided using this API. This library is used to interact with the Cloud Trace API directly. If you are looking to instrument your application for Cloud Trace, we recommend using OpenTelemetry. | `trace` | `cloudtrace.` | 3 | — | — | https://cloud.google.com/trace/ | 収録済み |
| Error Reporting | — | — | — | `errorreporting.` | 4 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/errorreporting | 収録済み |
| Firebase Telemetry | — | — | — | `firebasetelemetry.` | 1 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/firebasetelemetry | 収録済み |
| Firebase Telemetry Admin | — | — | — | `firebasetelemetryadmin.` | 2 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/firebasetelemetryadmin | 収録済み |
| Google Cloud Observability | `observability.googleapis.com` (v1) | Provides functionality for configuring the observability scope, which controls the log, metric, and trace data that you can view. | `observability` | `observability.` | 7 | — | — | https://cloud.google.com/stackdriver/docs/ | 収録済み |
| Personalized Service Health | — | — | `service-health` | `servicehealth.` | 2 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/servicehealth | 収録済み |
| Telemetry API | — | — | — | `telemetry.` | 11 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/telemetry | 収録済み |
| Telemetry Management | — | — | — | `telemetrymanagement.` | 2 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/telemetrymanagement | 収録済み |

```bash
gcloud --help
gcloud app-topology --help
```

The first command shows the top-level help, which lists the GA command groups; the second lists the commands of one group (replace `app-topology` with another group in the list above; a group without GA commands needs `gcloud alpha` or `gcloud beta` before its name). Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).

## Notes

- Product list: IAM roles-permissions service pages (364 services) as of 2026-12-23.
- REST service, version list, Overview and Docs come from Discovery documents (googleapis/google-api-python-client@ff2498706a01); products without a Discovery document show "—".
- gcloud groups from `gcloud meta list-commands` (593.0.0); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.
- Lifecycle (Cloud Debugger): Shut down. Dates: deprecated May 16, 2022; shut down May 31, 2023. Successor: Snapshot Debugger (open source, archived Sept 7, 2023). Source: https://docs.cloud.google.com/stackdriver/docs/deprecations/debugger-deprecation.md.txt (retrieved 2026-11-14).
- Lifecycle information covers only products confirmed against official pages as of 2026-11-14 (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved 2026-12-23; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).

## Related

- [assignment.md](../gcloud-groups/assignment.md)
- [renamed-products.md](../renames/renamed-products.md)
