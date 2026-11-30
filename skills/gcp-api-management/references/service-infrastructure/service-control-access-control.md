---
source: https://docs.cloud.google.com/service-infrastructure/docs/service-control/access-control
---

# Service Control API access control

Which IAM permissions a caller needs to invoke the Service Control API on a managed service, how the resource model maps onto IAM, and how to grant `roles/servicemanagement.serviceController` at the producer project, service, or service consumer level.

## Signature / Usage

You must be an owner of the service producer project to grant roles. There are three approaches.

### Grant a role at the service producer project level

Affects all managed services owned by the project. Use the Google Cloud CLI `add-iam-policy-binding` command, for example for a service account:

```bash
gcloud projects add-iam-policy-binding PRODUCER_PROJECT_ID --member serviceAccount:SERVICE_ACCOUNT --role roles/servicemanagement.serviceController
```

Or for a user account:

```bash
gcloud projects add-iam-policy-binding PRODUCER_PROJECT_ID --member user:USER_ACCOUNT --role roles/servicemanagement.serviceController
```

### Grant a role at the service level

Affects all service consumers of the managed service. The example uses the `gcurl` alias:

```bash
alias gcurl='curl -H "Authorization: Bearer $(gcloud auth print-access-token)" -H "Content-Type: application/json"'
```

The source warns that this example replaces all existing service-level IAM policies: to grant the new role in addition to existing settings, include all existing policies in the request body.

Adapted (not in the official docs): the request body is valid JSON (quoted keys, `members` as an array).

```bash
gcurl -d '{
  "policy": {
    "bindings": [ {
      "role": "roles/servicemanagement.serviceController",
      "members": ["serviceAccount:SERVICE_ACCOUNT"]
    } ]
  }
}' https://servicemanagement.googleapis.com/v1/services/YOUR_SERVICE_NAME:setIamPolicy
```

### Grant a role at the service consumer level

The request to the Service Control API must contain at least one valid service consumer project ID. The source warns that this example replaces all existing consumer project level IAM policies.

Adapted (not in the official docs): the request body is valid JSON (quoted keys, `members` as an array).

```bash
gcurl -d '{
  "policy": {
    "bindings": [ {
      "role": "roles/servicemanagement.serviceController",
      "members": ["serviceAccount:SERVICE_ACCOUNT"]
    } ]
  }
}' https://servicemanagement.googleapis.com/v1/services/YOUR_SERVICE_NAME/consumers/CONSUMER_PROJECT_NUMBER:setIamPolicy
```

## Options / Props

### Required permission per method

| Method | Permission |
|---|---|
| `services.check` | `servicemanagement.services.check` |
| `services.report` | `servicemanagement.services.report` |
| `services.allocateQuota` | `servicemanagement.services.quota` |

### Resource model

| Resource | Description |
|---|---|
| Service producer project | May own zero or more managed services; parent of services in the hierarchy. |
| Managed service | May have zero or more service consumers. |
| Service consumer | A Google Cloud project that has enabled the service. |

### Where to grant `roles/servicemanagement.serviceController`

| Service type | Level |
|---|---|
| Multi-tenant service | Managed service level |
| Single-tenant service (each consumer gets its own instance) | Service consumer level |
| Background data processing that affects all service consumers | Managed service level |

## Notes

- The roles `roles/servicemanagement.serviceController`, `roles/owner` and `roles/editor` include these permissions. The source recommends `roles/servicemanagement.serviceController` to run managed services; the narrower role is better for security than `roles/owner` / `roles/editor`.
- The source highly recommends only one managed service per service producer project for security and isolation: if the producer project runs out of Service Control API request quota, multiple managed services would be impacted.
- Each `setIamPolicy` example overwrites the existing policy at that level; read the policy first (`getIamPolicy`) and merge before writing.
- Corrected from the official docs: the bodies were written as `-d "{ 'policy': { 'bindings': [ { role: '...', members: 'serviceAccount:SERVICE_ACCOUNT' } ] } }"` (unquoted keys, single quotes, a string where the IAM `members` field is a list).
- Source inconsistency: the source grants `roles/servicemanagement.serviceController` at the managed service level and the service consumer level; the IAM role page for Service Management (https://docs.cloud.google.com/iam/docs/roles-permissions/servicemanagement, retrieved 2026-11-14) lists, for Service Controller (`roles/servicemanagement.serviceController`), "Lowest-level resources where you can grant this role: - Project".
- The source links the Cloud Auth Guide for authentication.
- Boundary: IAM in general, service accounts and the machine-generated IAM role pages are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/service-control/access-control (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [service-management-access-control.md](./service-management-access-control.md)
- [service-control-getting-started.md](./service-control-getting-started.md)
- [admission-control.md](./admission-control.md)
