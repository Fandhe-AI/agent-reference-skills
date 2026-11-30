---
source: https://docs.cloud.google.com/apigee/docs/apihub/provision-terraform
---

# Provision API hub using Terraform

Provision API hub with a Terraform configuration in Cloud Shell or a local shell: project, API enablement, host project registration, service identity, role grants, optional CMEK access and the API hub instance. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

### Grant roles to your user account

Run once for each required role.

```bash
gcloud projects add-iam-policy-binding PROJECT_ID --member="user:USER_IDENTIFIER" --role=ROLE
```

Adapted (not in the official docs): the source puts a no-break space (U+00A0) after `cloudresourcemanager.googleapis.com`; it is replaced with a regular space so the shell passes two service names.

```bash
gcloud services enable cloudresourcemanager.googleapis.com  iam.googleapis.com
```

### Terraform configuration (`main.tf`)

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

Adapted (not in the official docs): `google_project.project.PROJECT_ID` is written `google_project.project.project_id`.

```hcl
resource "google_project_service_identity" "apihub_service_identity" {
  project  = google_project.project.project_id
  service  = "apihub.googleapis.com"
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

API hub instance: put only one of the two blocks below in `main.tf`, the GMEK one or the CMEK one. You can provision only one API hub instance per host project, so with both blocks the second instance fails.

Instance with the default GMEK:

Adapted (not in the official docs): added `project = google_project.project.project_id` and a `depends_on` on the host project registration and the service identity role grants, so the instance is created in the new project only after the steps the source runs before it (Terraform does not apply blocks in file order).

```hcl
resource "google_apihub_api_hub_instance" "apihub-instance-without-search"{
  project = google_project.project.project_id
  location = "HUB_LOCATION"
  config {
      disable_search = SEMANTIC_SEARCH_BOOLEAN
  }
  depends_on = [
    google_apihub_host_project_registration.apihub_host_project,
    google_project_iam_member.apihub_service_identity_permission
  ]
}
```

Instance with CMEK (instead of the GMEK block):

Adapted (not in the official docs): `project = "PROJECT_ID"` is written `google_project.project.project_id`, and a `depends_on` on the host project registration and the service identity role grants (including the key access grant) is added, so the instance is created in the new project only after the steps the source runs before it (Terraform does not apply blocks in file order).

```hcl
resource "google_apihub_api_hub_instance" "apihub-instance-search"{
  project = google_project.project.project_id
  api_hub_instance_id = "API_HUB_INSTANCE_ID"
  description = "DESCRIPTION"
  location = "LOCATION"
  config {
      encryption_type = "CMEK"
      cmek_key_name = "projects/PROJECT_ID/locations/HUB_LOCATION/keyRings/KEY_RING_ID/cryptoKeys/KEY_ID"
      disable_search = SEMANTIC_SEARCH_BOOLEAN
      vertex_location = "VERTEX_AI_LOCATION"
  }
  depends_on = [
    google_apihub_host_project_registration.apihub_host_project,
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

## Options / Props

### Required roles for your user account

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
| `ORG_ID` | The numeric ID of the Google Cloud organization the new project is created in (the `organization_id` of `organizations/[organization_id]`, for example `1234`); see Notes. |
| `HOST_PROJECT_LOCATION`, `HUB_LOCATION` | The location of the host project / API hub instance; the instance location must equal the host project location. |
| `SEMANTIC_SEARCH_BOOLEAN` | `false` to enable semantic search, `true` otherwise. |
| `VERTEX_AI_LOCATION` | Location of the Vertex AI instance where search data is stored (see https://docs.cloud.google.com/generative-ai-app-builder/docs/locations). |

## Notes

- The source also shows Cloud Shell and local-shell setup (`gcloud init`, installing Terraform) and the file-creation step (`mkdir terraform && cd terraform && cat > main.tf`, then `Ctrl+D`); these are omitted here.
- Corrected from the official docs: the source writes `google_project.project.PROJECT_ID` in references; the source's own `google_project` block defines `project_id`, so the references are written `google_project.project.project_id`.
- Corrected from the official docs: the `google_project_iam_member "apihub_service_identity_permission"` block and the GMEK `google_apihub_api_hub_instance "apihub-instance-without-search"` block set no `project`, and the CMEK instance block sets `project = "PROJECT_ID"`. The configuration creates its own project and has no provider block with a default project, while the sibling `apihub_service_identity_cmek_permission` block sets `project = google_project.project.PROJECT_ID` (written `google_project.project.project_id` here); all three now reference the created project. In the Terraform Google provider documentation (v8.12.0), the `project` argument of `google_project_iam_member` is "(Required) The project id of the target project. This is not inferred from the provider." (https://github.com/hashicorp/terraform-provider-google/blob/v8.12.0/website/docs/r/google_project_iam.html.markdown, retrieved 2026-11-30), and for `google_apihub_api_hub_instance` it is "(Optional) ... If it is not provided, the provider project is used." (https://github.com/hashicorp/terraform-provider-google/blob/v8.12.0/website/docs/r/apihub_api_hub_instance.html.markdown, retrieved 2026-11-30).
- Corrected from the official docs: neither instance block depends on the earlier blocks. The source provisions the instance after registering the host project and granting the roles to the service identity; Terraform orders resources only by references and `depends_on`, so both instance blocks now depend on the host project registration and the role grants.
- Corrected from the official docs: the source describes `ORG_ID` as "the ID of the Apigee organization". The value is passed to `google_project.org_id`, the Google Cloud organization the project is created in; in the Discovery document for Cloud Resource Manager v3, `Organization.name` says 'Its format is "organizations/[organization_id]". For example, "organizations/1234".' and `Project.parent` says "A reference to a parent Resource. eg., `organizations/123` or `folders/876`." The Terraform Google provider documentation (v8.12.0) describes `org_id` as "(Optional) The numeric ID of the organization this project belongs to." (https://github.com/hashicorp/terraform-provider-google/blob/v8.12.0/website/docs/r/project.html.markdown, retrieved 2026-11-30).
- Irreversible: the source's `google_project` block sets `deletion_policy = "DELETE"`, so destroying the configuration deletes the project. Try it in a disposable project first.
- Irreversible: with CMEK, if the key is disabled or unavailable for more than 7 days, all data in the API hub instance is permanently deleted and the instance becomes unrecoverable.
- Permissive: the configuration grants `roles/apihub.admin` and `roles/apihub.runtimeProjectServiceAgent` to the API hub service identity, and `roles/cloudkms.cryptoKeyEncrypterDecrypter` at project level to it for CMEK.
- After a recent deprovisioning wait 7 days before provisioning again in the same project (the Apigee organization stays soft-deleted for 7 days). Enabling the API hub API also enables the Apigee API; API hub provisioning creates an Apigee organization if none exists, with no pricing or billing implications.
- The project must not have the `Google Cloud Platform - Resource Location Restriction` organization policy constraint; see `provision-cli.md`. Terraform on Google Cloud itself belongs to `gcp-iac`.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/provision-terraform (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the `gcloud services enable` command has a no-break space (U+00A0) and a space between `cloudresourcemanager.googleapis.com` and `iam.googleapis.com`; the shell does not split on U+00A0, so the first argument would be the service name followed by U+00A0.
- The source shows the GMEK and CMEK instance blocks one after the other in `main.tf`; the source's own procedure says "You can provision only one API hub instance per host project", so only one of the two belongs in the configuration.

## Related

- [provision-cli.md](./provision-cli.md)
- [deprovision.md](./deprovision.md)
- [iam-roles.md](./iam-roles.md)
