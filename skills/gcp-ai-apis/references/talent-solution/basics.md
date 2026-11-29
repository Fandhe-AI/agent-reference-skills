---
source: https://docs.cloud.google.com/talent-solution/job-search/docs/basics
---

# Cloud Talent Solution Job Search Basics

Cloud Talent Solution (CTS) - Job Search powers job search and candidate matching with built-in machine learning. You send jobs and companies to CTS, which stores and indexes them, and a pre-trained ML model returns relevant search results that you render on your own site.

## Signature / Usage

Creating a tenant (from the Tenants page):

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

## Notes

- Supported site use cases: **Job boards** (returns a list of jobs to job seekers), **Career site providers** (provides career site services to client companies), **Staffing agencies** (provides short- or long-term employees to clients), **Applicant tracking systems** (tracks applicants throughout the hiring process).
- Organizational tiers: all data uploaded to CTS is owned by a Google Cloud project; optionally, data can be assigned to one or more tenants, a middle layer between the project and the data (jobs and companies). A tenant enforces data isolation (for example, data can't be queried across more than one tenant in a single API call) as well as machine learning training models.
- In v4 the job, company and client event methods take a tenant path (`projects/{projectsId}/tenants/{tenantsId}/...` in the Discovery document `jobs.v4.json`); see [tenants.md](./tenants.md).
- Multi-tenancy is useful when you support more than one customer, don't want to share data between them, and want one project for internal billing and reporting (for example job site providers serving organizations with multiple subsidiaries, or hiring agencies building applicant tracking systems for multiple businesses).
- CTS is the Job Search API `jobs.googleapis.com` (IAM prefix `cloudjobdiscovery`).
- The source links to best practices, an implementation guide and a launch checklist that are not part of this category.
- Distance: Agent Search / Discovery Engine (`gcp-agent-search`) is a different product from Job Search.
- Source: https://docs.cloud.google.com/talent-solution/job-search/docs/basics (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/talent-solution/job-search/docs/tenants

## Related

- [tenants.md](./tenants.md)
- [jobs.md](./jobs.md)
- [search.md](./search.md)
- [before-you-begin.md](./before-you-begin.md)
