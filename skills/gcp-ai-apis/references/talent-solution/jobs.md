---
source: https://docs.cloud.google.com/talent-solution/job-search/docs/jobs
---

# Jobs (Create, Retrieve, List, Delete)

A Job resource represents a single job posting and belongs to a Company resource. Jobs are accessed with LIST and GET and manipulated with CREATE, UPDATE and DELETE; it can take several minutes for the index to reflect changes. Job fields, custom attributes and location rules are on [jobs-fields.md](./jobs-fields.md).

## Signature / Usage

### Create a job

```python
from google.cloud import talent


def create_job(
    project_id,
    tenant_id,
    company_id,
    requisition_id,
    job_application_url,
):
    """Create Job"""

    client = talent.JobServiceClient()

    # project_id = 'Your Google Cloud Project ID'
    # tenant_id = 'Your Tenant ID (using tenancy is optional)'
    # company_id = 'Company name, e.g. projects/your-project/companies/company-id'
    # requisition_id = 'Job requisition ID, aka Posting ID. Unique per job.'
    # title = 'Software Engineer'
    # description = 'This is a description of this <i>wonderful</i> job!'
    # job_application_url = 'https://www.example.org/job-posting/123'
    # address_one = '1600 Amphitheatre Parkway, Mountain View, CA 94043'
    # address_two = '111 8th Avenue, New York, NY 10011'
    # language_code = 'en-US'

    if isinstance(project_id, bytes):
        project_id = project_id.decode("utf-8")
    if isinstance(tenant_id, bytes):
        tenant_id = tenant_id.decode("utf-8")
    if isinstance(company_id, bytes):
        company_id = company_id.decode("utf-8")
    if isinstance(requisition_id, bytes):
        requisition_id = requisition_id.decode("utf-8")
    if isinstance(job_application_url, bytes):
        job_application_url = job_application_url.decode("utf-8")
    parent = f"projects/{project_id}/tenants/{tenant_id}"
    uris = [job_application_url]
    application_info = {"uris": uris}
    addresses = [
        "1600 Amphitheatre Parkway, Mountain View, CA 94043",
        "111 8th Avenue, New York, NY 10011",
    ]
    job = {
        "company": company_id,
        "requisition_id": requisition_id,
        "title": "Software Developer",
        "description": "Develop, maintain the software solutions.",
        "application_info": application_info,
        "addresses": addresses,
        "language_code": "en-US",
    }

    response = client.create_job(parent=parent, job=job)
    print(f"Created job: {response.name}")
    return response.name
```

### List jobs

Adapted (not in the official docs): the four `print` calls in the loop lacked the `f` prefix, so they printed the literal text `{job.name}` instead of the values; `f` added.

```python
from google.cloud import talent


def list_jobs(project_id, tenant_id, filter_):
    """List Jobs"""

    client = talent.JobServiceClient()

    # project_id = 'Your Google Cloud Project ID'
    # tenant_id = 'Your Tenant ID (using tenancy is optional)'
    # filter_ = 'companyName=projects/my-project/companies/company-id'

    if isinstance(project_id, bytes):
        project_id = project_id.decode("utf-8")
    if isinstance(tenant_id, bytes):
        tenant_id = tenant_id.decode("utf-8")
    if isinstance(filter_, bytes):
        filter_ = filter_.decode("utf-8")
    parent = f"projects/{project_id}/tenants/{tenant_id}"

    # Iterate over all results
    results = []
    for job in client.list_jobs(parent=parent, filter=filter_):
        results.append(job.name)
        print(f"Job name: {job.name}")
        print(f"Job requisition ID: {job.requisition_id}")
        print(f"Job title: {job.title}")
        print(f"Job description: {job.description}")
    return results
```

### Delete a job

```python
from google.cloud import talent


def delete_job(project_id, tenant_id, job_id):
    """Delete Job"""

    client = talent.JobServiceClient()

    # project_id = 'Your Google Cloud Project ID'
    # tenant_id = 'Your Tenant ID (using tenancy is optional)'
    # job_id = 'Company ID'

    if isinstance(project_id, bytes):
        project_id = project_id.decode("utf-8")
    if isinstance(tenant_id, bytes):
        tenant_id = tenant_id.decode("utf-8")
    if isinstance(job_id, bytes):
        job_id = job_id.decode("utf-8")
    name = client.job_path(project_id, tenant_id, job_id)

    client.delete_job(name=name)
    print("Deleted job.")
```

## Notes

- Jobs are scoped to a service account: only search requests authenticated with that service account's credentials can access their content.
- Keep the CTS index synchronized with your own job index and map the CTS `name` to your unique job ID; send CRUD calls in real time so changes are reflected immediately. The CTS index must be added to the existing job ingestion pipeline.
- Corrected from the official docs: Python `list_jobs` printed `print("Job name: {job.name}")` (no `f` prefix); fixed with `f` strings.
- In the Python create sample the `company` value is a company resource name, despite the parameter being called `company_id`. In v4, `Job.company` has the format "projects/{project_id}/tenants/{tenant_id}/companies/{company_id}" (`jobs.v4.json`).
- A job's `requisitionId` + company (`company` in v4) + location key cannot be reused until the job is deleted; run the delete sample only against a disposable project or test data.
- Retrieve (GET) is shown in the source for Go, Java, Node.js and Python; the Python form is omitted here for size (see the `get_job` block in [iam.md](./iam.md)). The source also shows Java, Go and Node.js; its Go samples import `apiv4beta1` while linking v4 reference docs (Source inconsistency; Go omitted).
- Source inconsistency: the sample comments `# tenant_id = 'Your Tenant ID (using tenancy is optional)'` and `# company_id = 'Company name, e.g. projects/your-project/companies/company-id'` / `# filter_ = 'companyName=projects/my-project/companies/company-id'` are the source's and have no tenant; the v4 `jobs.list` filter samples in `jobs.v4.json` are written `companyName = "projects/foo/tenants/bar/companies/baz"`; the functions take `tenant_id` and build tenant paths, and in v4 the tenant path is required (migrate page: "**Tenant path is now required.**"; `jobs.v4.json` has only `projects/{projectsId}/tenants/{tenantsId}/...` paths). See [tenants.md](./tenants.md).
- Source: https://docs.cloud.google.com/talent-solution/job-search/docs/jobs (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [jobs-fields.md](./jobs-fields.md)
- [tenants.md](./tenants.md)
- [search.md](./search.md)
- [iam.md](./iam.md)
