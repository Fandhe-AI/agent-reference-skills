---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/add-aspects
---

# Add Knowledge Catalog Aspects From Data Profiles

Sensitive Data Protection can automatically attach a `Sensitive Data Protection profile` aspect to Knowledge Catalog entries after it profiles your resources, so you can search for sensitive and high-risk data. The aspect holds the calculated sensitivity level, the calculated data risk level and the detected infoTypes.

## Signature / Usage

### Enable the Dataplex API in all projects of an organization or folder

Replace `RESOURCE_ID` (organization or folder number) and `RESOURCE_TYPE` (`organizations` or `folders`). The script enables the API in every project found.

```bash
#!/bin/bash

RESOURCE_ID="RESOURCE_ID"

gcloud asset search-all-resources \
    --scope="RESOURCE_TYPE/$RESOURCE_ID" \
    --asset-types="cloudresourcemanager.googleapis.com/Project" \
    --format="value(name)" |
    while read project_name; do
      project_id=$(echo "$project_name" | sed 's|.*/||')
      gcloud services enable "dataplex.googleapis.com" --project="$project_id"
    done
```

### Example search queries (Knowledge Catalog Search field)

Enter these in the **Search** field of the Knowledge Catalog **Search** page. Find the generated aspect for a table data profile (replace `TABLE_ID` with the ID of the profiled table):

```text
name:TABLE_ID
```

All resources that have the `Sensitive Data Protection profile` aspect:

```text
aspect:sensitive-data-protection-profile
```

Resources with a given sensitivity score (replace `SENSITIVITY_SCORE` with `HIGH`, `MODERATE`, `UNKNOWN`, or `LOW`):

```text
aspect:sensitive-data-protection-profile.sensitivity=SENSITIVITY_SCORE
```

Resources with a given risk score (replace `DATA_RISK_LEVEL` with `HIGH`, `MODERATE`, `UNKNOWN`, or `LOW`):

```text
aspect:sensitive-data-protection-profile.risk=DATA_RISK_LEVEL
```

Resources that have a project-level profile, or an organization-level profile:

```text
aspect:sensitive-data-protection-profile.projectProfile
```

```text
aspect:sensitive-data-protection-profile.organizationProfile
```

## Options / Props

### Top-level aspect fields

| Display name | Example value | Description |
|---|---|---|
| `Sensitivity` | `MODERATE` | The calculated sensitivity level of the table |
| `Risk` | `MODERATE` | The calculated data risk level of the table |
| `InfoTypes` | - `infoType`: `CREDIT_CARD_NUMBER` - `infoType`: `PHONE_NUMBER` - `infoType`: `US_SOCIAL_SECURITY_NUMBER` | A list of all infoTypes found in the table, including predicted infoTypes and other infoTypes. This field is included if at least one infoType was detected in the table. |
| `Column InfoTypes` | - `infoType`: `CREDIT_CARD_NUMBER` - `infoType`: `PHONE_NUMBER` | A list of all predicted infoTypes found in all columns of the table. This field is included if at least one predicted infoType was detected in the table. |
| `Project Profile` | See Project Profile and Organization Profile on this page. | Included if the resource was profiled through a project-level scan configuration. |
| `Organization Profile` | See Project Profile and Organization Profile on this page. | Included if the resource was profiled through a organization-level or folder-level scan configuration. |

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Nested fields: each `Project Profile` or `Organization Profile` field contains nested `Sensitivity` and `Risk` fields with the values listed in the data profile; if the data profile lists predicted infoTypes and other infoTypes, those are available as nested `Column InfoTypes` and `InfoTypes`. Each also contains `Profile` (the full resource name of the data profile, `projects/PROJECT_ID/locations/LOCATION/tableDataProfiles/PROFILE_ID` or `organizations/ORGANIZATION_ID/locations/LOCATION/tableDataProfiles/PROFILE_ID`) and `Profile Link` (a link to the profile in the Google Cloud console, `https://console.cloud.google.com/security/sensitive-data-protection/projects/PROJECT_ID/locations/LOCATION/tableDataProfiles/PROFILE_ID` or the `organizations/ORGANIZATION_ID/...` form). A resource profiled at both levels has both fields.
- Supported resources: BigQuery tables; Cloud SQL tables (you must enable the integration of Knowledge Catalog on your Cloud SQL instance); Vertex AI datasets created from BigQuery tables.
- Roles for viewing aspects: Dataplex Catalog Viewer (`roles/dataplex.catalogViewer`), BigQuery Data Viewer (`roles/bigquery.dataViewer`), Vertex AI Viewer (`roles/aiplatform.viewer`); required permissions `dataplex.entries.list`, `dataplex.entries.get`, `bigquery.datasets.get`, `bigquery.tables.get`, `aiplatform.datasets.get`.
- Roles for the all-projects script: Cloud Asset Viewer (`roles/cloudasset.viewer`) on the organization or folder (`cloudasset.assets.searchAllResources`), and DLP User (`roles/dlp.user`) on each project in which you want to enable the Dataplex API (`serviceusage.services.use`).
- The action is **Send to Dataplex Catalog as aspects**; it is enabled by default when you create a scan configuration, and must be enabled when editing one. It applies to new and updated profiles only.
- Cloud Storage buckets: Knowledge Catalog doesn't ingest them, so the feature is unavailable when you profile Cloud Storage data.
- If a resource was profiled at both levels, the aspect shows the union of infoTypes and the highest sensitivity and data risk ratings (for example `MODERATE` wins over `LOW`).
- The Dataplex API must be enabled in each project containing data to add aspects for; enabling needs `serviceusage.services.enable` (for example `roles/serviceusage.serviceUsageAdmin`).
- Searching only finds data you can access through IAM.
- Deprecated: "To migrate a discovery configuration that is set to use the deprecated **Send to Dataplex as tags** action, follow these steps:" (https://docs.cloud.google.com/sensitive-data-protection/docs/add-aspects, retrieved 2026-11-28): edit the discovery configuration that is configured to send discovery results to Data Catalog as tags, enable **Send to Dataplex Catalog as aspects**, and click **Save**.
- Deprecated: "| Feature | Deprecated date | Shutdown date | Details |" and "| Tag tables in Knowledge Catalog based on insights from data profiles | February 3, 2025 | September 30, 2025 | Data Catalog is discontinued, and this feature is shut down." Source: https://docs.cloud.google.com/sensitive-data-protection/docs/deprecations (retrieved 2026-11-28)
- The source also shows Console click-paths, which are omitted.
- Distance: Knowledge Catalog (Dataplex) itself is covered by `gcp-knowledge-catalog`; BigQuery by `gcp-bigquery`; `gcloud services enable` and IAM by `gcp-foundation`.
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/add-aspects (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [add-aspects-inspection-job.md](./add-aspects-inspection-job.md)
- [enable-discovery-actions.md](./enable-discovery-actions.md)
