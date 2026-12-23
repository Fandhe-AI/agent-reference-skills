---
source: https://firebase.google.com/docs/projects/terraform/get-started
---

# Terraform (3/3): Samples and troubleshooting

Resources for single products, and solutions for typical errors.

## Signature / Usage

Adapted (not in the official docs): each official sample repeats the project, the APIs, and three apps. The samples here contain only the resources of the product. Add them to the configuration of [part 1](./terraform-get-started-1.md), and add the APIs of the table below to `google_project_service.default`.

### Authentication with Identity Platform

This upgrade **cannot be undone** and has its own prices.

Adapted (not in the official docs): only email sign-in with a required password. The official sample also turns on anonymous and phone sign-in, sign-in without a password, duplicate email addresses, and a blocking function.

```terraform
# Creates an Identity Platform config.
# Also enables Firebase Authentication with Identity Platform in the project if not.
resource "google_identity_platform_config" "auth" {
  provider = google-beta
  project  = google_firebase_project.default.project

  sign_in {
    email {
      enabled = true
      password_required = true
    }
  }

  # Configures authorized domains.
  authorized_domains = [
    "${google_project.default.project_id}.firebaseapp.com",
    "${google_project.default.project_id}.web.app",
  ]
}
```

### Firestore with Security Rules

Adapted (not in the official docs): the resource names of [part 1](./terraform-get-started-1.md) are used.

```terraform
# Provisions the Firestore database instance.
resource "google_firestore_database" "firestore" {
  provider                    = google-beta
  project                     = google_firebase_project.default.project
  name                        = "(default)"
  # See available locations: https://firebase.google.com/docs/firestore/locations
  location_id                 = "name-of-region"
  # "FIRESTORE_NATIVE" is required to use Firestore with Firebase SDKs, authentication, and Firebase Security Rules.
  type                        = "FIRESTORE_NATIVE"
  concurrency_mode            = "OPTIMISTIC"
}

# Creates a ruleset of Firestore Security Rules from a local file.
resource "google_firebaserules_ruleset" "firestore" {
  provider = google-beta
  project  = google_firestore_database.firestore.project
  source {
    files {
      name = "firestore.rules"
      # Write security rules in a local file named "firestore.rules".
      # Learn more: https://firebase.google.com/docs/firestore/security/get-started
      content = file("firestore.rules")
    }
  }
}

# Releases the ruleset for the Firestore instance.
resource "google_firebaserules_release" "firestore" {
  provider     = google-beta
  name         = "cloud.firestore"  # must be cloud.firestore
  ruleset_name = google_firebaserules_ruleset.firestore.name
  project      = google_firestore_database.firestore.project
}

# Adds a new Firestore index.
resource "google_firestore_index" "indexes" {
  provider = google-beta
  project  = google_firestore_database.firestore.project

  collection  = "quiz"
  query_scope = "COLLECTION"

  fields {
    field_path = "question"
    order      = "ASCENDING"
  }

  fields {
    field_path = "answer"
    order      = "ASCENDING"
  }
}
```

A `firestore.rules` file that lets **every signed-in user** read, create, and update documents of one collection. Restrict it to the owner of the data for a real app:

```text
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /some_collection/{document} {
      allow read, create, update: if request.auth != null;
    }
  }
}
```

### Realtime Database

The Security Rules must be deployed with other tools. Deploy them before you store data.

Adapted (not in the official docs): the resource names of [part 1](./terraform-get-started-1.md) are used.

```terraform
# Provisions the default Realtime Database default instance.
resource "google_firebase_database_instance" "database" {
  provider    = google-beta
  project     = google_firebase_project.default.project
  # See available locations: https://firebase.google.com/docs/database/locations
  region      = "name-of-region"
  # This value will become the first segment of the database's URL.
  instance_id = "${google_project.default.project_id}-default-rtdb"
  type        = "DEFAULT_DATABASE"
}
```

For more instances, set another `instance_id` and `type = "USER_DATABASE"`. They need the Blaze plan.

### Additional Cloud Storage bucket

Adapted (not in the official docs): the resource names of [part 1](./terraform-get-started-1.md) are used.

```terraform
# Provisions a Cloud Storage bucket.
resource "google_storage_bucket" "bucket-1" {
  provider = google-beta
  project  = google_firebase_project.default.project
  name     = "name-of-storage-bucket"
  # See available locations: https://cloud.google.com/storage/docs/locations#available-locations
  location = "name-of-region-for-bucket"
}

# Makes the first Storage bucket accessible for Firebase SDKs, authentication, and Firebase Security Rules.
resource "google_firebase_storage_bucket" "bucket-1" {
  provider  = google-beta
  project   = google_firebase_project.default.project
  bucket_id = google_storage_bucket.bucket-1.name
}

# Creates a ruleset of Firebase Security Rules from a local file.
resource "google_firebaserules_ruleset" "storage" {
  provider = google-beta
  project  = google_firebase_project.default.project
  source {
    files {
      # Write security rules in a local file named "storage.rules"
      # Learn more: https://firebase.google.com/docs/storage/security/get-started
      name    = "storage.rules"
      content = file("storage.rules")
    }
  }
}

# Releases the ruleset to the first Storage bucket.
resource "google_firebaserules_release" "bucket-1" {
  provider     = google-beta
  name         = "firebase.storage/${google_storage_bucket.bucket-1.name}"
  ruleset_name = "projects/${google_project.default.project_id}/rulesets/${google_firebaserules_ruleset.storage.name}"
  project      = google_firebase_project.default.project
}
```

### SQL Connect service

Adapted (not in the official docs): the resource names of [part 1](./terraform-get-started-1.md) are used.

```terraform
# Create a Firebase Data Connect service
resource "google_firebase_data_connect_service" "dataconnect-default" {
  project         = google_firebase_project.default.project
  location        = "name-of-region-for-service"
  service_id      = "${google_firebase_project.default.project}-default-fdc"
  deletion_policy = "DEFAULT"
}
```

This official resource has no `provider` line, so it uses the provider `google`. Configure that provider, or add `provider = google-beta`.

### App Check for a web app

Corrected: the official Firestore sample has no `enforcement_mode`. According to the [provider documentation](https://registry.terraform.io/providers/hashicorp/google-beta/latest/docs/resources/firebase_app_check_service_config), App Check is then **not enforced**. The value is set here.

```terraform
# Allows the web app to use reCAPTCHA Enterprise with App Check
resource "google_firebase_app_check_recaptcha_enterprise_config" "appcheck" {
  provider = google-beta

  project   = google_firebase_project.default.project
  app_id    = google_firebase_web_app.default.app_id
  site_key  = "your site key"
  token_ttl = "7200s" # Optional

  depends_on = [google_project_service.default]
}

# Enable enforcement of App Check for Firestore
resource "google_firebase_app_check_service_config" "firestore" {
  provider = google-beta

  project          = google_firebase_project.default.project
  service_id       = "firestore.googleapis.com"
  enforcement_mode = "ENFORCED"

  depends_on = [google_project_service.default]
}
```

For an app that already has users, start with `UNENFORCED` and look at the metrics. With `ENFORCED`, app versions without App Check lose access. For AI Logic, the official sample uses the `service_id` `firebaseml.googleapis.com`.

### App Hosting backend from GitHub

Adapted (not in the official docs): the resource names of [part 1](./terraform-get-started-1.md) are used.

```terraform
# Creates a Firebase App Hosting Backend
resource "google_firebase_app_hosting_backend" "example" {
  provider = google-beta
  project  = google_firebase_project.default.project

  # Choose the region closest to your users
  location         = "name-of-region-for-service"
  backend_id       = "name-of-backend-for-service"
  app_id           = google_firebase_web_app.default.app_id
  display_name     = "My Backend"
  serving_locality = "GLOBAL_ACCESS"
  service_account  = google_service_account.service_account.email

  codebase {
    repository = google_developer_connect_git_repository_link.my-repository.name
    root_directory = "/"
  }
}

# Creates the service account for Firebase App Hosting
resource "google_service_account" "service_account" {
  provider = google-beta
  project  = google_firebase_project.default.project

  # Must be firebase-app-hosting-compute
  account_id                   = "firebase-app-hosting-compute"
  display_name                 = "Firebase App Hosting compute service account"

  # Do not throw if already exists
  create_ignore_already_exists = true
}

# Adds permission to the App Hosting service account
resource "google_project_iam_member" "app_hosting_sa" {
  provider = google-beta
  project  = google_firebase_project.default.project

  for_each = toset([
    "roles/developerconnect.readTokenAccessor",
    "roles/firebase.sdkAdminServiceAgent",
    "roles/firebaseapphosting.computeRunner"
  ])

  role   = each.key
  member = google_service_account.service_account.member
}

# Configures auto rollout from GitHub
resource "google_firebase_app_hosting_traffic" "example" {
  provider = google-beta

  project  = google_firebase_app_hosting_backend.example.project
  location = google_firebase_app_hosting_backend.example.location
  backend  = google_firebase_app_hosting_backend.example.backend_id

  rollout_policy {
    codebase_branch = "main" # Or another branch
  }
}
```

The connection to GitHub:

Adapted (not in the official docs): the resource names of [part 1](./terraform-get-started-1.md) are used.

```terraform
# Provisions Service Agent for Developer Connect
resource "google_project_service_identity" "devconnect-p4sa" {
  provider = google-beta
  project  = google_firebase_project.default.project

  service  = "developerconnect.googleapis.com"
}

# Adds permission to Developer Connect Service Agent to manager GitHub tokens
resource "google_project_iam_member" "devconnect-secret" {
  provider = google-beta
  project  = google_firebase_project.default.project

  role     = "roles/secretmanager.admin"
  member   = google_project_service_identity.devconnect-p4sa.member
}

# Connects to a GitHub account
resource "google_developer_connect_connection" "my-connection" {
  provider = google-beta
  project  = google_firebase_project.default.project

  # Must match the google_firebase_app_hosting_backend's location
  location = "name-of-region-for-service"

  # Must be `firebase-app-hosting-github-oauth`
  connection_id = "firebase-app-hosting-github-oauth"
  github_config {
    github_app = "FIREBASE"
  }
  depends_on = [google_project_iam_member.devconnect-secret]
}

# Follow the next steps to set up the GitHub connection
# Tip: Run terraform refresh to obtain the output
output "next_steps" {
  description = "Follow the action_uri if present to continue setup"
  value = google_developer_connect_connection.my-connection.installation_state
}

# Links a GitHub repo to the project
resource "google_developer_connect_git_repository_link" "my-repository" {
  provider = google-beta
  project  = google_firebase_project.default.project
  location = google_developer_connect_connection.my-connection.location

  git_repository_link_id = "my-repo-id"
  parent_connection = google_developer_connect_connection.my-connection.connection_id
  clone_uri = "https://github.com/myuser/myrepo.git"
}
```

Every push to the branch then goes to production. Protect the branch.

## Options / Props

### APIs to add

| Sample | APIs |
| --- | --- |
| Authentication | `identitytoolkit.googleapis.com` |
| Firestore | `firestore.googleapis.com`, `firebaserules.googleapis.com` |
| Realtime Database | `firebasedatabase.googleapis.com` |
| Cloud Storage | `storage.googleapis.com`, `firebasestorage.googleapis.com`, `firebaserules.googleapis.com` |
| SQL Connect | `firebasedataconnect.googleapis.com` |
| App Check | `firebaseappcheck.googleapis.com`, `recaptchaenterprise.googleapis.com` |
| App Hosting | `firebaseapphosting.googleapis.com`, `developerconnect.googleapis.com` |

### Errors

| Error | Solution |
| --- | --- |
| `Firebase Tos Not Accepted` | Accept the Firebase Terms of Service with the same user account in the Firebase console |
| `IAM authority does not have the permission` after `apply` | Wait a few minutes, and run `terraform apply` again |
| `ALREADY_EXISTS` when you repeat `apply` | Import the resource with `terraform import`, then run `apply` again |
| `Error creating Index: ... Concurrent access -- try again` | Run `terraform apply` again |
| `you may need to specify 'X-Goog-User-Project' HTTP header` | Set `project` in the resource, and use the provider with `user_project_override = true` |
| The project ID already exists | Use another ID. If the project is yours from an interrupted `apply`, import it (see Notes) |
| `Error 409: Database already exists` | App Engine already created the default Firestore database. It cannot move to another location |

## Notes

- `ruleset_name` of a release accepts `name` of the ruleset with or without `projects/PROJECT_ID/rulesets/` before it. The attribute `name` contains only the ID, and the provider builds the full name from the last part of the value. The official samples use both forms.
- To continue with your own project after an interrupted `apply`, run `terraform import google_project.default PROJECT_ID`, then `terraform import google_firebase_project.default PROJECT_ID`.
- A database that App Engine created is in Datastore mode, which the Firebase SDKs cannot use. A change of the mode needs an **empty database**, so all data must be deleted. Export it first.
- `terraform destroy` depends on the resource. The default `deletion_policy` is `PREVENT` for [`google_project`](https://registry.terraform.io/providers/hashicorp/google-beta/latest/docs/resources/google_project) (the command fails) and `ABANDON` for `google_firestore_database` (the database stays). For `google_firebase_database_instance` **the instance and its data are deleted**: it is purged after a 20-day deleted state; the default instance cannot be deleted and is only disabled. With the `~> 6.0` provider of part 1, this resource has no `deletion_policy` argument (checked in 6.50.0); newer 7.x versions have it, with the default `DELETE`. Set `deletion_policy` explicitly, where the resource has it, for data that must stay.
- `~> 6.0` in part 1 is the version of the official page. The provider has newer major versions. Read their upgrade guides before you change it.
- The official page also has samples for a manual App Hosting build, AI Logic, and an extension.
- Source: https://firebase.google.com/docs/projects/terraform/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Workflow](./terraform-get-started-1.md)
- [Supported resources](./terraform-get-started-2.md)
- [App Hosting](../app-hosting/overview.md)
