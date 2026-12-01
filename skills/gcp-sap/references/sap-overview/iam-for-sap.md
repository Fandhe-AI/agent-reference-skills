---
source: https://docs.cloud.google.com/sap/docs/security-for-sap/iam-for-sap-programs
---

# IAM and service accounts for SAP on Google Cloud

How access management works on Google Cloud for an SAP implementation: resource hierarchy, IAM roles, and the VM service accounts that SAP systems and related programs use, including the roles needed for Terraform deployments.

## Signature / Usage

- Planning decisions: how to organize resources, which team members can access them, which permissions each member needs to follow the least-privilege principle, and which services and applications use which service accounts. Google Cloud recommends the enterprise-grade access control best practices in "Verify every access attempt explicitly" in the Well-Architected Framework.
- Access policies applied to a parent resource (organization, project) are inherited by its children (for example Compute Engine VMs or Cloud Storage buckets).
- IAM controls who can perform control-plane operations on SAP instances (creating and modifying VMs, persistent disks and networking). Service accounts give permissions to applications and services; roles grant permissions.
- For SAP systems and related programs running on Compute Engine VMs, create a VM service account that contains only the roles they need. Programs on a VM can use the VM service account (a service account key is not recommended for them); programs that do not run on Google Cloud can use a service account and a service account key to call Google Cloud APIs.
- When you create a VM with the Google Cloud CLI or console you can specify a service account, accept the project default service account, or specify none. When you create an instance by calling the API directly, the default service account is not enabled with the instance. You can add roles to the VM service account or replace it.
- Terraform deployments: you can specify a service account in the `DEPLOYMENT_TYPE.tf` file; if you do not, Terraform deploys the compute instances with the default service account of the project.
- After deployment the host VM and SAP programs might not need all deployment-time permissions; edit the VM service account to remove roles or change the service account.

Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/create (gcloud 593.0.0 help):

```bash
gcloud iam service-accounts create some-account-name \
    --display-name="My Service Account"
```

## Options / Props

### Minimum roles for a service account used for a Terraform SAP deployment

If you use Terraform to deploy your SAP system and specify a service account in the Terraform configuration file, the service account must include at least the following roles (more may be needed depending on the resources and tasks of your programs):

| Role | Required |
| --- | --- |
| Service Account User | Always required |
| Compute Instance Admin | Always required |
| Storage Object Viewer | Required to download installation media from a Cloud Storage bucket during deployment |
| Logs Writer | Required to write deployment or other messages to Logging |

### Roles for related programs

| Program | Roles |
| --- | --- |
| Google Cloud's Agent for SAP | Roles such as Compute Viewer, Monitoring Viewer and Monitoring Metric Writer (see the agent's planning guide, section "Required IAM roles") |
| SAP Data Services replicating SAP data to BigQuery | BigQuery Data Editor and BigQuery Job User |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/security-for-sap/iam-for-sap (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/security-for-sap/iam-for-sap-programs (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/iam/service-accounts/create (gcloud 593.0.0 help). Role names are the display names the source uses; the source does not give `roles/...` identifiers for them.
- The Compute Engine default service account for a project is initially granted the Editor role, which the source says might be too permissive for many enterprise environments.
- Resource-specific IAM information named by the source: BigQuery predefined roles and permissions, Compute Engine access control options, Cloud Logging access control guide, Cloud Monitoring access control.
- IAM in general (roles, service accounts) is covered by the gcp-foundation skill; Compute Engine roles by gcp-compute; BigQuery roles by gcp-bigquery; Logging / Monitoring roles by gcp-observability.

## Related

- [tf-for-sap.md](./tf-for-sap.md)
- [overview-of-sap-on-google-cloud.md](./overview-of-sap-on-google-cloud.md)
