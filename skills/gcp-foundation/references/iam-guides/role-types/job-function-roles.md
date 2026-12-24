---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/jobfunctions
---

# Predefined Roles for Job Functions

IAM offers predefined roles that are designed for specific job functions, such as database administrator or site reliability engineer. This page lists the 9 roles with their official titles and descriptions. The permissions of each role are not included here; see [Full permission lists](#full-permission-lists).

## Signature / Usage

Print the metadata for a role with `gcloud iam roles describe ROLE_ID`. The official example, from `gcloud help` (Google Cloud CLI 593.0.0), prints the metadata for a predefined role, `spanner.databaseAdmin`:

```bash
gcloud iam roles describe roles/spanner.databaseAdmin
```

`ROLE_ID` is the ID of the role to describe; the IDs of the job function roles are in the table below. The command can fail if the role does not exist, or if the active user does not have permission to access the role.

## Options / Props

Titles and descriptions are verbatim from the official page, in its order.

| Title | Role ID | Description |
| --- | --- | --- |
| Data Scientist | `roles/iam.dataScientist` | Designed for a data scientist power user to manage data platform services and associated Compute services for analyzing data and building data processing, transformation and analysis pipelines. |
| Databases Admin | `roles/iam.databasesAdmin` | Role for an administrator to manage all structured and non structured datastores in GCP. |
| Dev Ops | `roles/iam.devOps` | Enables DevOps users to build and deploy applications, create, manage and perform administrative tasks on associated GCP resources |
| Infrastructure Administrator | `roles/iam.infrastructureAdmin` | Enables full control for management of key infrastructure services: GCE, GKE, Storage and Networking |
| ML Engineer | `roles/iam.mlEngineer` | Enables an ML engineer as a power user for using GCP for building and deploying AI based applications. |
| Network Administrator | `roles/iam.networkAdmin` | Designed for a Network Administrator to manage Network and related GCP resources, create customized monitoring, and viewing configurations |
| Security Auditor | `roles/iam.securityAuditor` | Read-only role designed for enabling security audit of your GCP environment, associated policies and viewing configurations. |
| Site Reliability Engineer | `roles/iam.siteReliabilityEngineer` | Enables operational monitoring, performance optimization and reliability management of applications built on GCP. |
| Support User | `roles/iam.supportUser` | Provide a user the ability to create and manage support cases in their own enterprise by viewing their GCP resource configurations, monitoring and logging information that may be needed for providing required information to GCP support. |

### Full permission lists

The permission lists of these roles are not included in this skill. Use one of these:

- The official page, which lists every permission of the 9 roles: https://docs.cloud.google.com/iam/docs/roles-permissions/jobfunctions . Each role has an anchor made from its ID without `roles/`, for example `#iam.dataScientist`.
- `gcloud iam roles describe`, as shown above. The official roles overview lists this command as a way to determine if a permission is included in a role.

## Notes

- From the official guide: "Predefined roles for job functions are typically less granular than other predefined roles. If your organization has strict standards for secure access management, consider using more granular predefined roles or creating custom roles."
- The guide https://docs.cloud.google.com/iam/docs/job-functions/roles-for-job-functions describes the users that each role is designed for. It writes the title of `roles/iam.devOps` as "DevOps"; the roles page writes "Dev Ops".
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/jobfunctions (last updated 2026-12-16, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/iam/docs/job-functions/roles-for-job-functions (last updated 2026-12-16, retrieved 2026-12-24; CC BY 4.0)
- Source: https://docs.cloud.google.com/iam/docs/roles-overview (last updated 2026-12-16, retrieved 2026-12-24; CC BY 4.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/iam/roles/describe (`gcloud help` of Google Cloud CLI 593.0.0, retrieved 2026-11-14; the web page was checked on 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [roles-overview.md](./roles-overview.md)
- [choosing-and-creating-roles.md](../roles/choosing-and-creating-roles.md)
- [iam-roles.md](../../gcloud/iam/iam-roles.md)
