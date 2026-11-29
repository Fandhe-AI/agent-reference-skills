---
source: https://docs.cloud.google.com/talent-solution/job-search/docs/tenants
---

# Tenants (Multi-tenancy)

Tenants own the jobs and companies assigned to them and form a middle layer between a Google Cloud project and your data, isolating groups of data without multiple projects.

## Signature / Usage

### Create a tenant

```python
from google.cloud import talent


def create_tenant(project_id, external_id):
    """Create Tenant for scoping resources, e.g. companies and jobs"""

    client = talent.TenantServiceClient()

    # project_id = 'Your Google Cloud Project ID'
    # external_id = 'Your Unique Identifier for Tenant'

    if isinstance(project_id, bytes):
        project_id = project_id.decode("utf-8")
    if isinstance(external_id, bytes):
        external_id = external_id.decode("utf-8")
    parent = f"projects/{project_id}"
    tenant = talent.Tenant(external_id=external_id)

    response = client.create_tenant(parent=parent, tenant=tenant)
    print("Created Tenant")
    print(f"Name: {response.name}")
    print(f"External ID: {response.external_id}")
    return response.name
```

### Retrieve a tenant

```python
from google.cloud import talent


def get_tenant(project_id, tenant_id):
    """Get Tenant by name"""

    client = talent.TenantServiceClient()

    # project_id = 'Your Google Cloud Project ID'
    # tenant_id = 'Your Tenant ID'

    if isinstance(project_id, bytes):
        project_id = project_id.decode("utf-8")
    if isinstance(tenant_id, bytes):
        tenant_id = tenant_id.decode("utf-8")
    name = client.tenant_path(project_id, tenant_id)

    response = client.get_tenant(name=name)
    print(f"Name: {response.name}")
    print(f"External ID: {response.external_id}")
```

### List tenants

```python
from google.cloud import talent


def list_tenants(project_id):
    """List Tenants"""

    client = talent.TenantServiceClient()

    # project_id = 'Your Google Cloud Project ID'

    if isinstance(project_id, bytes):
        project_id = project_id.decode("utf-8")
    parent = f"projects/{project_id}"

    # Iterate over all results
    for response_item in client.list_tenants(parent=parent):
        print(f"Tenant Name: {response_item.name}")
        print(f"External ID: {response_item.external_id}")
```

### Delete a tenant

```python
from google.cloud import talent


def delete_tenant(project_id, tenant_id):
    """Delete Tenant"""

    client = talent.TenantServiceClient()

    # project_id = 'Your Google Cloud Project ID'
    # tenant_id = 'Your Tenant ID)'

    if isinstance(project_id, bytes):
        project_id = project_id.decode("utf-8")
    if isinstance(tenant_id, bytes):
        tenant_id = tenant_id.decode("utf-8")
    name = client.tenant_path(project_id, tenant_id)

    client.delete_tenant(name=name)
    print("Deleted Tenant.")
```

## Notes

- Job resource names: with the project's default tenant (recommended; the tenant is not referenced) use `projects/{project_id}/jobs/{job_id}`, and the CTS backend assumes the default tenant; with a tenant you created, reference it: `projects/{project_id}/tenants/{tenant_id}/jobs/{job_id}`.
- In Job Search v4 and newer, a Tenant entity is required. Every project is assigned a `tenant_id` for a single default tenant; creating more tenants is optional and the default `tenant_id` is never overwritten or replaced. You cannot call CRUD methods on the default tenant.
- To find the default `tenant_id`, create a company without a tenant; the default `tenant_id` appears in the company resource name in the response.
- Tenants are fully isolated: all APIs take a single tenant, and ML treats tenants as discrete units. A project can support as many tenants as required.
- When creating a tenant you must provide a unique `externalId`; the call returns a unique `name`. Record both, as they are used to update, delete and reference the tenant.
- Deleting a tenant is destructive: try it in a disposable project first.
- The source also shows Java and Node.js samples (create) and Java samples (retrieve, list, delete).
- Source: https://docs.cloud.google.com/talent-solution/job-search/docs/tenants (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [basics.md](./basics.md)
- [jobs.md](./jobs.md)
- [migrate.md](./migrate.md)
