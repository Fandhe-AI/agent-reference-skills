---
source: https://docs.cloud.google.com/talent-solution/job-search/docs/search
---

# Job Search Requests

Search jobs stored in the Job Search index by sending a POST request to the `jobs:search` endpoint with the search data in the body.

## Signature / Usage

A search request body sets `jobQuery` (a `query` string plus filters); the sample below sets the query language code (see [search-filters.md](./search-filters.md)).

Adapted (not in the official docs): the source's sample code `"jobQuery":` / `{"query":"general", "query_language_code":"fr-FR"}}` has no opening brace for its outer object, so it is not valid JSON; a leading `{` is added.

```json
{"jobQuery":
{"query":"general", "query_language_code":"fr-FR"}}
```

## Options / Props

### Search operators

| Operator | Description |
|---|---|
| ( ) | Groups one or more keywords together. |
| OR | Searches for results relevant to the keywords or groups of keywords on either side of the operator. Example: `"software OR java"` returns jobs with *either* "software" *or* "java" in their metadata. |
| AND | Searches for results relevant to the keywords or groups of keywords on both sides of the operator. Example: `"(software OR java) AND (marketing)"` returns jobs that are *either* relevant to both "software" *and* "marketing", *or* jobs that are relevant to both "java" *and* "marketing". |
| NOT | Excludes results relevant to the keyword or group of keywords immediately following the operator. The keyword or group of keywords must be in parentheses. |
| - | Excludes results relevant to the keyword or group of keywords after to the operator. Example: `"software -java"` returns jobs relevant to "software" but *excludes* jobs that are relevant to "java". |
| req or requisition: | Returns jobs with the specified requisition ID. Example, req:1234 returns jobs with requisition ID 1234. |

## Notes

- The search operators may be used alone or in combination.
- Commonly used fields (optional): `JobQuery` (a `query` string plus one or more filters such as location, commute time or compensation); `searchMode`: `JOB_SEARCH` (recommended, the default; searches all Job objects and returns the most relevant first) or `FEATURED_JOB_SEARCH` (only Job objects with a `promotionValue` greater than 0, highest `promotionValue` first, relevance breaks ties); `jobView`: `JOB_VIEW_SMALL` (default), `JOB_VIEW_MINIMAL` or `JOB_VIEW_FULL`; `orderBy`: default relevance descending (`RELEVANCE_DESC`).
- Required field: `requestMetadata` (user and session information for the search request).
- Pagination: by default Job Search returns 100 results in a single call (or fewer). `pageSize` is the number of results returned; `nextPageToken` is returned with each page and points to the start of the next page (empty when there are no more results); `offset` is the offset between the top job of a page and the most relevant job (with `pageSize` 10, the first page has offset 0 and the next offset 10). Job Search returns a maximum of 5000 jobs; if the total exceeds 5000, all pages after the page containing the 5000th result are blank. The source recommends a page size of 20 results or less to avoid latency issues.
- Spell check is optional and is enabled or disabled with the `disableSpellCheck` field; when enabled, the corrected query is in the `spellResult` field of the response.
- Every search and histogram request must include `RequestMetadata`; `userId`, `sessionId` and `domain` should be obfuscated. It keeps the job seeker's experience consistent across concurrently running model versions and feeds tuning.
- Search terms can be detected as job entities: a query "intern" is treated as employment type `INTERN`, so a job with "intern" in its description but another `EMPLOYMENT_TYPE` is not returned. Set the employment type on every job.
- With pagination, all request fields other than `pageSize`, `nextPageToken` and `offset` must stay the same, otherwise result order can be inconsistent. Issue one search call per rendered page rather than client-side paging.
- Each search generates a unique `requestID` returned in `ResponseMetadata`; log it for troubleshooting and include it in support tickets. The console **Jobs and companies** page shows job statistics and exports data by job, company or tenant.
- The result count does not always match histogram results or the actual number of jobs returned.
- Source: https://docs.cloud.google.com/talent-solution/job-search/docs/search (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/talent-solution/job-search/docs/search-filters
- Corrected from the official docs: the sample code is written as `"jobQuery":` followed by `{"query":"general", "query_language_code":"fr-FR"}}` (two closing braces, one opening brace), as an indented (unfenced) block on the Search filters page.

## Related

- [search-filters.md](./search-filters.md)
- [jobs.md](./jobs.md)
