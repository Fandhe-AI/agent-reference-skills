---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/schedule-inspection-scan
---

# Schedule an inspection scan (quickstart)

Console quickstart that creates a job trigger scanning a BigQuery public dataset (street addresses of bike share stations). Job triggers automate running jobs against Cloud Storage, BigQuery and Firestore in Datastore mode (Datastore).

## Signature / Usage

### Enable the API

Needs the `serviceusage.services.enable` permission (Owner `roles/owner`, or Service Usage Admin `roles/serviceusage.serviceUsageAdmin`). Console enable link: `dlp.googleapis.com`.

### Console steps

1. Open **Create job or job trigger**. Set Job ID `quickstart-job-trigger`; keep **Resource location** at **Global (any region)**.
2. Storage type **BigQuery**: Project ID `bigquery-public-data`, Dataset ID `austin_bikeshare`, Table ID `bikeshare_stations`; Maximum number of rows `10`.
3. Detection: **Manage infoTypes**, select `STREET_ADDRESS`; confidence threshold **Possible**.
4. Actions: turn on **Notify by email**.
5. Schedule: **Create a trigger to run the job on a periodic schedule**; **Trigger scan repeats**: **Weekly**.
6. Review the JSON summary, **Create**, then **Confirm create**.
7. On **Trigger details** click **Run now**; open the triggered job under **Triggered jobs** to view results.

### JSON shape of a scheduled job trigger

The quickstart is console-only. For reference, this is the REST `projects.jobTriggers.create` JSON input from the job trigger page: a trigger with a `schedule` that runs every 86,400 seconds (24 hours) and starts a Datastore inspection scan (the quickstart instead scans a BigQuery table weekly).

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

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/creating-job-triggers (the quickstart page itself has no code). A successful request creates a new scheduled job trigger.
- Choosing **Create a trigger to run the job on a periodic schedule** is what makes a job into a job trigger; without a schedule you create a single job that runs only once.
- The scan reads around 700 bytes; up to 1 GB of storage data per month can be inspected free of charge (see Storage inspection job pricing).
- **Possible** is sufficient for most purposes; if matches are routinely too broad choose a higher threshold, if too few choose a lower one.
- Who receives the email notification is described on [concepts-actions.md](./concepts-actions.md).
- Clean up: delete the project (deletes everything in it; custom project IDs are lost) or delete only the job trigger (**Inspection** > **Job triggers** > trigger actions menu > **Delete** > **Confirm**). Use a disposable project.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/schedule-inspection-scan (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [concepts-job-triggers.md](./concepts-job-triggers.md)
- [concepts-actions.md](./concepts-actions.md)
