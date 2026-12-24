---
source: https://firebase.google.com/docs/projects/terraform/get-started
---

# Terraform (2/3): Supported resources

Terraform resources for Firebase products, and what Terraform cannot do.

## Signature / Usage

Use the provider `google-beta` from [part 1](./terraform-get-started-1.md) for all resources:

```terraform
# Creates a Firebase Web App in the new project created above.
resource "google_firebase_web_app" "auth" {
  provider     = google-beta
  project      = google_firebase_project.auth.project
  display_name = "My Web app"
}
```

## Options / Props

### Projects, apps, and Authentication

| Resource | Purpose |
| --- | --- |
| `google_firebase_project` | Enable Firebase in a Google Cloud project |
| `google_firebase_web_app`, `google_firebase_android_app`, `google_firebase_apple_app` | Register an app |
| `google_identity_platform_config` | Enable Authentication with Identity Platform; sign-in methods, blocking functions, authorized domains |
| `google_identity_platform_default_supported_idp_config` | Common providers, such as Google, Facebook, or Apple |
| `google_identity_platform_oauth_idp_config` | Other OAuth providers |
| `google_identity_platform_inbound_saml_config` | SAML |

### Backend products

| Resource | Purpose |
| --- | --- |
| `google_firebase_app_hosting_backend` | App Hosting backend, with the GitHub repository |
| `google_firebase_app_hosting_build` | Build of a backend |
| `google_firebase_app_hosting_traffic` | Rollout of a build, or continuous deployment |
| `google_firebase_data_connect_service` | SQL Connect service |
| `google_firebase_database_instance` | Realtime Database instance |
| `google_firestore_database` | Firestore database. Set `type = "FIRESTORE_NATIVE"` |
| `google_firestore_index`, `google_firestore_document` | Index, and a document with seed data |
| `google_firebase_storage_bucket` | Make an existing bucket available to Firebase |
| `google_storage_bucket_object` | Add an object to a bucket |
| `google_firebaserules_ruleset`, `google_firebaserules_release` | Security Rules for Firestore and Cloud Storage. A ruleset has no effect until a release points to it |
| `google_firebase_extensions_instance` | Install or update an extension |

### App Check

| Resource | Purpose |
| --- | --- |
| `google_firebase_app_check_service_config` | Enforcement for a service |
| `google_firebase_app_check_recaptcha_enterprise_config`, `google_firebase_app_check_recaptcha_v3_config` | Web apps |
| `google_firebase_app_check_play_integrity_config` | Android apps |
| `google_firebase_app_check_app_attest_config`, `google_firebase_app_check_device_check_config` | Apple apps |
| `google_firebase_app_check_debug_token` | Debug tokens for tests |

## Notes

- **Authentication:** the upgrade to Identity Platform needs the Blaze plan, has its own [prices](https://cloud.google.com/identity-platform/pricing), and **cannot be undone** with `terraform destroy`.
- Not supported: multi-factor authentication, and Security Rules of the Realtime Database. Deploy those rules with the [Firebase CLI](../cli/overview.md).
- Since October 30, 2024, Terraform cannot create the **default** Cloud Storage bucket. Use the Firebase console or the REST method `projects.defaultBucket.create`.
- Do not put real user data in `google_firestore_document` or `google_storage_bucket_object`.
- Corrected: the official list writes `identity_platform_oauth_idp_config` without the prefix `google_`.
- The arguments of each resource are in the [provider documentation](https://registry.terraform.io/providers/hashicorp/google-beta/latest/docs).
- Source: https://firebase.google.com/docs/projects/terraform/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Workflow](./terraform-get-started-1.md)
- [Samples and troubleshooting](./terraform-get-started-3.md)
