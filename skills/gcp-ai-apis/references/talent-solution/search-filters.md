---
source: https://docs.cloud.google.com/talent-solution/job-search/docs/search-filters
---

# Search Filters (JobQuery)

A search can include one or more `JobQuery` filters that restrict results by location, category, employment type, dates, language, company, commute and compensation.

## Signature / Usage

The source's sample code for the query language code:

Adapted (not in the official docs): the source's sample code `"jobQuery":` / `{"query":"general", "query_language_code":"fr-FR"}}` has no opening brace for its outer object, so it is not valid JSON; a leading `{` is added.

```json
{"jobQuery":
{"query":"general", "query_language_code":"fr-FR"}}
```

## Notes

- **Location**: `locationFilters` (a list of `LocationFilter`) searches inside a geographic area.
- **Job category**: `JobCategory` returns jobs in a predefined category such as `ACCOUNTING_AND_FINANCE` or `EDUCATION`; all categories are determined by the Cloud Talent Solution models and are recommended for category-based sorting.
- **Employment type**: one or more `EmploymentType` definitions such as `FULL_TIME` or `VOLUNTEER`.
- **Date range**: `publishTimeRange` restricts the search to jobs published within the range.
- **Language codes**: matches the jobs' `languageCodes` field, which is the language of the job posting and has no relation to posted language fluency requirements.
- **Company name**: the `companyDisplayNames` filter matches the job's `companyDisplayName`, the human-readable name (such as "Google"), as opposed to `name`, a generated ID such as "companies/80df2034-176e-44a8-b763-b5370f2463a5".
- **Commute**: a maximum commute time plus traffic conditions, time of day and commute method; jobs are returned from within a calculated area (see the Commute Search guide).
- **Compensation**: `compensationFilter` filters on compensation amounts.
- **Query language code**: the language of the query string in BCP-47 format, for example "en-US"; if left blank, the default is US English. It is not related to `languageCode`, the language of the returned job listings.
- Corrected from the official docs: the sample code is written as `"jobQuery":` followed by `{"query":"general", "query_language_code":"fr-FR"}}` (two closing braces, one opening brace), as an indented (unfenced) block on the Search filters page.
- The source writes `query_language_code` in snake_case; proto3 JSON also accepts lowerCamelCase.
- The source links `locationFilter` to the `JobQuery` reference; in the v4 Discovery document (`jobs.v4.json`, schema `JobQuery`) the field is `locationFilters` ("The location filter specifies geo-regions containing the jobs to search against.") and the company filter is `companyDisplayNames` ("This filter specifies the company Company.display_name of the jobs to search against."); `companyDisplayName` is a field of `Job`.
- Source: https://docs.cloud.google.com/talent-solution/job-search/docs/search-filters (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [search.md](./search.md)
- [jobs.md](./jobs.md)
