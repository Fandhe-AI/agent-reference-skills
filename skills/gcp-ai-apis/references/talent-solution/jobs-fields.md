---
source: https://docs.cloud.google.com/talent-solution/job-search/docs/jobs
---

# Job fields and locations

Required and commonly used Job fields, custom attributes, and the best practices for job locations (addresses, `derivedInfo.locations`, `postingRegion`).

## Signature / Usage

### Create a job with a custom attribute

Adapted (not in the official docs): the function also takes `job_application_url` and sets `application_info`, in the same way as the main create sample ([jobs.md](./jobs.md)), because Job creation requires one of `applicationInfo.uris`, `applicationInfo.emails` or `applicationInfo.instruction`.

```python
from google.cloud import talent


def create_job(project_id, tenant_id, company_id, requisition_id, job_application_url):
    """Create Job with Custom Attributes"""

    client = talent.JobServiceClient()

    # project_id = 'Your Google Cloud Project ID'
    # tenant_id = 'Your Tenant ID (using tenancy is optional)'
    # company_id = 'Company name, e.g. projects/your-project/companies/company-id'
    # requisition_id = 'Job requisition ID, aka Posting ID. Unique per job.'
    # job_application_url = 'https://www.example.org/job-posting/123'
    # language_code = 'en-US'

    if isinstance(project_id, bytes):
        project_id = project_id.decode("utf-8")
    if isinstance(tenant_id, bytes):
        tenant_id = tenant_id.decode("utf-8")
    if isinstance(company_id, bytes):
        company_id = company_id.decode("utf-8")
    if isinstance(job_application_url, bytes):
        job_application_url = job_application_url.decode("utf-8")

    uris = [job_application_url]
    application_info = {"uris": uris}

    # Custom attribute can be string or numeric value,
    # and can be filtered in search queries.
    # https://cloud.google.com/talent-solution/job-search/docs/custom-attributes
    custom_attribute = talent.CustomAttribute()
    custom_attribute.filterable = True
    custom_attribute.string_values.append("Intern")
    custom_attribute.string_values.append("Apprenticeship")

    parent = f"projects/{project_id}/tenants/{tenant_id}"

    job = talent.Job(
        company=company_id,
        title="Software Engineer",
        requisition_id=requisition_id,
        description="This is a description of this job",
        language_code="en-us",
        custom_attributes={"FOR_STUDENTS": custom_attribute},
        application_info=application_info,
    )

    response = client.create_job(parent=parent, job=job)
    print(f"Created job: {response.name}")
    return response.name
```

## Notes

- Required fields during Job creation and update: `company` (the resource name of the owning company; in v4 `projects/{project_id}/tenants/{tenant_id}/companies/{company_id}`); `requisitionId` (also called the posting ID, max 225 characters; uniqueness is determined by the `requisitionId`, the company and location, and no other jobs with these same fields can be created until the job is deleted); `title` (max 500 characters); `description` (accepts and sanitizes HTML input with bold, italic, ordered list and unordered list markup tags; max 100,000 characters); and one of `applicationInfo.uris`, `applicationInfo.emails` or `applicationInfo.instruction` (HTML as for `description`; max 3,000 characters).
- `postingExpireTime`: after this time the job is marked as expired and won't appear in search results; the date should be before 2100/12/31 in UTC timezone; invalid dates (such as past dates) are ignored; the default is 30 days after the job creation time in UTC time zone. The content of expired jobs can still be retrieved up to 90 days after expiry with GET; the 90 day limit is configurable by customer support (file a ticket).
- `addresses`: job location(s); full street addresses are recommended to enable better Job Search results, including searches by commute time; max 500 characters.
- `promotionValue`: a value greater than 0 defines the job as a "featured job", returned only in searches with `searchMode` `FEATURED_JOB_SEARCH`; higher values are returned higher in the featured search results.
- `customAttributes`: stores up to 100 custom attributes (filterable or non-filterable); they can be filtered against with `jobQuery`, and any of them can be set in the company's `keywordSearchableJobCustomAttributes` so that an exact-match search term returns the job. The source recommends the out-of-the-box fields wherever possible.
- Addresses: provide the street address whenever possible; addresses are supported up to the country level and region designations (such as "Pacific Northwest") are not supported. `derivedInfo.locations` (output only) is populated from `addresses` and other signals (for example the company's `headquartersAddress`); it is a best-guess effort, so you may display either it or `addresses`.
- A job posting may have no more than 50 locations; split larger jobs into multiple jobs, each with a unique `requisitionId` (for example `ReqA`, `ReqA-1`, `ReqA-2`). Multiple jobs with the same `requisitionId`, `company` and `languageCode` are not allowed; to preserve the original `requisitionId`, store it in a `CustomAttribute`. Group the locations closest to each other in the same job.
- Supported addresses: any address recognized by the Google Maps Geocoding API (in the `formattedAddress` field); an unrecognized address returns a 400 error on job creation or search. CTS does not provide location autocomplete suggestions; use the Google Maps Places API or similar services.
- `postingRegion`: `ADMINISTRATIVE_AREA` and `NATION` jobs are returned for any search with a specified location inside the state / country of the job posting; `TELECOMMUTE` jobs are returned in any location-related search but treated as less relevant, and can be targeted with `telecommutePreference` = `TELECOMMUTE_ALLOWED` in the search's `LocationFilter`.
- Corrected from the official docs: the custom-attribute sample is `def create_job(project_id, tenant_id, company_id, requisition_id):` and builds `talent.Job(company=company_id, title="Software Engineer", requisition_id=requisition_id, description="This is a description of this job", language_code="en-us", custom_attributes={"FOR_STUDENTS": custom_attribute})` without any application information, although the required-fields list of the same page asks for one of `applicationInfo.uris`, `applicationInfo.emails` or `applicationInfo.instruction`. The lines added above (`job_application_url`, `uris = [job_application_url]`, `application_info = {"uris": uris}`) are those of the main create sample on the same page.
- The Python custom-attribute sample sets `language_code="en-us"` while the main create sample uses `en-US`; kept verbatim.
- Source inconsistency: the source's required-fields list uses the v3 names: "`companyName`: The resource name of the company that owns the job, such as `companyName=\"projects/{ProjectId}/companies/{CompanyId}\"`." and "returned only in searches of type `FEATURED_JOBS`". The migrate page says "The field is called `companyName` in v3 and v3p1beta1 and renamed to `company` in v4beta1.", and `jobs.v4.json` has `Job.company` ("Required. The resource name of the company listing the job. The format is \"projects/{project_id}/tenants/{tenant_id}/companies/{company_id}\".") and the `SearchJobsRequest.searchMode` value `FEATURED_JOB_SEARCH`. The notes above use the v4 names.
- Source inconsistency: the sample comment `# tenant_id = 'Your Tenant ID (using tenancy is optional)'` is the source's; the functions take `tenant_id` and build tenant paths, and in v4 the tenant path is required (migrate page: "**Tenant path is now required.**"; `jobs.v4.json` has only `projects/{projectsId}/tenants/{tenantsId}/...` paths). See [tenants.md](./tenants.md).
- Source: https://docs.cloud.google.com/talent-solution/job-search/docs/jobs (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [jobs.md](./jobs.md)
- [search-filters.md](./search-filters.md)
