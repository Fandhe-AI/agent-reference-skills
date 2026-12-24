---
source: https://docs.cloud.google.com/iam/docs/roles-permissions
---

# Products owned by gcp-api-management

## Signature / Usage

Owner skill: `gcp-api-management` (status: 収録済み). gcloud groups: `api-gateway`, `apihub`, `endpoints`.

| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |
|---|---|---|---|---|---|---|---|---|---|
| API Gateway | `apigateway.googleapis.com` (v1, v1beta) | — | `api-gateway` | `apigateway.`, `apigateway_management.` | 5 | — | — | https://cloud.google.com/api-gateway/docs | 収録済み |
| API Hub | `apihub.googleapis.com` (v1) | — | `apihub` | `apihub.` | 10 | — | Deprecated (some features only: Vertex AI Extensions in API hub, pull-based ingestion for Apigee and Apigee hybrid plugins, Apigee proxy deployment attributes; API hub continues) | https://cloud.google.com/apigee/docs/api-hub/what-is-api-hub | 収録済み |
| Apigee Registry | — | — | — | `apigeeregistry.` | 4 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/apigeeregistry | 収録済み |
| Cloud API Registry | — | — | — | `cloudapiregistry.` | 2 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/cloudapiregistry | 収録済み |
| Cloud Endpoints | — | — | `endpoints` | `endpoints.` | 1 | — | Shut down (Cloud Endpoints Frameworks v1 for the App Engine standard environment only; Cloud Endpoints (OpenAPI / gRPC with ESP / ESPv2) and Endpoints Frameworks v2 continue) | https://docs.cloud.google.com/iam/docs/roles-permissions/endpoints | 収録済み |
| Open Service Broker for Google Cloud | — | — | — | `servicebroker.` | 2 | — | Deprecated | https://docs.cloud.google.com/iam/docs/roles-permissions/servicebroker | 収録済み |

```bash
gcloud --help
gcloud api-gateway --help
```

The first command shows the top-level help, which lists the GA command groups; the second lists the commands of one group (replace `api-gateway` with another group in the list above; a group without GA commands needs `gcloud alpha` or `gcloud beta` before its name). Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).

## Notes

- Product list: IAM roles-permissions service pages (364 services) as of 2026-12-23.
- REST service, version list, Overview and Docs come from Discovery documents (googleapis/google-api-python-client@ff2498706a01); products without a Discovery document show "—".
- gcloud groups from `gcloud meta list-commands` (593.0.0); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.
- Lifecycle (API Hub): Deprecated (some features only: Vertex AI Extensions in API hub, pull-based ingestion for Apigee and Apigee hybrid plugins, Apigee proxy deployment attributes; API hub continues). Dates: Vertex AI Extensions no longer supported as of September 8, 2025; pull-based ingestion for Apigee plugins no longer supported as of July 31, 2025. Source: https://docs.cloud.google.com/apigee/docs/apihub/release-notes.md.txt (retrieved 2026-11-30).
- Lifecycle (Cloud Endpoints): Shut down (Cloud Endpoints Frameworks v1 for the App Engine standard environment only; Cloud Endpoints (OpenAPI / gRPC with ESP / ESPv2) and Endpoints Frameworks v2 continue). Dates: Endpoints Frameworks v1 (App Engine standard) deprecated August 2, 2017, shut down September 3, 2018. Successor: Endpoints Frameworks v2. Source: https://docs.cloud.google.com/endpoints/docs/deprecations.md.txt (retrieved 2026-11-30).
- Lifecycle (Open Service Broker for Google Cloud): Deprecated. Dates: no date given (the SAP BTP guide is marked DEPRECATED and says Cloud Service Broker replaced it). Successor: Cloud Service Broker (cloud-service-broker). Source: https://docs.cloud.google.com/sap/docs/scp/scp-cf-gcp-service-broker-guide.md.txt (retrieved 2026-11-30).
- Lifecycle information covers only products confirmed against official pages as of 2026-11-14 (API Hub: 2026-11-30) (Cloud Endpoints: 2026-11-30) (Open Service Broker for Google Cloud: 2026-11-30) (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved 2026-12-23; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).

## Related

- [assignment.md](../gcloud-groups/assignment.md)
- [renamed-products.md](../renames/renamed-products.md)
