---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/how-to-hybrid-jobs
---

# Inspecting external data using hybrid jobs

How to create a hybrid job or hybrid job trigger for external data. Hybrid jobs let you stream data from virtually any source, including outside Google Cloud, to Sensitive Data Protection, which saves and aggregates the results. Sending `hybridInspect` requests, required labels and the Python sample are on [how-to-hybrid-jobs-send-data.md](./how-to-hybrid-jobs-send-data.md).

## Signature / Usage

### Create a hybrid job (API)

Call `projects.locations.dlpJobs.create`. `PROJECT_ID` is the project that stores the hybrid job; `REGION` is the geographic region for it.

```text
POST https://dlp.googleapis.com/v2/projects/PROJECT_ID/locations/REGION/dlpJobs
```

```json
{
  "jobId": "postgresql-table-comments",
  "inspectJob": {
    "actions": [
      {
        "jobNotificationEmails": {}
      },
      {
        "publishToStackdriver": {}
      }
    ],
    "inspectConfig": {
      "infoTypes": [
        {
          "name": "EMAIL_ADDRESS"
        }
      ],
      "minLikelihood": "POSSIBLE",
      "includeQuote": true
    },
    "storageConfig": {
      "hybridOptions": {
        "description": "Hybrid job for data from the comments field of a table that contains customer appointment bookings",
        "requiredFindingLabelKeys": [
          "appointment-bookings-comments"
        ],
        "labels": {
          "env": "prod"
        },
        "tableOptions": {
          "identifyingFields": [
            {
              "name": "booking_id"
            }
          ]
        }
      }
    }
  }
}
```

The job ID in the response is prefixed with `i-` (here `i-postgresql-table-comments`); note it for `hybridInspect`. Stop a hybrid job explicitly with `projects.locations.dlpJobs.finish`.

### Create a hybrid job trigger (API)

Call `projects.locations.jobTriggers.create`.

```text
POST https://dlp.googleapis.com/v2/projects/PROJECT_ID/locations/REGION/jobTriggers
```

```json
{
    "triggerId": "postgresql-table-comments",
    "jobTrigger": {
      "triggers": [
        {
          "manual": {}
        }
      ],
      "inspectJob": {
        "actions": [
          {
            "jobNotificationEmails": {}
          },
          {
            "publishToStackdriver": {}
          }
        ],
        "inspectConfig": {
          "infoTypes": [
              {
                "name": "EMAIL_ADDRESS"
              }
          ],
          "minLikelihood": "POSSIBLE",
          "limits": {},
          "includeQuote": true
        },
        "storageConfig": {
          "hybridOptions": {
            "description": "Hybrid job trigger for data from the comments field of a table that contains customer appointment bookings",
            "requiredFindingLabelKeys": [
                "appointment-bookings-comments"
              ],
            "labels": {
              "env": "prod"
            },
            "tableOptions": {
              "identifyingFields": [
                {
                  "name": "booking_id"
                }
              ]
            }
          }
        }
      }
    }
  }
```

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Hybrid jobs run until you stop them (call `projects.locations.dlpJobs.finish` explicitly; the DLP API doesn't automatically stop hybrid jobs) and accept all incoming data as long as it is properly routed and formatted. The DLP API automatically stops jobs within hybrid job triggers at the end of each day, so you don't need to call `finish` for them.
- With a hybrid job trigger you can stop the active job, change its configuration, start a new job within that trigger, and continue to send data to the same trigger without reconfiguring your `hybridInspect` requests.
- Console (**Create job or job trigger**, **Storage type** **Hybrid**): **Required labels** (up to 10; a `hybridInspect` request that doesn't specify one isn't processed); **Optional labels** (up to 10 key-value pairs attached to the results of all `hybridInspect` requests); **Tabular data options** (the field name of the primary key column if you plan to send tabular data). In **Schedule**, **None (run the one-off job immediately upon creation)** creates a hybrid job; **Create a trigger to run the job on a periodic schedule** creates a hybrid job trigger.
- The `DlpJobs` or `JobTrigger` object must set an `InspectJobConfig` in `inspectJob`, a `StorageConfig` in `storageConfig`, a `HybridOptions` object (metadata about the data) in `hybridOptions`, and any `actions` to perform at the end of each job. Specify what to scan for with `inspectTemplateName`, `inspectConfig`, or both; if both are set, their settings are combined.
- The `publishSummaryToCscc` and `publishFindingsToCloudDataCatalog` actions aren't supported for hybrid jobs.
- The examples process any `hybridInspect` request that has the label `appointment-bookings-comments`, scan for email addresses, attach `"env": "prod"` to findings, attach the `booking_id` value of the row to each finding for tabular data, send an email when the job stops (to IAM project owners and technical Essential Contacts), and send the findings to Cloud Monitoring when the job is stopped.
- Hybrid jobs and hybrid job triggers don't support filtering and sampling. Jobs and job triggers aren't subject to service level objectives (SLO); see [concepts-job-triggers.md](./concepts-job-triggers.md) for latency tips.
- Inspection results are available as Sensitive Data Protection generates them; actions such as Pub/Sub notifications don't occur until your application ends the hybrid job. If the Pub/Sub topic has configuration or permission issues, notifications are retried for up to two weeks, then discarded.
- Scenarios: one-off scan (create a hybrid job; call `projects.locations.dlpJobs.hybridInspect` as many times as needed; then `projects.locations.dlpJobs.finish`, which performs the actions); continuous monitoring (create a hybrid job trigger; `projects.locations.jobTriggers.activate`; `projects.locations.jobTriggers.hybridInspect` repeatedly; no `finish` needed, the actions run at the end of each day while the trigger is active); scan data coming into a database with controlled partitioning (each job in a trigger is one partition: `activate` returns the job ID of a single job, send data to that job with `projects.locations.dlpJobs.hybridInspect`, call `finish`, then activate again for the next partition); monitor traffic from a proxy (create and activate a trigger, call `projects.locations.jobTriggers.hybridInspect` indefinitely with metadata in each request; no `finish` needed).
- The source also shows the JSON output of both create requests (omitted). Creating a job or trigger, even from APIs Explorer, creates a real resource; use a disposable project.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/how-to-hybrid-jobs (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [how-to-hybrid-jobs-send-data.md](./how-to-hybrid-jobs-send-data.md)
- [concepts-hybrid-jobs.md](./concepts-hybrid-jobs.md)
- [concepts-actions.md](./concepts-actions.md)
- [concepts-job-triggers.md](./concepts-job-triggers.md)
