---
source: https://firebase.google.com/docs/projects/terraform/get-started
---

# Terraform (1/3): Workflow (Preview)

Create Firebase projects and their resources from Terraform configuration files.

## Signature / Usage

### 1. Requirements

- Terraform and the gcloud CLI are installed, and you are signed in with a user or service account.
- If you use a user account, it has accepted the Firebase Terms of Service. This is the case if the account can view a project in the Firebase console.
- The account may create projects, also according to the policies of the organization.

### 2. Providers

Put this at the top of `main.tf`, or in `provider.tf` in the same directory:

```terraform
# Terraform configuration to set up providers by version.
terraform {
  required_providers {
    google-beta = {
      source  = "hashicorp/google-beta"
      version = "~> 6.0"
    }
  }
}

# Configures the provider to use the resource block's specified project for quota checks.
provider "google-beta" {
  user_project_override = true
}

# Configures the provider to not use the resource block's specified project for quota checks.
# This provider should only be used during project creation and initializing services.
provider "google-beta" {
  alias = "no_user_project_override"
  user_project_override = false
}
```

### 3. Project and app

Adapted (not in the official docs): the official example with a web app instead of an Android app.

```terraform
# Creates a new Google Cloud project.
resource "google_project" "default" {
  provider   = google-beta.no_user_project_override

  name       = "Project Display Name"
  project_id = "project-id-for-new-project"
  # Required for any service that requires the Blaze pricing plan
  # (like Firebase Authentication with GCIP)
  billing_account = "000000-000000-000000"

  # Required for the project to display in any list of Firebase projects.
  labels = {
    "firebase" = "enabled"
  }
}

# Enables required APIs.
resource "google_project_service" "default" {
  provider = google-beta.no_user_project_override
  project  = google_project.default.project_id
  for_each = toset([
    "cloudbilling.googleapis.com",
    "cloudresourcemanager.googleapis.com",
    "firebase.googleapis.com",
    # Enabling the ServiceUsage API allows the new project to be quota checked from now on.
    "serviceusage.googleapis.com",
  ])
  service = each.key

  # Don't disable the service if the resource block is removed by accident.
  disable_on_destroy = false
}

# Enables Firebase services for the new project created above.
resource "google_firebase_project" "default" {
  provider = google-beta
  project  = google_project.default.project_id

  # Waits for the required APIs to be enabled.
  depends_on = [
    google_project_service.default
  ]
}

# Creates a Firebase Web App in the new project created above.
resource "google_firebase_web_app" "default" {
  provider = google-beta

  project      = google_project.default.project_id
  display_name = "My Web app"

  # Wait for Firebase to be enabled in the Google Cloud project before creating this App.
  depends_on = [
    google_firebase_project.default,
  ]
}
```

### 4. Run Terraform

Adapted (not in the official docs): `terraform plan` between `init` and `apply`.

```bash
terraform init
terraform plan
terraform apply
terraform show
```

`terraform apply` changes real resources. Read the plan first, in particular every line with *destroy* or *replace*. For a database, a replacement can delete the data.

## Options / Props

| Attribute | Where | Description |
| --- | --- | --- |
| `project` | `resource` | Project of the resource. Set it in every resource |
| `user_project_override` | `provider` | `true`: check the quota of your project. `false`: only to create the project and enable the APIs |
| `billing_account` | `google_project` | Billing account. The project is then on the Blaze plan and can cause costs |
| `disable_on_destroy` | `google_project_service` | `false` keeps the API enabled when the block is removed |

## Notes

- The support is a preview. Use it carefully in production.
- The Terraform state can contain sensitive values. Do not commit `terraform.tfstate`; use a remote backend with restricted access.
- Terraform registers the app, but the code still needs the [configuration object](../web-setup/setup.md).
- Source: https://firebase.google.com/docs/projects/terraform/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Supported resources](./terraform-get-started-2.md)
- [Samples and troubleshooting](./terraform-get-started-3.md)
- [Understand Firebase projects](./learn-more.md)
