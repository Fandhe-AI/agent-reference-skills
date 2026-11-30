---
source: https://docs.cloud.google.com/service-infrastructure/docs/manage-tenancy-units
---

# Managing tenancy units

How to create, search and clean up tenancy units and their tenant projects with the Service Consumer Management REST API (`v1`). A tenancy unit is a lightweight resource that represents the relationship between a service consumer and a managed service; each service consumer can have only one active tenancy unit for a managed service.

## Signature / Usage

The resource name of a tenancy unit:

```text
services/{your service name}/projects/{consumer project number}/tenancyUnits/{id}
```

The ID is auto-generated on creation; you can also provide one in `services.tenancyUnits.create`, in which case it must be globally unique within your managed service across all service consumers. The examples call the REST API directly; for production the source recommends Google-provided client libraries.

### Authenticate

With gcloud: install the Google Cloud CLI and initialize it (an external identity provider user must first sign in to the gcloud CLI with the federated identity):

```bash
gcloud init
```

For client libraries in a local development environment, create local credentials (not needed in Cloud Shell):

```bash
gcloud auth application-default login
```

For REST, use the credentials you give the gcloud CLI.

### Create a tenancy unit

Tenancy units and tenant projects are normally created when resources in your own service are created that depend on additional Google Cloud resources for the consumers. `projects/12345678901` is the service consumer and `service.example.com` (written `your-service.example.com` in the later calls) is your service name:

```text
POST https://serviceconsumermanagement.googleapis.com/v1/services/service.example.com/projects/12345678901/tenancyUnits
```

The returned data structure has the tenancy unit name with a generated unique id, for example `services/your-service.example.com/projects/12345678901/tenancyUnits/absdef`.

### Add a tenant project

```text
POST https://serviceconsumermanagement.googleapis.com/v1/services/your-service.example.com/projects/12345678901/tenancyUnits/absdef:addProject
```

with the following data. `tag` is an identifier you provide for the project within the tenancy unit (a region, a consumer network, or any string ID):

Adapted (not in the official docs): `policy_bindings` is a list of bindings and `members` is a list in the Discovery document; the source wrote an object and a string.

```json
{"tag":"tag1", "project_config":{"folder":"folders/9876543210", "tenant_project_policy":{"policy_bindings":[{"role":"roles/owner", "members":["user:bob@example.com"]}]}, "billing_config":{"billing_account":"billingAccounts/123456-472F22-28F9AA"}}}
```

The call returns a long running operation to query for success. Poll it with the operation's `name` (`OPERATION_NAME`) until the response has `"done": true`; the operation then has either `error` (failure) or `response` (success):

Adapted (not in the official docs): `operations.get` from the Discovery document for Service Consumer Management API v1; the source does not show the request.

```text
GET https://serviceconsumermanagement.googleapis.com/v1/OPERATION_NAME
```

To apply a different configuration, for example to add new managed services, call `services.tenancyUnits.applyProjectConfig`.

### Search tenancy units

Find the tenancy unit for one service consumer by project number:

```text
GET https://serviceconsumermanagement.googleapis.com/v1/services/your-service.example.com/projects/12345678901/tenancyUnits
```

Search units for your service; this query returns all units that contain a project with the tag `tag1`:

```text
GET https://serviceconsumermanagement.googleapis.com/v1/services/your-service.example.com:search?query=tenant_resources.tag=tag1
```

### Clean up tenancy units

When a consumer stops using your service, remove its tenancy unit to free resources and ensure user data is deleted. Delete all tenant projects before the tenancy unit; `removeProject` deletes a tenant project and all resources in it. It removes one tenant project per call, identified by its `tag` (the `tag` of each entry in `tenantResources` of the tenancy unit returned by the list call above), so call it once for each tenant project:

```text
POST https://serviceconsumermanagement.googleapis.com/v1/services/your-service.example.com/projects/12345678901/tenancyUnits/absdef:removeProject
```

with the following data (for the project added above with the tag `tag1`):

Adapted (not in the official docs): the required `tag` body from the Discovery document; the source shows the request without a body.

```json
{"tag":"tag1"}
```

The call returns a long running operation. Poll it as shown above and continue only after it has `"done": true` and no `error`.

After all tenant projects are deleted (or all are in the `DELETED` state), delete the tenancy unit. This call also returns a long running operation; poll it the same way:

```text
DELETE https://serviceconsumermanagement.googleapis.com/v1/services/your-service.example.com/projects/12345678901/tenancyUnits/absdef
```

## Options / Props

### Methods used

| Task | Method |
|---|---|
| Create | `services.tenancyUnits.create` |
| Add a tenant project | `services.tenancyUnits.addProject` |
| Change project configuration | `services.tenancyUnits.applyProjectConfig` |
| List for a consumer | `services.tenancyUnits.list` |
| Search | `services.search` |
| Remove a tenant project | `services.tenancyUnits.removeProject` |
| Delete | `services.tenancyUnits.delete` |
| Poll an operation | `operations.get` |

## Notes

- Before you begin: the Service Consumer Management API is for managed services and service producer projects (you need a Google Cloud project and a managed service); it creates tenant projects in your service producer organization, so ensure enough quota for the number of tenant projects; each tenant project must be in a folder you specify, so you need an Organization; follow the Service Consumer Management getting-started page for initial setup.
- Corrected from the official docs: the `addProject` body was `"tenant_project_policy":{"policy_bindings":{"role":"roles/owner", "members":"user:bob@example.com"}}`.
- The example grants `roles/owner` on the tenant project to `user:bob@example.com`; the Discovery description of `policyBindings` says the bindings apply in addition to the `roles/owner` role granted to the Service Consumer Management service account. Use your own principals and the least privilege that fits.
- Destructive: `removeProject` deletes the tenant project and all resources in it, and deleting a tenancy unit deletes user data; try these calls in a disposable project first.
- Corrected from the official docs: the source shows the `removeProject` request without a body. In the Discovery document for Service Consumer Management API v1, `services.tenancyUnits.removeProject` takes `RemoveTenantProjectRequest`, whose `tag` is "Required. Tag of the resource within the tenancy unit.", and its description says: "Removes the specified project resource identified by a tenant resource tag." The page sends `{"tag":"tag1"}` for the project added with that tag. `addProject`, `removeProject` and `delete` return an `Operation`; per the `Operation` schema, `done` `true` means "the operation is completed, and either `error` or `response` is available".
- The source also shows the REST requests as plain HTTP lines without `curl` or headers, so they are shown in `text` fences.
- Boundary: the generated Service Consumer Management REST and IAM pages are covered by `gcp-foundation`; folders and billing accounts are Resource Manager / Cloud Billing topics.
- Source inconsistency: the source creates the tenancy unit under `services/service.example.com` and uses `services/your-service.example.com` in every later call and in the returned tenancy unit name. Both stand for the name of your service; use the same service name in every call.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/manage-tenancy-units (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [service-consumer-management-getting-started.md](./service-consumer-management-getting-started.md)
- [manage-consumer-quota.md](./manage-consumer-quota.md)
- [polling-operations.md](./polling-operations.md)
