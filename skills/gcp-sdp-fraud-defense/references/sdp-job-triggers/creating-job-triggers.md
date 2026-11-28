---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers
---

# Creating and Managing Inspection Jobs and Job Triggers

Each Sensitive Data Protection inspection scan runs as a job resource (`DlpJob`) over Cloud Storage buckets, BigQuery tables, Datastore kinds, or external (hybrid) data. A job trigger (`JobTrigger`) automates the creation of jobs on a periodic schedule and can also be run on demand. This page covers creating, listing, getting, updating, activating and deleting jobs and job triggers, plus latency and "new content only" scanning.

## Signature / Usage

### Create an inspection job (REST)

A job is the `DlpJob` resource; create it with `projects.dlpJobs.create`. This sample is a BigQuery inspection scan restricted to a time span, saving findings to BigQuery. A successful request creates a job, even from API Explorer.

```json
{
  "inspectJob": {
    "storageConfig": {
      "bigQueryOptions": {
        "tableReference": {
          "projectId": "bigquery-public-data",
          "datasetId": "san_francisco_sfpd_incidents",
          "tableId": "sfpd_incidents"
        }
      },
      "timespanConfig": {
        "startTime": "2020-01-01T00:00:01Z",
        "endTime": "2020-01-31T23:59:59Z",
        "timestampField": {
          "name": "timestamp"
        }
      }
    },
    "inspectConfig": {
      "infoTypes": [
        {
          "name": "PERSON_NAME"
        },
        {
          "name": "STREET_ADDRESS"
        }
      ],
      "excludeInfoTypes": false,
      "includeQuote": true,
      "minLikelihood": "LIKELY"
    },
    "actions": [
      {
        "saveFindings": {
          "outputConfig": {
            "table": {
              "projectId": "[PROJECT-ID]",
              "datasetId": "[DATASET-ID]"
            }
          }
        }
      }
    ]
  }
}
```

The response has `"type": "INSPECT_JOB"` and `"state": "PENDING"`, with `name` of the form `projects/[PROJECT-ID]/dlpJobs/[JOB-ID]`.

### Create a job trigger (Python)

Adapted (not in the official docs): the first line is `from typing import List, Optional` because the sample uses `List[str]` but imports only `Optional`.

```python
from typing import List, Optional

import google.cloud.dlp


def create_trigger(
    project: str,
    bucket: str,
    scan_period_days: int,
    info_types: List[str],
    trigger_id: Optional[str] = None,
    display_name: Optional[str] = None,
    description: Optional[str] = None,
    min_likelihood: Optional[int] = None,
    max_findings: Optional[int] = None,
    auto_populate_timespan: Optional[bool] = False,
) -> None:
    """Creates a scheduled Data Loss Prevention API inspect_content trigger.
    Args:
        project: The Google Cloud project id to use as a parent resource.
        bucket: The name of the GCS bucket to scan. This sample scans all
            files in the bucket using a wildcard.
        scan_period_days: How often to repeat the scan, in days.
            The minimum is 1 day.
        info_types: A list of strings representing info types to look for.
            A full list of info type categories can be fetched from the API.
        trigger_id: The id of the trigger. If omitted, an id will be randomly
            generated.
        display_name: The optional display name of the trigger.
        description: The optional description of the trigger.
        min_likelihood: A string representing the minimum likelihood threshold
            that constitutes a match. One of: 'LIKELIHOOD_UNSPECIFIED',
            'VERY_UNLIKELY', 'UNLIKELY', 'POSSIBLE', 'LIKELY', 'VERY_LIKELY'.
        max_findings: The maximum number of findings to report; 0 = no maximum.
        auto_populate_timespan: Automatically populates time span config start
            and end times in order to scan new content only.
    Returns:
        None; the response from the API is printed to the terminal.
    """

    # Instantiate a client.
    dlp = google.cloud.dlp_v2.DlpServiceClient()

    # Prepare info_types by converting the list of strings into a list of
    # dictionaries (protos are also accepted).
    info_types = [{"name": info_type} for info_type in info_types]

    # Construct the configuration dictionary. Keys which are None may
    # optionally be omitted entirely.
    inspect_config = {
        "info_types": info_types,
        "min_likelihood": min_likelihood,
        "limits": {"max_findings_per_request": max_findings},
    }

    # Construct a cloud_storage_options dictionary with the bucket's URL.
    url = f"gs://{bucket}/*"
    storage_config = {
        "cloud_storage_options": {"file_set": {"url": url}},
        # Time-based configuration for each storage object.
        "timespan_config": {
            # Auto-populate start and end times in order to scan new objects
            # only.
            "enable_auto_population_of_timespan_config": auto_populate_timespan
        },
    }

    # Construct the job definition.
    job = {"inspect_config": inspect_config, "storage_config": storage_config}

    # Construct the schedule definition:
    schedule = {
        "recurrence_period_duration": {"seconds": scan_period_days * 60 * 60 * 24}
    }

    # Construct the trigger definition.
    job_trigger = {
        "inspect_job": job,
        "display_name": display_name,
        "description": description,
        "triggers": [{"schedule": schedule}],
        "status": google.cloud.dlp_v2.JobTrigger.Status.HEALTHY,
    }

    # Convert the project id into a full resource id.
    parent = f"projects/{project}"

    # Call the API.
    response = dlp.create_job_trigger(
        request={"parent": parent, "job_trigger": job_trigger, "trigger_id": trigger_id}
    )

    print(f"Successfully created trigger {response.name}")
```

### Create a job trigger (REST)

A job trigger is the `JobTrigger` resource; create it with `projects.jobTriggers.create`. This sample starts a Datastore inspection scan every 86,400 seconds (24 hours).

```json
{
  "jobTrigger":{
    "displayName":"JobTrigger1",
    "description":"Starts an inspection of a Datastore kind",
    "triggers":[
      {
        "schedule":{
          "recurrencePeriodDuration":"86400s"
        }
      }
    ],
    "status":"HEALTHY",
    "inspectJob":{
      "storageConfig":{
        "datastoreOptions":{
          "kind":{
            "name":"Example-Kind"
          },
          "partitionId":{
            "projectId":"[PROJECT_ID]",
            "namespaceId":"[NAMESPACE_ID]"
          }
        }
      },
      "inspectConfig":{
        "infoTypes":[
          {
            "name":"PHONE_NUMBER"
          }
        ],
        "excludeInfoTypes":false,
        "includeQuote":true,
        "minLikelihood":"LIKELY"
      },
      "actions":[
        {
          "saveFindings":{
            "outputConfig":{
              "table":{
                "projectId":"[PROJECT_ID]",
                "datasetId":"[BIGQUERY_DATASET_NAME]",
                "tableId":"[BIGQUERY_TABLE_NAME]"
              }
            }
          }
        }
      ]
    }
  }
}
```

### List, get and delete (REST)

```text
GET https://dlp.googleapis.com/v2/projects/[PROJECT-ID]/dlpJobs?key={YOUR_API_KEY}
```

```text
GET https://dlp.googleapis.com/v2/projects/[PROJECT-ID]/jobTriggers?key={YOUR_API_KEY}
```

Replace `[JOB-IDENTIFIER]` with the job identifier, which starts with `i-`.

```text
GET https://dlp.googleapis.com/v2/projects/[PROJECT-ID]/dlpJobs/[JOB-IDENTIFIER]?key={YOUR_API_KEY}
```

```text
DELETE https://dlp.googleapis.com/v2/projects/[PROJECT-ID]/dlpJobs/[JOB-IDENTIFIER]?key={YOUR_API_KEY}
```

```text
DELETE https://dlp.googleapis.com/v2/projects/[PROJECT-ID]/jobTriggers/[JOB-TRIGGER-NAME]?key={YOUR_API_KEY}
```

### Force an immediate run of a job trigger

After a job trigger is created, activate it to force an immediate run for testing. `PROJECT_ID` is the project billed for access charges; `JOB_TRIGGER_NAME` is the full resource name, for example `projects/my-project/locations/global/jobTriggers/123456789`.

```bash
curl --request POST \
    -H "Content-Type: application/json" \
    -H "Accept: application/json" \
    -H "Authorization: Bearer $(gcloud auth print-access-token)" \
    -H "X-Goog-User-Project: PROJECT_ID" \
    'https://dlp.googleapis.com/v2/JOB_TRIGGER_NAME:activate'
```

### Update a job trigger (REST)

Use `projects.jobTriggers.patch`; you must also specify `updateMask`, whose value is in `FieldMask` format. This request updates the trigger with a new infoType and a new minimum likelihood; the original values are replaced by the new values.

```text
PATCH https://dlp.googleapis.com/v2/projects/[PROJECT_ID]/jobTriggers/[JOB_TRIGGER_NAME]?key={YOUR_API_KEY}
```

```json
{
  "jobTrigger":{
    "inspectJob":{
      "inspectConfig":{
        "infoTypes":[
          {
            "name":"US_INDIVIDUAL_TAXPAYER_IDENTIFICATION_NUMBER"
          }
        ],
        "minLikelihood":"LIKELY"
      }
    }
  },
  "updateMask":"inspectJob(inspectConfig(infoTypes,minLikelihood))"
}
```

### Limit scans to only new content

Setting `TimespanConfig` to auto-populate makes Sensitive Data Protection scan only data added or modified since the trigger last ran.

```text
...
  timespan_config {
        enable_auto_population_of_timespan_config: true
      }
...
```

## Notes

- Name: Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API stays `dlp.googleapis.com`.
- Prematurely canceling an operation midway through a job still incurs costs for the portion of the job that was completed. See https://cloud.google.com/sensitive-data-protection/pricing.
- Console input data (summary; the source gives the full click-path): storage types are Cloud Storage (bucket URL, or Include/exclude and Browse; "Scan folder recursively" scans the specified directory and all contained directories, otherwise only the specified directory), BigQuery (project, dataset and table identifiers), Datastore (project, namespace (optional) and kind) and, for jobs only, Hybrid (required labels, optional labels and options for tabular data; the job trigger section does not list Hybrid). Job and job trigger names are optional and can use letters, numbers and hyphens; without a name Sensitive Data Protection assigns a unique number identifier.
- Sampling is an optional way to save resources for a very large amount of data, and is not supported on jobs and job triggers configured to de-identify findings. For BigQuery, you can sample a subset of the total selected rows; for Cloud Storage, a file that exceeds "Max byte size to scan per file" is scanned up to that size, then the scan moves to the next file. "Start sampling from top" starts at the first row (BigQuery) or the beginning of each file (Cloud Storage); "Start sampling from random start" starts at a random row (BigQuery) or, for Cloud Storage, applies only to files that exceed the maximum size (smaller files are scanned in their entirety, larger ones up to the maximum). A partial scan also needs a percentage.
- Advanced configuration: Files (Cloud Storage only) selects the file types to scan: binary, text, image, CSV, TSV, Microsoft Word, Microsoft Excel, Microsoft Powerpoint, PDF and Apache Avro in the jobs section (the job trigger section omits CSV and TSV); choosing Binary scans files of unrecognized types; the exhaustive list is `FileType` (https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/FileType). Identifying fields (BigQuery only) are the columns that uniquely identify each row (dot notation for nested fields); you must also turn on the Save to BigQuery action, and each exported finding then contains the values of the identifying fields.
- Detection: completing Configure detection is optional; if you skip it, Sensitive Data Protection scans for a default set of infoTypes, which might include infoTypes you don't need, so leaving InfoTypes blank is not recommended. You can reuse an inspection template, choose built-in (for example `US_SOCIAL_SECURITY_NUMBER`) or custom infoType detectors, add inspection rulesets (exclusion rules with full, partial or inverse match for text, hotword rules, adjustment rules), and set a confidence threshold on a likelihood scale from "Very unlikely" to "Very likely"; the default "Possible" is sufficient for most purposes.
- Schedule: "Specify time span" limits the files or rows to scan by date (start time and end time; leave blank for no limit). Without a schedule you effectively create a single job that starts immediately and runs once; clicking Create before setting a schedule creates a job that runs once, immediately. For a periodic job trigger, the default recurrence is also the minimum, 24 hours; the maximum is 60 days. With "Limit scans only to new content", only rows that are at least three hours old are included for BigQuery inspection (see https://docs.cloud.google.com/sensitive-data-protection/docs/known-issues#bq-timespan).
- REST methods used on this page: `projects.dlpJobs.create`, `list`, `get` and `delete` for jobs; `projects.jobTriggers.create`, `list`, `patch` and `delete` for job triggers; `POST https://dlp.googleapis.com/v2/JOB_TRIGGER_NAME:activate` to force an immediate run.
- Corrected from the official docs: the Python create-trigger sample reads `from typing import Optional` but uses `List[str]`; the import was changed to `from typing import List, Optional`.
- Source inconsistency: the REST create-job text says "The job is a Datastore inspection scan" but its JSON scans a BigQuery table.
- Source inconsistency: the Python get-job sample uses `projects/{project}/locations/global/dlpJobs/{job_name}`, while the REST get shows `projects/[PROJECT-ID]/dlpJobs/[JOB-IDENTIFIER]`; the Python get sample is not reproduced here.
- The REST examples carry `?key={YOUR_API_KEY}` as the source writes it; restrict any API key you use. The activate example uses an OAuth access token instead.
- Deleting a job also deletes its results; results saved externally (such as to BigQuery) are untouched. Patching a job trigger replaces the previous value instead of appending to it: to keep the original infoType detector, specify both in the patch request. Try deleting jobs and job triggers and forcing `:activate` runs in a disposable project first.
- Job latency: no service level objectives (SLO) are guaranteed for jobs and job triggers, and latency can't be determined in advance. To help reduce it, enable sampling when available; avoid infoTypes you don't need, especially `PERSON_NAME`, `FEMALE_NAME`, `MALE_NAME`, `FIRST_NAME`, `LAST_NAME`, `DATE_OF_BIRTH`, `LOCATION`, `STREET_ADDRESS` and `ORGANIZATION_NAME`, which can make requests run much more slowly; always specify infoTypes explicitly (do not use an empty infoTypes list); and, if possible, use a different processing region. If latency persists, use `content.inspect` or `content.deidentify` requests instead of jobs; these are covered by the Sensitive Data Protection Service Level Agreement (https://cloud.google.com/sensitive-data-protection/sla).
- A job can complete successfully with no data inspected: an existing but empty file, a data asset that doesn't exist or no longer exists, an empty Cloud Storage bucket, recursive scanning disabled with only folders at the top level of the bucket, no files of the selected type, or no updates since the last run when inspecting only new content. Check Bytes scanned on the Job details page or `processedBytes` in the DLP API.
- To trigger a scan on every file upload to Cloud Storage, see "Automating the classification of data uploaded to Cloud Storage" (Cloud Run functions) at https://docs.cloud.google.com/sensitive-data-protection/docs/automating-classification-of-data-uploaded-to-cloud-storage.
- Omitted: the source also shows C#, Go, Java, Node.js and PHP for each operation, and Python for create-job, list jobs, get / delete job, list / delete / update trigger; the JSON output examples; and the Console click-paths. Storage and BigQuery themselves belong to the `gcp-storage` and `gcp-bigquery` skills.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
