---
source: https://docs.cloud.google.com/service-infrastructure/docs/service-management/access-control
---

# Service Management API access control

The Service Management API uses IAM to control access to managed services and their child resources. This page lists the IAM resources, permissions, per-method permission requirements and roles, and shows how to manage service-level policies with `gcloud endpoints services` and the API.

## Signature / Usage

IAM evaluates policies hierarchically: each managed service is a child resource of its service producer project, so roles granted on the producer project apply to all managed services in it. Service-level policies can also be managed individually (the source also shows the Console steps: open the Endpoints page, select the service, use the PERMISSIONS link).

### Manage access with the gcloud CLI

Commands: `endpoints services get-iam-policy`, `check-iam-policy`, `add-iam-policy-binding`, `remove-iam-policy-binding`.

```bash
# Show the IAM policy of service "endpointsapis.appspot.com".
gcloud endpoints services get-iam-policy endpointsapis.appspot.com
```

Example output shown in the source:

```text
bindings:
- members:
  - user:email1@gmail.com
  - group:group1@googlegroups.com
  role: roles/servicemanagement.serviceConsumer
```

```bash
# Add a user to "roles/servicemanagement.serviceConsumer" role.
gcloud endpoints services add-iam-policy-binding endpointsapis.appspot.com --member "user:email1@gmail.com" --role "roles/servicemanagement.serviceConsumer"
```

```bash
# Remove a user from "roles/servicemanagement.serviceConsumer" role.
gcloud endpoints services remove-iam-policy-binding endpointsapis.appspot.com --member "user:email1@gmail.com" --role "roles/servicemanagement.serviceConsumer"
```

### Manage access with the Service Management API

The API includes the IAM Policy API for service-level and consumer-level policies. See the getting-started page for `gcurl`.

```bash
# View the current IAM policy on service "endpointsapis.appspot.com".
gcurl -d '{}' https://servicemanagement.googleapis.com/v1/services/endpointsapis.appspot.com:getIamPolicy
```

```bash
# View the current IAM policy on service "endpointsapis.appspot.com" and consumer "12345".
gcurl -d '{}' https://servicemanagement.googleapis.com/v1/services/endpointsapis.appspot.com/consumers/12345:getIamPolicy
```

## Options / Props

### IAM resources

Service Producer > Managed Services > (Service Configurations, Service Rollouts, Service Consumers).

### Permissions for services

| Permission | Description |
|---|---|
| `servicemanagement.services.delete` | Delete services. |
| `servicemanagement.services.get` | Read services. |
| `servicemanagement.services.create` | Create and undelete services in projects. |
| `servicemanagement.services.list` | List services in projects. |
| `servicemanagement.services.update` | Update services. |
| `servicemanagement.services.bind` | View and enable the service on projects the caller controls. |
| `servicemanagement.services.setIamPolicy` | Set IAM access policy for services. |
| `servicemanagement.services.getIamPolicy` | Read IAM access policy for services. |
| `servicemanagement.services.check` | Check service consumer status (Service Control `services.check`). |
| `servicemanagement.services.quota` | Allocate quota for a service consumer (Service Control `services.allocateQuota`). |
| `servicemanagement.services.report` | Report service usage (Service Control `services.report`). |

### Required permission per method

| Method | Required Permission(s) |
|---|---|
| `services.create` | `servicemanagement.services.create` on the service producer project. |
| `services.delete` | `servicemanagement.services.delete` on the specified `service_name`. |
| `services.get` | `servicemanagement.services.get` on the specified `service_name`. |
| `services.getConfig` | `servicemanagement.services.get` on the specified `service_name`. |
| `services.undelete` | `servicemanagement.services.create` on the service producer project. |
| `services.configs.create` | `servicemanagement.services.update` on the specified `service_name`. |
| `services.configs.get` | `servicemanagement.services.get` on the specified `service_name`. |
| `services.configs.list` | `servicemanagement.services.get` on the specified `service_name`. |
| `services.configs.submit` | `servicemanagement.services.update` on the specified `service_name`. |
| `services.rollouts.create` | `servicemanagement.services.update` on the specified `service_name`. |
| `services.rollouts.get` | `servicemanagement.services.get` on the specified `service_name`. |
| `services.rollouts.list` | `servicemanagement.services.get` on the specified `service_name`. |

### Roles for services

| Role | Permissions |
|---|---|
| `roles/viewer` | servicemanagement.services.get servicemanagement.services.list |
| `roles/editor` | All permissions of `roles/viewer`, plus servicemanagement.services.bind servicemanagement.services.check servicemanagement.services.create servicemanagement.services.delete servicemanagement.services.quota servicemanagement.services.report servicemanagement.services.update |
| `roles/owner` | All permissions of `roles/editor`, plus servicemanagement.services.getIamPolicy servicemanagement.services.setIamPolicy |
| `roles/servicemanagement.admin` | monitoring.timeSeries.list resourcemanager.folders.get resourcemanager.folders.list resourcemanager.organizations.get resourcemanager.projects.get resourcemanager.projects.list serviceconsumermanagement.consumers.get serviceconsumermanagement.quota.get serviceconsumermanagement.quota.update serviceconsumermanagement.tenancyu.addResource serviceconsumermanagement.tenancyu.create serviceconsumermanagement.tenancyu.delete serviceconsumermanagement.tenancyu.list serviceconsumermanagement.tenancyu.removeResource servicemanagement.services.bind servicemanagement.services.check servicemanagement.services.create servicemanagement.services.delete servicemanagement.services.get servicemanagement.services.getIamPolicy servicemanagement.services.list servicemanagement.services.quota servicemanagement.services.report servicemanagement.services.setIamPolicy servicemanagement.services.update serviceusage.quotas.get serviceusage.services.get |
| `roles/servicemanagement.configEditor` | servicemanagement.services.get servicemanagement.services.update |
| `roles/servicemanagement.reporter` | servicemanagement.services.report |
| `roles/servicemanagement.serviceConsumer` | servicemanagement.services.bind |
| `roles/servicemanagement.serviceController` | servicemanagement.services.check servicemanagement.services.get servicemanagement.services.quota servicemanagement.services.report |

## Notes

- The `add-iam-policy-binding` and `remove-iam-policy-binding` examples for a group (`group:group1@googlegroups.com`) are omitted; they follow the same form.
- The `roles/editor` and `roles/owner` rows describe what basic roles include; the source does not recommend granting them for running a service (see the Service Control access-control page for the recommended `roles/servicemanagement.serviceController`).
- `roles/servicemanagement.admin` includes `serviceconsumermanagement.tenancyu.*` and `serviceconsumermanagement.quota.*` permissions as listed above.
- The roles table is as of the source. The IAM role page for Service Management (https://docs.cloud.google.com/iam/docs/roles-permissions/servicemanagement, retrieved 2026-11-14) also lists further `roles/servicemanagement.admin` permissions (for example `serviceusage.consumerpolicy.get`, `serviceusage.effectivepolicy.get`, `serviceusage.groups.list`, `serviceusage.services.listApis`, `serviceusage.services.listDependentServices`, `serviceusage.values.test`) and five more roles: `roles/servicemanagement.editor`, `roles/servicemanagement.viewer`, `roles/servicemanagement.checker`, `roles/servicemanagement.quotaAdmin` and `roles/servicemanagement.quotaViewer`.
- Boundary: IAM in general and the generated IAM role / permission pages for `servicemanagement` are covered by `gcp-foundation`.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/service-management/access-control (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [service-control-access-control.md](./service-control-access-control.md)
- [manage-services.md](./manage-services.md)
- [service-management-getting-started.md](./service-management-getting-started.md)
