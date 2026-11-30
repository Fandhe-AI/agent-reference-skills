---
source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/terraform-overview
---

# Terraform for Apigee overview

HashiCorp Terraform is an Infrastructure as Code (IaC) tool that you can use to provision and configure Apigee using code. You write Terraform files that describe the desired configuration; when you apply it, Terraform creates an execution plan and performs the operations needed to configure Apigee.

## Signature / Usage

### Prepare the environment

1. Use Cloud Shell (Terraform is already integrated) or a local shell: install the Google Cloud CLI, sign in with your federated identity first if you use an external identity provider (IdP), initialize the CLI, and install Terraform.
2. Verify that billing is enabled for your Google Cloud project.
3. Enable the Cloud Resource Manager and Identity, Access Management (IAM) APIs.
4. Ensure the project doesn't have the `Google Cloud Platform - Resource Location Restriction` organization policy constraint added. The data residency and hosting pages state it differently: the constraint can stay if it allows `global` (without data residency) or does not exclude the control plane data region (with data residency); see drz-concepts.md and configure-hosting.md.

Initialize the gcloud CLI in a local shell:

```bash
gcloud init
```

Enable the Cloud Resource Manager and IAM APIs, if they are not already enabled:

Adapted (not in the official docs): the source puts a no-break space (U+00A0) after `cloudresourcemanager.googleapis.com`; it is replaced with a regular space so the shell passes two service names.

```bash
gcloud services enable cloudresourcemanager.googleapis.com  iam.googleapis.com
```

## Options / Props

### Terraform support for Apigee features

| Apigee feature or functionality | Terraform support summary | More information |
|---|---|---|
| Provision Apigee | Provision Apigee instances using Terraform. | Provisioning options (Apigee documentation) |
| Provision Apigee API hub | Configure and manage API hub using Terraform. | Provision API hub with Terraform (Apigee API hub documentation) |
| Configure Advanced API Security | Configure risk assessment security profiles and monitoring conditions (v2). Configure abuse detection exclusion lists. Configure security actions. | Configure Advanced API Security with Terraform (Apigee documentation) |

## Notes

- To enable APIs you need the `serviceusage.services.enable` permission. If you created the project you likely have it through the Owner role (`roles/owner`); otherwise it comes from the Service Usage Admin role (`roles/serviceusage.serviceUsageAdmin`).
- The list of features might not be exhaustive. Find all Terraform resources for Apigee in the Google Cloud Platform Cloud Foundation Fabric repository (`modules/apigee`, https://github.com/GoogleCloudPlatform/cloud-foundation-fabric/tree/master/modules/apigee) and the HashiCorp Google provider documentation for Apigee (https://registry.terraform.io/providers/hashicorp/google/latest/docs/resources/apigee_organization). Always check them for the latest functionality.
- Cloud KMS Autokey is compatible with Apigee only when you create organizations and runtime instances by using Terraform or the Apigee API (see [cmek-concepts.md](./cmek-concepts.md)).
- The source's Terraform page contains no `.tf` example; no Terraform code was added. Terraform on Google Cloud in general is covered by `gcp-iac`; Advanced API Security by `gcp-apigee`.
- Source inconsistency: this page says the project must not have the `Google Cloud Platform - Resource Location Restriction` constraint, while the data residency page (https://docs.cloud.google.com/apigee/docs/api-platform/get-started/drz-concepts, retrieved 2026-11-30) says that without data residency it must be `global` and with data residency it must not exclude the control plane data region, and the hosting page (https://docs.cloud.google.com/apigee/docs/api-platform/get-started/configure-hosting) says to confirm it is set to `global` when you provision without data residency.
- For Terraform support issues see https://docs.cloud.google.com/docs/terraform/getting-support.
- Source: https://docs.cloud.google.com/apigee/docs/api-platform/get-started/terraform-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the `gcloud services enable` command has a no-break space (U+00A0) and a space between `cloudresourcemanager.googleapis.com` and `iam.googleapis.com`; the shell does not split on U+00A0, so the first argument would be the service name followed by U+00A0.

## Related

- [gcloud-get-started.md](./gcloud-get-started.md)
- [cmek-concepts.md](./cmek-concepts.md)
