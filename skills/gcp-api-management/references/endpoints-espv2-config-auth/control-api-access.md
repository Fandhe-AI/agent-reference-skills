---
source: https://docs.cloud.google.com/endpoints/docs/openapi/control-api-access
---

# Control Access to Your API (IAM Roles)

Endpoints uses IAM roles to grant and revoke access at the API (service) level, to a user, a service account, or a Google Group. By default, only the project owner can manage access to an API. This page merges the access control overview and the grant / revoke procedures.

## Signature / Usage

### Grant access with gcloud

Grant a role to a user:

```bash
gcloud endpoints services add-iam-policy-binding example-service-name \
  --member='user:example-user@gmail.com' \
  --role='roles/servicemanagement.admin'
```

Grant a role to a service account:

```bash
gcloud endpoints services add-iam-policy-binding example-service-name \
  --member='serviceAccount:example-service-account@example-project.iam.gserviceaccount.com' \
  --role='roles/servicemanagement.configEditor'
```

Grant a role to a Google Group:

```bash
gcloud endpoints services add-iam-policy-binding example-service-name \
  --member='group:example-group@googlegroups.com' \
  --role='roles/servicemanagement.configEditor'
```

### Revoke access with gcloud

Remove the IAM role from the member who previously had it.

Adapted (not in the official docs): the source removes `roles/editor`; the role granted to this user above, `roles/servicemanagement.admin`, is removed instead.

```bash
gcloud endpoints services remove-iam-policy-binding example-service-name \
  --member='user:example-user@gmail.com' \
  --role='roles/servicemanagement.admin'
```

```bash
gcloud endpoints services remove-iam-policy-binding example-service-name \
  --member='serviceAccount:example-service-account@example-project.iam.gserviceaccount.com' \
  --role='roles/servicemanagement.configEditor'
```

Adapted (not in the official docs): the source removes `roles/viewer`; the role granted to this group above, `roles/servicemanagement.configEditor`, is removed instead.

```bash
gcloud endpoints services remove-iam-policy-binding example-service-name \
      --member='group:example-group@googlegroups.com' \
      --role='roles/servicemanagement.configEditor'
```

## Options / Props

### Roles that control access to services

Grantable for a specific service on the Endpoints > Services page, by using the API, or the Google Cloud CLI.

| IAM role name | Role title | Description |
|---|---|---|
| `roles/servicemanagement.serviceConsumer` | Service Consumer | Permissions for a principal to view and enable the API in their own project. Can be granted only to Google Accounts, Google Groups, or service accounts. If you created a portal for your API, this role lets API users access the portal. |
| `roles/servicemanagement.serviceController` | Service Controller | Permissions to make calls to the `check` and `report` methods in the Service Infrastructure API during runtime. Usually granted to service accounts. |
| `roles/servicemanagement.configEditor` | Service Config Editor | Permission to deploy Endpoints configurations (minimum permissions Service Management requires to deploy to an existing service). More restrictive than the Project Editor role granted on a service. |
| `roles/servicemanagement.admin` | Service Management Administrator | All Service Config Editor permissions (plus the Service Consumer and Service Controller permissions) and permissions to manage access to the API. Comparable to the Project Owner role granted on a service. |

## Notes

- Capabilities: grant access to principals on a per-service basis, grant a user or service account permission to deploy an updated Endpoints configuration, and grant API users access to enable your API in their own Google Cloud project. Access can be granted at the project level and at the individual Endpoints service level.
- Although you can grant other roles at the service level, the source recommends the four roles above to manage your API. The Console role list also offers other roles that aren't useful for managing your API.
- The Service Management roles don't allow users to access the Endpoints > Services page in the Google Cloud console; to allow that, grant Project Viewer or a higher role on the project.
- Permissive: the first example grants `roles/servicemanagement.admin`, which includes permission to manage access to the API (it can grant further access) in addition to the Service Config Editor, Service Consumer and Service Controller permissions.
- Using Google Groups lets you grant or revoke access for a whole group at once and add or remove members without changing the IAM role.
- Omitted: the Console steps (add members, choose Service Management roles, delete members); the generic templates with `[SERVICE-NAME]`, `[EMAIL-ADDRESS]`, `[ROLE]` placeholders (square brackets are shell glob characters; the concrete examples are kept). To try the commands, use a disposable project first.
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/control-api-access (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/endpoints/docs/openapi/api-access-overview (retrieved 2026-11-30; CC BY 4.0, merged: access control overview and roles table)
- Deprecated: the Service Consumer row's portal sentence refers to Cloud Endpoints Portal, which "was deprecated as an API documentation tool for Cloud Endpoints on March 21, 2022" and was shut down on March 21, 2023 (https://docs.cloud.google.com/endpoints/docs/deprecations/endpoints-portal-deprecation; see [known-issues.md](https://docs.cloud.google.com/endpoints/docs/frameworks/known-issues)).
- Source inconsistency: the source says these roles are "Grantable for a specific service"; the IAM role page for Service Management (https://docs.cloud.google.com/iam/docs/roles-permissions/servicemanagement, retrieved 2026-11-14) lists, for Service Controller (`roles/servicemanagement.serviceController`), "Lowest-level resources where you can grant this role: - Project".
- Distance: IAM in general (roles, policies, groups) is covered by `gcp-foundation`.
- Snippet verification: `gcloud endpoints services add-iam-policy-binding` and `remove-iam-policy-binding` exist in gcloud 593.0.0 with `--member` and `--role`.
- Corrected from the official docs: the revoke examples remove `roles/editor` from the user and `roles/viewer` from the group, while the grant examples gave the user `roles/servicemanagement.admin` and the group `roles/servicemanagement.configEditor`; removing a role the member does not hold leaves the granted access in place, so the examples remove the granted roles.

## Related

- [restricting-api-access-with-api-keys.md](./restricting-api-access-with-api-keys.md)
- [service-account-authentication.md](./service-account-authentication.md)
