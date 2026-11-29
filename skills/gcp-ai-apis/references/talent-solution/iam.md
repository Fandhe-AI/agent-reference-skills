---
source: https://docs.cloud.google.com/talent-solution/docs/iam
---

# Cloud Talent Solution IAM Roles and Permissions

Predefined roles and permissions that control access to Cloud Talent Solution resources (IAM prefix `cloudjobdiscovery`).

## Signature / Usage

Reading a job with the client library calls `get_job`; the `cloudjobdiscovery.jobs.get` permission is in `roles/cloudjobdiscovery.jobsViewer` (Job Search Viewer) and `roles/cloudjobdiscovery.jobsEditor` (as `cloudjobdiscovery.jobs.*`).

```python
from google.cloud import talent


def get_job(project_id, tenant_id, job_id):
    """Get Job"""

    client = talent.JobServiceClient()

    # project_id = 'Your Google Cloud Project ID'
    # tenant_id = 'Your Tenant ID (using tenancy is optional)'
    # job_id = 'Job ID'

    if isinstance(project_id, bytes):
        project_id = project_id.decode("utf-8")
    if isinstance(tenant_id, bytes):
        tenant_id = tenant_id.decode("utf-8")
    if isinstance(job_id, bytes):
        job_id = job_id.decode("utf-8")
    name = client.job_path(project_id, tenant_id, job_id)

    response = client.get_job(name=name)
    print(f"Job name: {response.name}")
    print(f"Requisition ID: {response.requisition_id}")
    print(f"Title: {response.title}")
    print(f"Description: {response.description}")
    print(f"Posting language: {response.language_code}")
    for address in response.addresses:
        print(f"Address: {address}")
    for email in response.application_info.emails:
        print(f"Email: {email}")
    for website_uri in response.application_info.uris:
        print(f"Website: {website_uri}")
```

## Options / Props

### Job Search roles (summary)

| Role | Description |
|------|-------------|
| Admin | Allows users to access the Google Cloud Platform Management tools only. |
| jobsEditor | Allows Job Search users to create, modify or delete job or company content. |
| jobsViewer | Allows read-only access to job or company content in Job Search. |

### Predefined and basic roles

| Role | Name | CTS permissions | Description |
|------|------|-----------------|-------------|
| `roles/owner` | Owner | `cloudjobdiscovery.*` | Full access and control for all Google Cloud Platform resources; manage user access and set up billing for a project. |
| `roles/editor` | Editor | All `cloudjobdiscovery` permissions except: `cloudjobdiscovery.tools.*` `iam.serviceAccounts.list` | Read-write access to all GCP and CTS resources except the ability to modify permissions and billing. |
| `roles/viewer` | Viewer | `cloudjobdiscovery.*.get` `cloudjobdiscovery.*.list` `cloudjobdiscovery.*.search` `resourcemanager.projects.get` `resourcemanager.projects.list` | Read-only access to all GCP resources, including Cloud Talent Solution resources. |
| `roles/cloudjobdiscovery.admin` | Cloud Talent Solution Admin | `cloudjobdiscovery.tools.*` `iam.serviceAccounts.list` `resourcemanager.projects.get` `resourcemanager.projects.list` | Access to Cloud Talent Solution self-service tools. |
| `roles/cloudjobdiscovery.jobsEditor` | Job Search Editor | `cloudjobdiscovery.companies.*` `cloudjobdiscovery.events.*` `cloudjobdiscovery.jobs.*` `resourcemanager.projects.list` `resourcemanager.projects.get` | Write access to all Job Search data. |
| `roles/cloudjobdiscovery.jobsViewer` | Job Search Viewer | `cloudjobdiscovery.companies.get` `cloudjobdiscovery.companies.list` `cloudjobdiscovery.jobs.get` `cloudjobdiscovery.jobs.search` `resourcemanager.projects.get` `resourcemanager.projects.list` | Read-only access to all Job Search resources. |

## Notes

- The CTS-specific roles provide only CTS permissions, except for these GCP permissions needed for general GCP usage: `resourcemanager.projects.get`, `resourcemanager.projects.list`, `serviceusage.services.list`, `serviceusage.services.get`.
- Broader roles include the more narrowly defined ones: jobsEditor includes the permissions of jobsViewer.
- Basic roles (Owner, Editor, Viewer) give access to resources across Google Cloud Platform rather than only CTS and do not provide the same fine-grained control as the CTS roles. Custom roles can be created when predefined roles do not fit.
- Principals can be individuals, groups or service accounts, and may hold several roles.
- Policies can be managed in the Console, with IAM API methods, or through the CTS APIs; see `gcp-foundation` for IAM in general.
- Source inconsistency: the sample comment `# tenant_id = 'Your Tenant ID (using tenancy is optional)'` is the source's; the functions take `tenant_id` and build tenant paths, and in v4 the tenant path is required (migrate page: "**Tenant path is now required.**"; `jobs.v4.json` has only `projects/{projectsId}/tenants/{tenantsId}/...` paths). See [tenants.md](./tenants.md).
- Source: https://docs.cloud.google.com/talent-solution/docs/iam (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/talent-solution/job-search/docs/jobs

## Related

- [before-you-begin.md](./before-you-begin.md)
- [jobs.md](./jobs.md)
