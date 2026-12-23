---
source: https://docs.cloud.google.com/apigee/docs/apihub/provision-terraform
---

# Provision API hub using Terraform

Provision API hub with a Terraform configuration in Cloud Shell or a local shell: project, API enablement, host project registration, service identity, role grants, optional CMEK access and the API hub instance. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

### Procedure

The configuration creates the project `PROJECT_ID` itself, so nothing can be granted or enabled on that project before the first `terraform apply`. Run the steps in this order:

1. Prepare, on existing resources only. Use Cloud Shell (Terraform is already integrated) or a local shell with the gcloud CLI and Terraform installed.
   - The account that runs Terraform needs `roles/resourcemanager.projectCreator` on the organization `ORG_ID` and `roles/billing.user` on the billing account `BILLING_ACCOUNT` (see Notes). Granting roles on an organization or a billing account is covered by the `gcp-foundation` skill.
   - The new project inherits organization policies from `ORG_ID`; the source says the project must not have the `Google Cloud Platform - Resource Location Restriction` organization policy constraint (see Notes).
   - Enable the Cloud Resource Manager and IAM APIs, if they are not already enabled, with the command under "Preparation". It has no `--project`, so it applies to the existing project the gcloud CLI is configured with, not to `PROJECT_ID`.
2. Write `main.tf` with the blocks under "Terraform configuration". With GMEK, include the GMEK instance block. With CMEK, include the Cloud KMS blocks but leave the CMEK instance block out for now.
3. Run the first `terraform init`, `terraform plan` and `terraform apply` (under "Deploy the configuration"). This creates the project, enables the APIs, registers the host project, creates the service identity and grants it its roles; with GMEK it also creates the API hub instance, and the procedure ends here unless step 4 applies.
4. Optional, after the first apply: grant the roles under "Required roles on the created project" to other user accounts that work with API hub in `PROJECT_ID`, with the command under "After the first apply"; `PROJECT_ID` exists from the first apply on. An account other than the one that created the project needs `roles/cloudkms.admin` there for step 5.
5. CMEK only: create the key ring `KEY_RING_ID` and the key `KEY_ID` in `PROJECT_ID`, in `HUB_LOCATION` (the `gcloud kms keyrings create` and `gcloud kms keys create` commands in Step 4 of `provision-cli.md`; Cloud KMS itself is covered by the `gcp-security` skill).
6. CMEK only: add the CMEK instance block to `main.tf` and run `terraform plan` and `terraform apply` again.

### Preparation

Adapted (not in the official docs): the source puts a no-break space (U+00A0) after `cloudresourcemanager.googleapis.com`; it is replaced with a regular space so the shell passes two service names.

```bash
gcloud services enable cloudresourcemanager.googleapis.com  iam.googleapis.com
```

### Terraform configuration (`main.tf`)

All blocks below go into one `main.tf`; the instance blocks are added as described in the procedure (steps 2 and 6).

Project and a 60-second wait:

```hcl
resource "google_project" "project" {
  name       = "PROJECT_NAME"
  project_id = "PROJECT_ID"
  org_id     = "ORG_ID"
  billing_account = "BILLING_ACCOUNT"
  deletion_policy = "DELETE"
}
resource "time_sleep" "wait_60_seconds" {
  create_duration = "60s"
  depends_on = [google_project.project]
}
```

Enable the API hub API:

Adapted (not in the official docs): the attribute reference `google_project.project.PROJECT_ID` is written `google_project.project.project_id`, the attribute the project block above defines.

```hcl
resource "google_project_service" "apihub_service" {
  project = google_project.project.project_id
  service = "apihub.googleapis.com"
  depends_on = [time_sleep.wait_60_seconds]
}
```

Register the host project:

Adapted (not in the official docs): `google_project.project.PROJECT_ID` is written `google_project.project.project_id` (both places).

```hcl
resource "google_apihub_host_project_registration" "apihub_host_project"{
  project = google_project.project.project_id
  location = "HOST_PROJECT_LOCATION"
  host_project_registration_id = google_project.project.project_id
  gcp_project = "projects/${google_project.project.project_id}"
          
  depends_on = [google_project_service.apihub_service]
}
```

Service identity:

Adapted (not in the official docs): `google_project.project.PROJECT_ID` is written `google_project.project.project_id`, `provider = google-beta` is added because the provider documents `google_project_service_identity` as a beta resource, and a `depends_on` on the API hub API enablement is added so the identity is generated after the API is enabled, in the order the source lists the steps.

```hcl
resource "google_project_service_identity" "apihub_service_identity" {
  provider = google-beta
  project  = google_project.project.project_id
  service  = "apihub.googleapis.com"
  depends_on = [google_project_service.apihub_service]
}
```

Grant `apihub.admin` and `apihub.runtimeProjectServiceAgent` to the service identity:

Adapted (not in the official docs): added `project = google_project.project.project_id`, as the sibling CMEK binding block sets it, so the roles are granted on the project this configuration creates.

```hcl
resource "google_project_iam_member" "apihub_service_identity_permission" {
  for_each = toset([
    "roles/apihub.admin",
    "roles/apihub.runtimeProjectServiceAgent"
  ])
  project = google_project.project.project_id
  role    = each.key
  member  = "serviceAccount:${google_project_service_identity.apihub_service_identity.email}"
  depends_on = [google_project_service_identity.apihub_service_identity]
}
```

Optional (CMEK): enable Cloud KMS and grant key access.

Adapted (not in the official docs): `google_project.project.PROJECT_ID` is written `google_project.project.project_id`.

```hcl
resource "google_project_service" "kms_service" {
  project = google_project.project.project_id
  service = "cloudkms.googleapis.com"
  depends_on = [time_sleep.wait_60_seconds]
}
```

Adapted (not in the official docs): `google_project.project.PROJECT_ID` is written `google_project.project.project_id`.

```hcl
resource "google_project_iam_member" "apihub_service_identity_cmek_permission" {
  project    = google_project.project.project_id
  role       = "roles/cloudkms.cryptoKeyEncrypterDecrypter"
  member     = "serviceAccount:${google_project_service_identity.apihub_service_identity.email}"
  depends_on = [google_project_service_identity.apihub_service_identity]
}
```

Optional (CMEK): a key from Cloud KMS Autokey instead of a key you create yourself. Autokey creates the key and grants `roles/cloudkms.cryptoKeyEncrypterDecrypter` on it to the API hub service identity, so the `apihub_service_identity_cmek_permission` resource isn't needed (keep `kms_service`). Enable Cloud KMS Autokey for the project, or a folder that contains it, before Terraform creates the key handle. Because this configuration creates the project, deploy in two stages: first without the key handle and the API hub instance; then enable Autokey, add the key handle and instance, and redeploy.

```hcl
resource "google_kms_key_handle" "apihub_key_handle" {
  project                = "PROJECT_ID"
  name                   = "KEY_HANDLE_ID"
  location               = "HUB_LOCATION"
  resource_type_selector = "apihub.googleapis.com/ApiHubInstance"
  depends_on             = [google_project_service.kms_service]
}
```

In the CMEK instance block below, replace the `cmek_key_name` value with the key from the key handle, and remove `google_project_iam_member.apihub_service_identity_cmek_permission` from its `depends_on`:

```hcl
cmek_key_name = google_kms_key_handle.apihub_key_handle.kms_key
```

API hub instance: put only one of the two blocks below in `main.tf`, the GMEK one or the CMEK one. You can provision only one API hub instance per host project, so with both blocks the second instance fails.

Instance with the default GMEK:

Adapted (not in the official docs): added `project = google_project.project.project_id` and a `depends_on` on the host project registration and the service identity role grants, so the instance is created in the new project only after the steps the source runs before it (Terraform does not apply blocks in file order); added `vertex_location`, which the CMEK block sets and which semantic search needs (`SEMANTIC_SEARCH_BOOLEAN` = `false`).

```hcl
resource "google_apihub_api_hub_instance" "apihub-instance-without-search"{
  project = google_project.project.project_id
  location = "HUB_LOCATION"
  config {
      disable_search = SEMANTIC_SEARCH_BOOLEAN
      vertex_location = "VERTEX_AI_LOCATION"
  }
  depends_on = [
    google_apihub_host_project_registration.apihub_host_project,
    google_project_iam_member.apihub_service_identity_permission
  ]
}
```

Instance with CMEK (instead of the GMEK block). This configuration does not create the key ring and key; add this block only after the first apply and after creating them (procedure steps 5 and 6).

Adapted (not in the official docs): `project = "PROJECT_ID"` is written `google_project.project.project_id`, `location = "LOCATION"` is written `"HUB_LOCATION"` (the key location must match the instance location), and a `depends_on` on the host project registration, the Cloud KMS API enablement and the service identity role grants (including the key access grant) is added, so the instance is created in the new project only after the steps the source runs before it (Terraform does not apply blocks in file order).

```hcl
resource "google_apihub_api_hub_instance" "apihub-instance-search"{
  project = google_project.project.project_id
  api_hub_instance_id = "API_HUB_INSTANCE_ID"
  description = "DESCRIPTION"
  location = "HUB_LOCATION"
  config {
      encryption_type = "CMEK"
      cmek_key_name = "projects/PROJECT_ID/locations/HUB_LOCATION/keyRings/KEY_RING_ID/cryptoKeys/KEY_ID"
      disable_search = SEMANTIC_SEARCH_BOOLEAN
      vertex_location = "VERTEX_AI_LOCATION"
  }
  depends_on = [
    google_apihub_host_project_registration.apihub_host_project,
    google_project_service.kms_service,
    google_project_iam_member.apihub_service_identity_permission,
    google_project_iam_member.apihub_service_identity_cmek_permission
  ]
}
```

### Deploy the configuration

```bash
terraform init
```

```bash
terraform plan
```

```bash
terraform apply
```

For the CMEK second apply (procedure step 6), run `terraform plan` and `terraform apply` again in the same directory.

### After the first apply

Optional (procedure step 4): grant a role on the created project to a user account. Run once for each role under "Required roles on the created project".

```bash
gcloud projects add-iam-policy-binding PROJECT_ID --member="user:USER_IDENTIFIER" --role=ROLE
```

## Options / Props

### Required roles before the first apply

| Role | Granted on |
|---|---|
| `roles/resourcemanager.projectCreator` | The organization `ORG_ID` |
| `roles/billing.user` | The billing account `BILLING_ACCOUNT` |

### Required roles on the created project

The source lists these for your user account. The source's API enablement box says "If you created the project, then you likely already have this permission through the Owner role (`roles/owner`)."

| Role |
|---|
| `roles/serviceusage.serviceUsageAdmin` |
| `roles/serviceusage.serviceUsageViewer` |
| `roles/cloudkms.admin` |
| `roles/apihub.provisioningAdmin` |
| `roles/resourcemanager.projectIamAdmin` |

### Placeholders

| Name | Description |
|---|---|
| `PROJECT_NAME`, `PROJECT_ID` | Name and ID of the Google Cloud project that the configuration creates (the API hub host project). |
| `BILLING_ACCOUNT` | The billing account for the project. |
| `USER_IDENTIFIER` | The identifier for a user account, for example `myemail@example.com`. |
| `ROLE` | A role under "Required roles on the created project". |
| `ORG_ID` | The numeric ID of the Google Cloud organization the new project is created in (the `organization_id` of `organizations/[organization_id]`, for example `1234`); see Notes. |
| `HOST_PROJECT_LOCATION`, `HUB_LOCATION` | The location of the host project / API hub instance; the instance location must equal the host project location. |
| `SEMANTIC_SEARCH_BOOLEAN` | `false` to enable semantic search, `true` otherwise. With `true`, the `vertex_location` line can be removed (see Notes). |
| `VERTEX_AI_LOCATION` | Location of the Vertex AI instance where search data is stored (see https://docs.cloud.google.com/generative-ai-app-builder/docs/locations); the CLI provisioning page says you can use either `us` or `eu`. |
| `API_HUB_INSTANCE_ID` | ID of the API hub instance: 4-40 characters, valid characters `/a-z[0-9]-_/` (see Notes). |
| `DESCRIPTION` | A description of the API hub instance. |
| `KEY_HANDLE_ID` | An ID for the Autokey key handle; `HUB_LOCATION` is where Autokey creates the key. |
| `KEY_RING_ID`, `KEY_ID` | The CMEK key ring and key. They must already exist in the project `PROJECT_ID` and in `HUB_LOCATION` when the CMEK instance block is applied; this configuration does not create them. In Step 4 of `provision-cli.md` they are `KEY_RING_NAME` and `KEY_NAME`, with `YOUR_PROJECT_ID` = `PROJECT_ID` and `KEY_RING_LOCATION` / `KEY_LOCATION` = `HUB_LOCATION`. |

## Notes

- The source also shows Cloud Shell and local-shell setup (`gcloud init`, installing Terraform) and the file-creation step (`mkdir terraform && cd terraform && cat > main.tf`, then `Ctrl+D`); these are omitted here.
- Corrected from the official docs: the source writes `google_project.project.PROJECT_ID` in references; the source's own `google_project` block defines `project_id`, so the references are written `google_project.project.project_id`.
- Corrected from the official docs: the `google_project_iam_member "apihub_service_identity_permission"` block and the GMEK `google_apihub_api_hub_instance "apihub-instance-without-search"` block set no `project`, and the CMEK instance block sets `project = "PROJECT_ID"`. The configuration creates its own project and has no provider block with a default project, while the sibling `apihub_service_identity_cmek_permission` block sets `project = google_project.project.PROJECT_ID` (written `google_project.project.project_id` here); all three now reference the created project. In the Terraform Google provider documentation (v8.12.0), the `project` argument of `google_project_iam_member` is "(Required) The project id of the target project. This is not inferred from the provider." (https://github.com/hashicorp/terraform-provider-google/blob/v8.12.0/website/docs/r/google_project_iam.html.markdown, retrieved 2026-11-30), and for `google_apihub_api_hub_instance` it is "(Optional) ... If it is not provided, the provider project is used." (https://github.com/hashicorp/terraform-provider-google/blob/v8.12.0/website/docs/r/apihub_api_hub_instance.html.markdown, retrieved 2026-11-30).
- Corrected from the official docs: neither instance block depends on the earlier blocks. The source provisions the instance after registering the host project and granting the roles to the service identity; Terraform orders resources only by references and `depends_on`, so both instance blocks now depend on the host project registration and the role grants, and the CMEK block also on the Cloud KMS API enablement (`google_project_service.kms_service`).
- Adapted from the official docs: the `google_project_service_identity` block has no dependency on the API hub API enablement; a `depends_on = [google_project_service.apihub_service]` is added so the identity is generated after the API is enabled, in the order the source lists the steps.
- Corrected from the official docs: the source describes `ORG_ID` as "the ID of the Apigee organization". The value is passed to `google_project.org_id`, the Google Cloud organization the project is created in; in the Discovery document for Cloud Resource Manager v3, `Organization.name` says 'Its format is "organizations/[organization_id]". For example, "organizations/1234".' and `Project.parent` says "A reference to a parent Resource. eg., `organizations/123` or `folders/876`." The Terraform Google provider documentation (v8.12.0) describes `org_id` as "(Optional) The numeric ID of the organization this project belongs to." (https://github.com/hashicorp/terraform-provider-google/blob/v8.12.0/website/docs/r/google_project.html.markdown, retrieved 2026-11-30).
- The Agent Search data store used by Semantic search is not encrypted with your CMEK key; it uses GMEK even when `encryption_type` is `"CMEK"`. To encrypt all stored API hub data exclusively with your CMEK, set `disable_search = true` and omit `vertex_location`.
- Irreversible: the source's `google_project` block sets `deletion_policy = "DELETE"`, so destroying the configuration deletes the project. Try it in a disposable project first.
- Irreversible: with CMEK, if the key is disabled or unavailable for more than 7 days, all data in the API hub instance is permanently deleted and the instance becomes unrecoverable.
- Permissive: the configuration grants `roles/apihub.admin` and `roles/apihub.runtimeProjectServiceAgent` to the API hub service identity, and `roles/cloudkms.cryptoKeyEncrypterDecrypter` at project level to it for CMEK.
- After a recent deprovisioning wait 7 days before provisioning again in the same project (the Apigee organization stays soft-deleted for 7 days). Enabling the API hub API also enables the Apigee API; API hub provisioning creates an Apigee organization if none exists, with no pricing or billing implications.
- The source says the project must not have the `Google Cloud Platform - Resource Location Restriction` organization policy constraint: API hub uses Cloud Scheduler, which falls back to another location where it is not available, and a policy that prevents resources in the fallback location makes provisioning fail (see `provision-cli.md`). Terraform on Google Cloud itself belongs to `gcp-iac`.
- Corrected from the official docs: the source's prerequisites grant roles to your user account with `gcloud projects add-iam-policy-binding PROJECT_ID` and ask you to verify billing for "your Google Cloud project", while `PROJECT_ID` is the project that the `google_project` block creates; before the first apply that project does not exist, and creating it by hand first would conflict with the `google_project` block. This page keeps only grants on existing resources (organization and billing account, from the provider documentation) as preparation, moves the project role grant after the first apply, and orders the steps in one procedure. Billing for the created project is set by its `billing_account` argument.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/provision-terraform (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the `gcloud services enable` command has a no-break space (U+00A0) and a space between `cloudresourcemanager.googleapis.com` and `iam.googleapis.com`; the shell does not split on U+00A0, so the first argument would be the service name followed by U+00A0.
- The source shows the GMEK and CMEK instance blocks one after the other in `main.tf`; the source's own procedure says "You can provision only one API hub instance per host project", so only one of the two belongs in the configuration.
- Corrected from the official docs: the GMEK block sets `disable_search = SEMANTIC_SEARCH_BOOLEAN` without `vertex_location`, while the placeholder says `false` enables semantic search. The CLI provisioning page (https://docs.cloud.google.com/apigee/docs/apihub/provision-cli, retrieved 2026-11-30) says "If you don't specify a location for Vertex AI-based search data, omit this parameter and set the `disableSearch` parameter to `true`", and the provider's search example sets `disable_search = false` with `vertex_location = "us"`, while its basic example without `vertex_location` sets `disable_search = true` (https://github.com/hashicorp/terraform-provider-google/blob/v8.12.0/website/docs/r/apihub_api_hub_instance.html.markdown, retrieved 2026-11-30).
- Corrected from the official docs: the CMEK block sets `location = "LOCATION"`, a placeholder the source does not define, while `cmek_key_name` uses `HUB_LOCATION`; the provider documents `cmek_key_name` as "`projects/([^/]+)/locations/([^/]+)/keyRings/([^/]+)/cryptoKeys/([^/]+)`, where the location must match the instance location" (https://github.com/hashicorp/terraform-provider-google/blob/v8.12.0/website/docs/r/apihub_api_hub_instance.html.markdown, retrieved 2026-11-30), so the block uses `HUB_LOCATION` for both.
- Corrected from the official docs: the source's `google_project_service_identity` block has no `provider`. The provider documentation says "These resources are in beta, and should be used with the terraform-provider-google-beta provider." and its example sets `provider = google-beta` (https://github.com/hashicorp/terraform-provider-google/blob/v8.12.0/website/docs/r/project_service_identity.html.markdown, retrieved 2026-11-30).
- Prerequisite (CMEK): the configuration grants `roles/cloudkms.cryptoKeyEncrypterDecrypter` on the created project, so the key ring and key belong in that project. The source neither creates them nor says when to create them; this page leaves their creation out of scope and states it as a prerequisite of the CMEK block. Creating key rings and keys is in `provision-cli.md` (Step 4) and, for Cloud KMS in general, in the `gcp-security` skill.
- Roles from the provider documentation: "The user or service account that is running Terraform when creating a `google_project` resource must have `roles/resourcemanager.projectCreator` on the specified organization", and for `billing_account` it "must have at minimum Billing Account User privileges (`roles/billing.user`) on the billing account" (https://github.com/hashicorp/terraform-provider-google/blob/v8.12.0/website/docs/r/google_project.html.markdown, retrieved 2026-11-30). The source's role list does not include them, and the `gcloud projects add-iam-policy-binding PROJECT_ID` command does not grant them: they are granted on the organization and on the billing account, not on a project, so they are the only roles to prepare before the first apply.
- `API_HUB_INSTANCE_ID`: the provider documents `api_hub_instance_id` as "This value should be 4-40 characters, and valid characters are `/a-z[0-9]-_/`." and says "Currently, only one ApiHub instance is allowed for each project. Currently, updation/deletion of ApiHub instance is not allowed." (https://github.com/hashicorp/terraform-provider-google/blob/v8.12.0/website/docs/r/apihub_api_hub_instance.html.markdown, retrieved 2026-11-30).

## Related

- [provision-cli.md](./provision-cli.md)
- [deprovision.md](./deprovision.md)
- [iam-roles.md](./iam-roles.md)
