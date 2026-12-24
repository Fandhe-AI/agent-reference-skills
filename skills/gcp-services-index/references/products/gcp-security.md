---
source: https://docs.cloud.google.com/iam/docs/roles-permissions
---

# Products owned by gcp-security

## Signature / Usage

Owner skill: `gcp-security` (status: 収録済み). gcloud groups: `access-context-manager`, `beyondcorp`, `certificate-manager`, `fault-testing`, `iap`, `kms`, `pam`, `parametermanager`, `privateca`, `publicca`, `secrets`.

| Product | REST service (Discovery) | Overview | gcloud group | IAM role prefix | Roles | Former name | Lifecycle | Docs | Status |
|---|---|---|---|---|---|---|---|---|---|
| Access Context Manager | `accesscontextmanager.googleapis.com` (v1) | An API for setting attribute based access control to requests to Google Cloud services. *Warning:* Do not mix *v1alpha* and *v1* API usage in the same access policy. The v1alpha API supports new Access Context Manager features, which may have different attributes or behaviors that are not supported by v1. The practice of mixed API usage within a policy may result in the inability to update that policy, including any access levels or service perimeters belonging to it. It is not recommended to use both v1 and v1alpha for modifying policies with critical service perimeters. Modifications using v1alpha should be limited to policies with non-production/non-critical service perimeters. | `access-context-manager` | `accesscontextmanager.` | 9 | — | — | https://cloud.google.com/access-context-manager/docs/reference/rest/ | 収録済み |
| Artifact Analysis | `containeranalysis.googleapis.com` (v1, v1alpha1, v1beta1) | This API is a prerequisite for leveraging Artifact Analysis scanning capabilities in Artifact Registry. In addition, the Container Analysis API is an implementation of the Grafeas API, which enables storing, querying, and retrieval of critical metadata about all of your software artifacts. | — | `containeranalysis.` | 10 | — | — | https://cloud.google.com/container-analysis/api/reference/rest/ | 収録済み |
| Assured Open Source Software | — | — | — | `assuredoss.` | 6 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/assuredoss | 収録済み |
| Binary Authorization | `binaryauthorization.googleapis.com` (v1, v1beta1) | The management interface for Binary Authorization, a service that provides policy-based deployment validation and control for images deployed to Google Kubernetes Engine (GKE), Anthos Service Mesh, Anthos Clusters, and Cloud Run. | — | `binaryauthorization.` | 12 | — | — | https://cloud.google.com/binary-authorization/ | 収録済み |
| Certificate Authority Service | `privateca.googleapis.com` (v1, v1beta1) | The Certificate Authority Service API is a highly-available, scalable service that enables you to simplify and automate the management of private certificate authorities (CAs) while staying in control of your private keys. | `privateca` | `privateca.` | 10 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/privateca | 収録済み |
| Certificate Manager | `certificatemanager.googleapis.com` (v1) | — | `certificate-manager` | `certificatemanager.` | 5 | — | — | https://docs.cloud.google.com/certificate-manager/docs/overview | 収録済み |
| Chrome Enterprise Premium | `beyondcorp.googleapis.com` (v1, v1alpha) | Chrome Enterprise Premium is a secure enterprise browsing solution that provides secure access to applications and resources, and offers integrated threat and data protection. It adds an extra layer of security to safeguard your Chrome browser environment, including Data Loss Prevention (DLP), real-time URL and file scanning, and Context-Aware Access for SaaS and web apps. | `beyondcorp` | `beyondcorp.` | 8 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/beyondcorp | 収録済み |
| Cloud Key Management Service | `cloudkms.googleapis.com` (v1) | Manages keys and performs cryptographic operations in a central cloud service, for direct use by other cloud resources and applications. | `kms` | `cloudkms.`, `cloudkmskacls.` | 33 | — | — | https://cloud.google.com/kms/ | 収録済み |
| Container Scanning | — | — | — | `containerscanning.` | 1 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/containerscanning | 収録済み |
| Fault Injection Testing | — | — | — | `faulttesting.` | 3 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/faulttesting | 収録済み |
| Identity-Aware Proxy | `iap.googleapis.com` (v1, v1beta1) | Controls access to cloud applications running on Google Cloud Platform. | `iap` | `iap.` | 10 | — | — | https://cloud.google.com/iap | 収録済み |
| On-Demand Scanning API | `ondemandscanning.googleapis.com` (v1, v1beta1) | A service to scan container images for vulnerabilities. | — | `ondemandscanning.` | 2 | — | — | https://cloud.google.com/container-analysis/docs/on-demand-scanning/ | 収録済み |
| Parameter Manager | `parametermanager.googleapis.com` (v1) | Parameter Manager is a single source of truth to store, access and manage the lifecycle of your workload parameters. Parameter Manager aims to make management of sensitive application parameters effortless for customers without diminishing focus on security. | `parametermanager` | `parametermanager.` | 10 | — | — | https://cloud.google.com/secret-manager/parameter-manager/docs/overview | 収録済み |
| Privileged Access Manager | — | — | `pam` | `privilegedaccessmanager.` | 9 | — | — | https://docs.cloud.google.com/iam/docs/roles-permissions/privilegedaccessmanager | 収録済み |
| Public Certificate Authority | `publicca.googleapis.com` (v1, v1alpha1, v1beta1) | The Public Certificate Authority API may be used to create and manage ACME external account binding keys associated with Google Trust Services' publicly trusted certificate authority. | `publicca` | `publicca.` | 2 | — | — | https://cloud.google.com/public-certificate-authority/docs | 収録済み |
| Secret Manager | `secretmanager.googleapis.com` (v1, v1beta1, v1beta2) | Stores sensitive data such as API keys, passwords, and certificates. Provides convenience while improving security. | `secrets` | `secretmanager.` | 6 | — | — | https://cloud.google.com/secret-manager/ | 収録済み |

```bash
gcloud --help
gcloud access-context-manager --help
```

The first command shows the top-level help, which lists the GA command groups; the second lists the commands of one group (replace `access-context-manager` with another group in the list above; a group without GA commands needs `gcloud alpha` or `gcloud beta` before its name). Every top-level group, including the alpha- and beta-only groups, is listed with its owner skill in `../gcloud-groups/assignment.md` (from `gcloud meta list-commands`).

## Notes

- Product list: IAM roles-permissions service pages (364 services) as of 2026-12-23.
- REST service, version list, Overview and Docs come from Discovery documents (googleapis/google-api-python-client@ff2498706a01); products without a Discovery document show "—".
- gcloud groups from `gcloud meta list-commands` (593.0.0); the column is filled only where the group name equals the IAM service name. The full group assignment is in `references/gcloud-groups/assignment.md`.
- Lifecycle information covers only products confirmed against official pages as of 2026-11-14 (see `../lifecycle/shutdown-and-deprecated.md`); a product without a Lifecycle entry is not confirmed to be available. Check the official product page before use.
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions (retrieved 2026-12-23; content licensed under CC BY 4.0, code samples under Apache 2.0, https://developers.google.com/site-policies).

## Related

- [assignment.md](../gcloud-groups/assignment.md)
- [renamed-products.md](../renames/renamed-products.md)
