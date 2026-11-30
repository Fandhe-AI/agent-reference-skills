---
source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/organization-structure
---

# Enterprise Foundations Blueprint: Organization Structure

The folders, projects, and project labels the blueprint deploys under a single Google Cloud organization, which is the root node of the resource hierarchy.

## Signature / Usage

### Resource hierarchy

- The organization provides a resource hierarchy (folders, projects, resources) that gives an ownership structure for resources and attachment points for organization policies and access controls.
- Resources lower in the hierarchy inherit policies such as IAM allow policies and organization policies.
- "All access permissions are denied by default, until you apply allow policies directly to a resource or the resource inherits the allow policies from a higher level in the resource hierarchy."

### Folders

The blueprint uses folders to group projects based on their environment, so configurations such as allow policies and organization policies are applied at folder level and inherited by everything inside. See the folder table below.

### Projects

The blueprint uses projects to group individual resources based on their functionality and intended boundaries for access control. See the project table below.

### Governance for resource ownership

- "We recommend that you apply labels consistently to your projects to assist with governance and cost allocation." The labels added to each project are in the label table below.
- Project labels can't include special characters such as `@`, so `primarycontact` and `secondarycontact` are set to the username without the `@example.com` suffix.
- Essential Contacts: Google might occasionally send important notifications such as account suspensions or updates to product terms. The blueprint uses Essential Contacts to send them to the groups you configure during deployment. It is configured at the organization node and inherited by all projects. "We recommend that you review these groups and ensure that emails are monitored reliably."
- Essential Contacts serves a different purpose than the `primarycontact` / `secondarycontact` labels, which are for internal governance (for example, finding the owner of a non-compliant resource in a workload project).

## Options / Props

### Folders

| Folder | Description |
|---|---|
| `bootstrap` | Contains the projects that are used to deploy foundation components. |
| `common` | Contains projects with resources that are shared by all environments. |
| `production` | Contains projects with production resources. |
| `nonproduction` | Contains a copy of the production environment to let you test workloads before you promote them to production. |
| `development` | Contains the cloud resources that are used for development. |
| `networking` | Contains the networking resources that are shared by all environments. |

### Projects

| Folder | Project | Description |
|---|---|---|
| `bootstrap` | `prj-b-cicd` | Contains the deployment pipeline that's used to build out the foundation components of the organization. For more information, see deployment methodology. |
| `bootstrap` | `prj-b-seed` | Contains the Terraform state of your infrastructure and the Terraform service account that is required to run the pipeline. For more information, see deployment methodology. |
| `common` | `prj-c-secrets` | Contains organization-level secrets. For more information, see store application credentials with Secret Manager. |
| `common` | `prj-c-logging` | Contains the aggregated log sources for audit logs. For more information, see centralized logging for security and audit. |
| `common` | `prj-c-scc` | Contains resources to help configure Security Command Center alerting and other custom security monitoring. For more information, see threat monitoring with Security Command Center. |
| `common` | `prj-c-billing-export` | Contains a BigQuery dataset with the organization's billing exports. For more information, see allocate costs between internal cost centers. |
| `common` | `prj-c-infra-pipeline` | Contains an infrastructure pipeline for deploying resources like VMs and databases to be used by workloads. For more information, see pipeline layers. |
| `common` | `prj-c-kms` | Contains encryption keys for encrypting shared services within the common folder. For more information, see manage encryption keys. |
| `networking` | `prj-net-{env}-svpc` | Contains the host project for a Shared VPC network. For more information, see network topology. |
| `networking` | `prj-net-hub` | Contains the Shared VPC network used as a hub between the on-premises environment and Google Cloud spokes. This project is created in the hub-and-spoke topology only. For more information, see network topology. |
| `networking` | `prj-net-interconnect` | Contains the Cloud Interconnect connections that provide connectivity between your on-premises environment and Google Cloud. For more information, see hybrid connectivity. |
| environments: ` - development (d) - non-production (n) - production (p)` | `prj-{env}-{workload_name_or_id}` | Contains various workload projects in which you create resources for applications. For more information, see project deployment patterns and pipeline layers. |
| environments: ` - development (d) - non-production (n) - production (p)` | `prj-{env}-secrets` | Contains folder-level secrets. For more information, see store and audit application credentials with Secret Manager. |
| environments: ` - development (d) - non-production (n) - production (p)` | `prj-{env}-kms` | Contains encryption keys for encrypting services within each environment folder. For more information, see manage encryption keys. |

### Project labels

| Label | Description |
|---|---|
| `application` | The human-readable name of the application or workload that is associated with the project. |
| `businesscode` | A short code that describes which business unit owns the project. The code `shared` is used for common projects that are not explicitly tied to a business unit. |
| `billingcode` | A code that's used to provide chargeback information. |
| `primarycontact` | The username of the primary contact that is responsible for the project. Because project labels can't include special characters such as the ampersand (@), it is set to the username without the @example.com suffix. |
| `secondarycontact` | The username of the secondary secondary contact that is responsible for the project. Because project labels can't include special characters such as @, set only the username without the @example.com suffix. |
| `environment` | A value that identifies the type of environment, such as `bootstrap`, `common`, `production`, `non-production,development`, or `network.` |
| `envcode` | A value that identifies the type of environment, shortened to `b`, `c`, `p`, `n`, `d`, or `net`. |
| `vpc` | The ID of the VPC network that this project is expected to use. |

## Notes

- Resource hierarchy, organization policy, and Essential Contacts product setup belong to the `gcp-foundation` skill.
- Source: https://docs.cloud.google.com/architecture/blueprints/security-foundations/organization-structure (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [networking-topology-ip-allocation.md](./networking-topology-ip-allocation.md)
- [deployment-methodology.md](./deployment-methodology.md)
- [blueprint-summary.md](./blueprint-summary.md)
