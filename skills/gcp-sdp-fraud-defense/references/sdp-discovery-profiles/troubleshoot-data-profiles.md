---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/troubleshoot-data-profiles
---

# Troubleshoot Data Profiles

Resolutions for errors shown by the Sensitive Data Protection discovery service. Errors for a scan configuration are visible in the configuration's details.

## Signature / Usage

### Service agent container doesn't have the DLP API enabled

Occurs when creating an organization-level scan configuration without the `serviceusage.services.enable` permission on the project chosen as the service agent container.

```text
Permission denied to enable service [dlp.googleapis.com]
```

Resolve either by creating a new service agent container (ask an administrator for `roles/resourcemanager.projectCreator` on the organization, edit the configuration, create a new container, save) or by updating the container (get a role with `serviceusage.services.enable` on that project, view the configuration details, find the error and click **Repair**).

### Service agent can't read an access-controlled column

Occurs when profiling a table with column-level security through policy tags.

```text
Permission denied for DLP API service account 'SERVICE_AGENT_ID'
while accessing a BigQuery table. Access Denied: BigQuery BigQuery: User does
not have permission to access policy tag "POLICY_TAG_ID" on column FIELD_NAME.
```

Grant the service agent the **Fine-Grained Reader** role (`roles/datacatalog.categoryFineGrainedReader`) on IAM. Sensitive Data Protection periodically retries data it failed to profile.

### Service agent doesn't have data profiling access

Scan status is **Active with errors** after an organization- or folder-level configuration is created.

```text
None of the driver projects (PROJECT_ID) have MISSING_PERMISSION
permission for organizations/ORGANIZATION_ID.
```

The **DLP Organization Data Profiles Driver** role (`roles/dlp.orgdriver`) could not be granted automatically because the creator lacked permission to grant data profiling access. Grant data profiling access to the service agent (see "Grant data profiling access to a service agent" in the Sensitive Data Protection docs).

### Service account can't query a table

```text
Permission denied error: Permission denied for DLP API service account 'SERVICE_AGENT_ID'
while accessing BigQuery table. Access Denied: Table TABLE: User does not have
permission to query table TABLE. Permission denied for DLP API service account
'SERVICE_AGENT_ID' while accessing BigQuery table. Access Denied: Table TABLE:
User does not have permission to query TABLE. [TIMESTAMP]
```

Confirm the table still exists, then print its current IAM policy:

```bash
bq get-iam-policy TABLE
```

Grant **DLP API Service Agent** (`roles/dlp.serviceAgent`) to the service agent:

```bash
bq add-iam-policy-binding --member=serviceAccount:SERVICE_AGENT_ID \
    --role=roles/dlp.serviceAgent TABLE
```

Example output:

```text
Successfully added member 'SERVICE_AGENT_ID' to role 'roles/dlp.serviceAgent' in IAM policy for table 'TABLE':

{
 "bindings": [
   {
     "members": [
       "serviceAccount:SERVICE_AGENT_ID"
     ],
     "role": "roles/dlp.serviceAgent"
   }
 ],
 "etag": "BwXNAPbVq+A=",
 "version": 1
}
```

### Service account can't publish to a Pub/Sub topic

```text
Permission missing to publish notifications on Cloud Pub/Sub topic 'TOPIC_NAME'.
The DLP API service account 'SERVICE_AGENT_ID' must must have at least the Pub/Sub Publisher role.
```

Grant publishing access at project or topic level (for example **Pub/Sub Publisher**, `roles/pubsub.publisher`).

### Inspection template can't be used for data in a different region

```text
Data in region DATA_REGION cannot be profiled using template in region
TEMPLATE_REGION. Regional template can only be used to profile data
in the same region. If profiling data in multiple regions, use a global template.
```

Copy the template to the `global` region, copy its full resource name, edit the scan configuration, enter the new name and save.

```text
projects/PROJECT_ID/locations/REGION/inspectTemplates/TEMPLATE_ID
```

### Unsupported table

The table gets a partial profile with table metadata and this error:

```text
Unimplemented error: Table of type `TABLE_TYPE` is not currently supported for inspection. [DATE_TIME].
```

To avoid partial profiles: edit the scan configuration, in **Manage schedules** click **Edit schedule**, open the **Conditions** tab and click **Profile supported tables** under **Tables to profile**.

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- `SERVICE_AGENT_ID` is the ID of the service agent that needs to query the table, for example `service-0123456789@dlp-api.iam.gserviceaccount.com`. `TABLE` is the full resource name of the BigQuery table in the format `PROJECT_ID:DATASET_ID.TABLE_ID`, for example `project-id:dataset-id.table-id`. `DATA_REGION` is the region where the data resides and `TEMPLATE_REGION` the region where the inspection template resides.
- The `bq` commands are BigQuery CLI commands, not gcloud; they are copied verbatim from the source and were not checked against gcloud help. `bq add-iam-policy-binding` changes the table's IAM policy; try it on a disposable table first.
- The Pub/Sub error message repeats "must" ("must must have") in the source; kept verbatim.
- Sensitive Data Protection periodically retries profiling data it failed to profile (policy tag, query permission and region errors).
- If Pub/Sub has configuration or permission issues, notifications are retried for up to two weeks, then discarded.
- Premade Data Studio report problems are covered in the analyze page; automatic tagging problems are covered in the "Control IAM access to resources based on data sensitivity" troubleshooting section.
- The source also shows Console steps (Cloud Shell activation, IAM page).
- Distance: BigQuery policy tags and IAM roles in general are covered by `gcp-bigquery` and `gcp-foundation`; Pub/Sub access by `gcp-messaging-workflows`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/troubleshoot-data-profiles (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [data-profiles.md](./data-profiles.md)
- [profile-project.md](./profile-project.md)
- [analyze-data-profiles.md](./analyze-data-profiles.md)
- [manage-data-profiles.md](./manage-data-profiles.md)
