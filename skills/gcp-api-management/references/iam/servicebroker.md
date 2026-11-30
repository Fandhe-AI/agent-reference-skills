---
source: https://docs.cloud.google.com/iam/docs/roles-permissions/servicebroker
---

# Open Service Broker for Google Cloud IAM roles and permissions

## Signature / Usage

Predefined roles of `servicebroker` (role ID, description, included permissions) and, for each permission of this service, the roles that contain it. The permissions table covers only the permissions the official page lists for this service (the `servicebroker.*` namespace).

### Roles

#### Service Broker Admin (`roles/servicebroker.admin`)

- Full access to ServiceBroker resources.
- Permissions (24): `servicebroker.bindingoperations.get`, `servicebroker.bindingoperations.list`, `servicebroker.bindings.create`, `servicebroker.bindings.delete`, `servicebroker.bindings.get`, `servicebroker.bindings.getIamPolicy`, `servicebroker.bindings.list`, `servicebroker.bindings.setIamPolicy`, `servicebroker.catalogs.create`, `servicebroker.catalogs.delete`, `servicebroker.catalogs.get`, `servicebroker.catalogs.getIamPolicy`, `servicebroker.catalogs.list`, `servicebroker.catalogs.setIamPolicy`, `servicebroker.catalogs.validate`, `servicebroker.instanceoperations.get`, `servicebroker.instanceoperations.list`, `servicebroker.instances.create`, `servicebroker.instances.delete`, `servicebroker.instances.get`, `servicebroker.instances.getIamPolicy`, `servicebroker.instances.list`, `servicebroker.instances.setIamPolicy`, `servicebroker.instances.update`

#### Service Broker Operator (`roles/servicebroker.operator`)

- Operational access to the ServiceBroker resources.
- Permissions (17): `servicebroker.bindingoperations.get`, `servicebroker.bindingoperations.list`, `servicebroker.bindings.create`, `servicebroker.bindings.delete`, `servicebroker.bindings.get`, `servicebroker.bindings.list`, `servicebroker.catalogs.create`, `servicebroker.catalogs.delete`, `servicebroker.catalogs.get`, `servicebroker.catalogs.list`, `servicebroker.instanceoperations.get`, `servicebroker.instanceoperations.list`, `servicebroker.instances.create`, `servicebroker.instances.delete`, `servicebroker.instances.get`, `servicebroker.instances.list`, `servicebroker.instances.update`

### Example: inspect a role

Generated example (not in the official docs) describing the first role on this page; it reads the role definition and does not change any IAM policy:

```bash
gcloud iam roles describe roles/servicebroker.admin
```

This page gives no grant command: choose the least-privileged role that covers the task, and grant it on the narrowest resource the role supports (this role entry does not list its lowest-level resources). To check whether a role can be granted on a specific resource narrower than the project, list the roles grantable on that resource with `gcloud iam list-grantable-roles RESOURCE`, where `RESOURCE` is the full resource name or URI (the command is covered by the gcp-foundation skill).

## Options / Props

### Permissions and the roles that contain them

| Permission | Roles |
|---|---|
| `servicebroker.bindingoperations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/servicebroker.admin`, `roles/iam.supportUser`, `roles/servicebroker.operator` |
| `servicebroker.bindingoperations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/servicebroker.admin`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/servicebroker.operator` |
| `servicebroker.bindings.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/servicebroker.admin`, `roles/servicebroker.operator` |
| `servicebroker.bindings.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/servicebroker.admin`, `roles/servicebroker.operator` |
| `servicebroker.bindings.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/servicebroker.admin`, `roles/iam.supportUser`, `roles/servicebroker.operator` |
| `servicebroker.bindings.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/servicebroker.admin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `servicebroker.bindings.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/servicebroker.admin`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/servicebroker.operator` |
| `servicebroker.bindings.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/servicebroker.admin` |
| `servicebroker.catalogs.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/servicebroker.admin`, `roles/servicebroker.operator` |
| `servicebroker.catalogs.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/servicebroker.admin`, `roles/servicebroker.operator` |
| `servicebroker.catalogs.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/servicebroker.admin`, `roles/iam.supportUser`, `roles/servicebroker.operator` |
| `servicebroker.catalogs.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/servicebroker.admin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `servicebroker.catalogs.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/servicebroker.admin`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/servicebroker.operator` |
| `servicebroker.catalogs.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/servicebroker.admin` |
| `servicebroker.catalogs.validate` | `roles/admin`, `roles/owner`, `roles/servicebroker.admin` |
| `servicebroker.instanceoperations.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/servicebroker.admin`, `roles/iam.supportUser`, `roles/servicebroker.operator` |
| `servicebroker.instanceoperations.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/servicebroker.admin`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/servicebroker.operator` |
| `servicebroker.instances.create` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/servicebroker.admin`, `roles/servicebroker.operator` |
| `servicebroker.instances.delete` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/servicebroker.admin`, `roles/servicebroker.operator` |
| `servicebroker.instances.get` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/servicebroker.admin`, `roles/iam.supportUser`, `roles/servicebroker.operator` |
| `servicebroker.instances.getIamPolicy` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/servicebroker.admin`, `roles/iam.securityAuditor`, `roles/iam.supportUser` |
| `servicebroker.instances.list` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/reader`, `roles/viewer`, `roles/iam.securityAdmin`, `roles/iam.securityReviewer`, `roles/servicebroker.admin`, `roles/iam.securityAuditor`, `roles/iam.supportUser`, `roles/servicebroker.operator` |
| `servicebroker.instances.setIamPolicy` | `roles/admin`, `roles/owner`, `roles/iam.securityAdmin`, `roles/servicebroker.admin` |
| `servicebroker.instances.update` | `roles/admin`, `roles/owner`, `roles/writer`, `roles/editor`, `roles/servicebroker.admin`, `roles/servicebroker.operator` |

## Notes

- Roles and permissions of the `servicebroker` service from the IAM roles and permissions reference (retrieved 2026-11-14); role names, descriptions and permission lists are verbatim, regrouped per role. The `service.resource.*` group headings of the official page are omitted from the per-role lists and counts, because they are collapsible headings, not permissions.
- The permissions table lists role IDs only (role names and links are on the official page) and gives service agent roles as a count; service agent roles must not be granted to principals other than service agents.
- Deprecated product: no product documentation page for Open Service Broker for Google Cloud was found; the SAP on Google Cloud guide for using it from Cloud Foundry on SAP BTP is marked "DEPRECATED: This solution is deprecated." and says "The Cloud Service Broker (`cloud-service-broker`) replaced the Open Service Broker for Google Cloud (`gcp-service-broker`) as the service broker for Cloud Foundry." (https://docs.cloud.google.com/sap/docs/scp/scp-cf-gcp-service-broker-guide (retrieved 2026-11-30); no shutdown date is given). The successor Cloud Service Broker is documented with Kf (https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/deploying-cloud-sb).
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/servicebroker (CC BY 4.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
