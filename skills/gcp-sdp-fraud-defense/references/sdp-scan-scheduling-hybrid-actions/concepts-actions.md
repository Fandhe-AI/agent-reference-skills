---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-actions
---

# Actions for inspection and risk analysis jobs

An action is a task that Sensitive Data Protection performs after completing an inspection job or risk analysis, for example saving findings to BigQuery, publishing to Pub/Sub, or sending an email when the operation finishes or stops on error. Sensitive data discovery operations have a different set of actions ("Enable discovery actions").

## Signature / Usage

A summary of findings is saved within Sensitive Data Protection by default; retrieve it with `projects.dlpJobs.get`. Specify actions in the **Add actions** section of the console job workflow, or in the `Action` object of a DLP API job request.

The source has no code of its own; the block below is from the hybrid jobs page and shows `actions` in an `inspectJob`.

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

## Options / Props

### Supported operations

| Action | BigQuery inspection | Cloud Storage inspection | Datastore inspection | Hybrid inspection | Risk analysis |
|---|---|---|---|---|---|
| Save findings to BigQuery | ✓ | ✓ | ✓ | ✓ | ✓ |
| Save findings to Cloud Storage | ✓ | ✓ | ✓ | ✓ |   |
| Publish to Pub/Sub | ✓ | ✓ | ✓ | ✓ | ✓ |
| Publish to Security Command Center | ✓ | ✓ | ✓ |   |   |
| Publish to Knowledge Catalog | ✓ |   |   |   |   |
| Notify by email | ✓ | ✓ | ✓ | ✓ | ✓ |
| Publish to Cloud Monitoring | ✓ | ✓ | ✓ | ✓ |   |
| De-identify findings |   | ✓ |   |   |   |

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Save findings to BigQuery: each time a scan runs, findings are saved to the table you specify; they contain each finding's location and match likelihood. Without a table ID, BigQuery assigns a default name to a new table the first time the scan runs, similar to `dlpgoogleapisDATE_1234567890` (`DATE` is the scan date); an existing table gets findings appended. Billing and quota usage apply to the project that contains the destination table.
- Save findings to Cloud Storage: an existing bucket or folder; findings are exported in Protobuf text format as a `SaveToGcsFindingsOutput` object. When inspecting a Cloud Storage bucket, the bucket for exported findings must not be the bucket being inspected.
- Publish to Pub/Sub: a notification that contains the job name as an attribute, to one or more topics; the Sensitive Data Protection service account running the scan job needs publishing access on the topic.
- Publish to Security Command Center: a summary of the job results; the project must belong to an organization and Security Command Center must be activated at the organization level, otherwise findings won't appear.
- Publish to Knowledge Catalog: sends the results of a BigQuery inspection job to Knowledge Catalog.
- Notify by email: an email when the job completes, to IAM project owners and technical Essential Contacts.
- Publish to Cloud Monitoring: sends inspection results to Cloud Monitoring in Google Cloud Observability.
- Make a de-identified copy: de-identifies any findings in the inspected data and writes the de-identified content to a new file.
- Before viewing or analyzing results saved to BigQuery or Cloud Storage, verify that the job has completed.
- **Include quote** adds the string that matched the infoType detector to each finding. Quotes are potentially sensitive, so they are not included by default.
- If you don't save findings to BigQuery or Cloud Storage, scan results only contain statistics about the number and infoTypes of findings.
- If the Pub/Sub topic has configuration or permission issues, Sensitive Data Protection retries for up to two weeks, then discards the notification.
- Example scenario: inspect a shared BigQuery table every 24 hours for `US_SOCIAL_SECURITY_NUMBER`, publish a Pub/Sub notification to "projects/foo/scan_notifications", and have a Cloud Function fetch the job summary and, if findings exist, change BigQuery or IAM settings to restrict access. Security Command Center is documented in `gcp-security-compliance`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-actions (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/how-to-hybrid-jobs

## Related

- [concepts-hybrid-jobs.md](./concepts-hybrid-jobs.md)
- [querying-findings.md](./querying-findings.md)
- [concepts-job-triggers.md](./concepts-job-triggers.md)
