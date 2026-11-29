---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-job-triggers
---

# Jobs and job triggers

A job is an action that Sensitive Data Protection runs to either scan content for sensitive data or calculate the risk of re-identification. A job trigger is an event that automates the creation of jobs to scan Google Cloud storage repositories (Cloud Storage buckets, BigQuery tables, Datastore kinds) on an interval you set.

## Signature / Usage

### Limit scans to only new content

Set the `TimespanConfig` object to auto-populate, and Sensitive Data Protection only scans data that was added or modified since the trigger last ran (Cloud Storage and BigQuery):

```text
...
  timespan_config {
        enable_auto_population_of_timespan_config: true
      }
...
```

### Job trigger methods

A job trigger is represented in the DLP API by the `JobTrigger` object, with these built-in methods:

- Create a new job trigger: `projects.jobTriggers.create`
- Update an existing job trigger: `projects.jobTriggers.patch`
- Delete an existing job trigger: `projects.jobTriggers.delete`
- Retrieve an existing job trigger, including its configuration and status: `projects.jobTriggers.get`
- List all existing job triggers: `projects.jobTriggers.list`

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- There are two types of jobs: inspection jobs (inspect your content for sensitive data according to your criteria and generate summary reports of where and what type of sensitive data exists) and risk analysis jobs (analyze de-identified data and return metrics about the likelihood that the data can be re-identified).
- `JobTrigger` configuration fields include: the trigger's name, display name and description; a collection of `Trigger` objects, each containing a `Schedule` object that defines the scan recurrence in seconds; an `InspectJobConfig` object with the configuration for the triggered job; a `Status` enumeration that indicates whether the trigger is currently active; timestamp fields for creation, update and last run times; a collection of `Error` objects, if any were encountered when the trigger was activated.
- Scheduled triggers run on an interval that you set, from 1 day to 60 days.
- Prematurely canceling an operation midway through a job still incurs costs for the portion of the job that was completed. See the Sensitive Data Protection pricing page.
- No service level objectives (SLO) are guaranteed for jobs and job triggers. Latency depends on the amount of data, the repository, the type and number of infoTypes, the processing region and the computing resources available in that region.
- To reduce latency: enable sampling if available; avoid infoTypes you don't need; always specify infoTypes explicitly and never use an empty infoTypes list; if possible use a different processing region. If latency remains a problem, use `content.inspect` or `content.deidentify` requests, which are covered under the Service Level Agreement.
- These infoTypes can make requests run much more slowly than requests that don't include them: `PERSON_NAME`, `FEMALE_NAME`, `MALE_NAME`, `FIRST_NAME`, `LAST_NAME`, `DATE_OF_BIRTH`, `LOCATION`, `STREET_ADDRESS`, `ORGANIZATION_NAME`.
- For BigQuery inspection with auto-populated timespan, only rows that are at least three hours old are included (see the known issue "bq-timespan" in the official docs).
- To trigger a scan on each Cloud Storage upload, the source suggests Cloud Run functions ("Automating the classification of data uploaded to Cloud Storage").
- The snippet above is a fragment of the source with its own `...` elisions; it is not a complete request.
- The source shows no other code. Related actions: see [concepts-actions.md](./concepts-actions.md).
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-job-triggers (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [schedule-inspection-scan.md](./schedule-inspection-scan.md)
- [concepts-hybrid-jobs.md](./concepts-hybrid-jobs.md)
- [concepts-actions.md](./concepts-actions.md)
