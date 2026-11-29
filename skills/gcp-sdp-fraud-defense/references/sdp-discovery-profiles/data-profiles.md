---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/data-profiles
---

# Sensitive Data Discovery Overview (Data Profiles)

The Sensitive Data Protection discovery service (sometimes called data profiler) continuously monitors the data resources in your organization, folder, or project. It classifies the data into infoTypes, assesses sensitivity and risk levels, and generates data profiles. Profiles can be sent to other Google Cloud services such as Security Command Center and Knowledge Catalog. Discovery is configured through a discovery scan configuration (also called data profile configuration) that sets the scope, resource type, inspection template, schedules, actions and service agent.

## Signature / Usage

### How discovery works

1. Create a discovery scan configuration scoped to an organization, folder, or project. Set filters, the profiling schedule, the inspection template, and optional actions (for example a Pub/Sub notification when a profile's sensitivity level changes).
2. Sensitive Data Protection scans all supported resources in scope for the infoTypes in the inspection template.
3. It generates data profiles:
   - BigQuery or Cloud SQL: one table data profile per table, one column data profile per column, one project data profile per project scanned.
   - Cloud Storage or storage in other clouds: one file store data profile per bucket, one project data profile per project scanned.
4. It performs the actions enabled in the configuration.
5. While the configuration is active, data you add or modify is profiled automatically.

### Service agent ID

The service agent in the service agent container profiles data on your behalf. Its ID has this format, where `PROJECT_NUMBER` is the numerical identifier of the service agent container:

```text
service-PROJECT_NUMBER@dlp-api.iam.gserviceaccount.com
```

## Options / Props

### Roles at the organization or folder level

| Purpose | Predefined role | Relevant permissions |
|---|---|---|
| Create a discovery scan configuration and view data profiles | DLP Administrator (`roles/dlp.admin`) | dlp.columnDataProfiles.list, dlp.fileStoreProfiles.list, dlp.inspectTemplates.create, dlp.jobs.create, dlp.jobs.list, dlp.jobTriggers.create, dlp.jobTriggers.list, dlp.projectDataProfiles.list, dlp.tableDataProfiles.list |
| Create a project to be used as the service agent container | Project Creator (`roles/resourcemanager.projectCreator`) | resourcemanager.organizations.get, resourcemanager.projects.create |
| Grant discovery access | Organization Administrator (`roles/resourcemanager.organizationAdmin`) or Security Admin (`roles/iam.securityAdmin`) | resourcemanager.organizations.getIamPolicy, resourcemanager.organizations.setIamPolicy |
| View data profiles (read-only) | DLP Data Profiles Reader (`roles/dlp.dataProfilesReader`) | dlp.columnDataProfiles.list, dlp.fileStoreProfiles.list, dlp.projectDataProfiles.list, dlp.tableDataProfiles.list |
| View data profiles (read-only) | DLP Reader (`roles/dlp.reader`) | dlp.jobs.list, dlp.jobTriggers.list |

### Roles at the project level

| Purpose | Predefined role | Relevant permissions |
|---|---|---|
| Configure and view data profiles | DLP Administrator (`roles/dlp.admin`) | dlp.columnDataProfiles.list, dlp.fileStoreProfiles.list, dlp.inspectTemplates.create, dlp.jobs.create, dlp.jobs.list, dlp.jobTriggers.create, dlp.jobTriggers.list, dlp.projectDataProfiles.list, dlp.tableDataProfiles.list |
| View data profiles (read-only) | DLP Data Profiles Reader (`roles/dlp.dataProfilesReader`) | dlp.columnDataProfiles.list, dlp.fileStoreProfiles.list, dlp.projectDataProfiles.list, dlp.tableDataProfiles.list |
| View data profiles (read-only) | DLP Reader (`roles/dlp.reader`) | dlp.jobs.list, dlp.jobTriggers.list |

### Inspection template region support

| Scenario | Support |
|---|---|
| Data in `us`, template in `us` | Supported |
| Data in `global`, template in `us` | Not supported |
| Data in `us`, template in `global` | Supported |
| Data in `us`, template in `us-east1` | Not supported |
| Data in `us-east1`, template in `us` | Not supported |
| Data in `us`, template in `asia` | Not supported |

## Notes

- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Discovery types: BigQuery and BigLake (profiles at the project, table and column levels; tables supported by the BigQuery Storage Read API, including standard BigQuery tables, table snapshots and BigLake tables stored in Cloud Storage; not supported: BigQuery Omni tables, tables where the serialized data size of individual rows exceeds the maximum the BigQuery Storage Read API supports (128 MB), and non-BigLake external tables like Google Sheets); Cloud SQL (project, table and column levels; connection details for each Cloud SQL instance must be provided before discovery can begin); Cloud Storage (bucket level; detected files are grouped into file clusters with a summary for each cluster); Vertex AI (a file store data profile or a table data profile, depending on whether training data is stored in Cloud Storage or BigQuery); Amazon S3 (bucket level) and Azure Blob Storage (container level), both grouped into file clusters; Cloud Run environment variables (secrets in Cloud Run functions and Cloud Run service revision environment variables are sent to Security Command Center; no data profiles are generated).
- Project Creator (`roles/resourcemanager.projectCreator`): without it you can still create a scan configuration, but the service agent container must be an existing project. Organization Administrator (`roles/resourcemanager.organizationAdmin`) or Security Admin (`roles/iam.securityAdmin`): without one of them you can still create a scan configuration, but someone with one of these roles must then grant discovery access to the service agent.
- Scan configuration scopes: organization, folder, project, single data resource. At the organization and folder levels, if two or more active scan configurations have the same project and discovery type in scope, the one closest to the project runs discovery for it, even if a project-level scan configuration with the same discovery type exists. A project-level scan configuration always profiles the target project and can't override one for a parent folder or organization. A single-resource scan configuration is intended to explore and test profiling on a single data resource. You can create only one scan configuration for each combination of scope and discovery type.
- Default reprofiling frequency: BigQuery, for each table wait 30 days, then reprofile if it has changes in the schema, table rows or inspection template; Cloud SQL, for each table wait 30 days, then reprofile on schema or inspection template changes; Vertex AI, for each resource wait 30 days, then reprofile if the inspection template has changes; file store (Google Cloud or other clouds; a file storage bucket or container), wait 30 days, then reprofile if the inspection template has changes.
- Custom reprofiling frequencies: **Do not reprofile** (never reprofile after the initial profiles are generated), **Reprofile daily** (wait 24 hours), **Reprofile weekly** (wait 7 days), **Reprofile monthly** (wait 30 days).
- A service agent container is a project used to track billed charges for organization- and folder-level profiling. For project-level configurations the profiled project itself serves this purpose.
- Scan configuration location: the first configuration sets the region, and all later configurations are stored in the same region. Metadata about the data to be profiled is copied to that region; the data itself is not moved or copied.
- You must have an inspection template in each region where you have data to be profiled. A template in the `global` region is used for regions with no dedicated template; without one, profiling fails with an error for those resources. Changing an inspection template applies only to future scans unless a schedule with reprofile on inspection template change is set.
- Reprofiling on update: the schedule is the longest time Sensitive Data Protection waits for updates to accumulate. Once reprofiling begins it can take up to 24 hours; if longer in subscription pricing mode, check remaining capacity for the month.
- Retention: the latest version of a data profile is retained indefinitely and replaced on reprofile. Deleting a data profile forces a reprofile unless the data is excluded from the discovery configuration. Each profile includes a snapshot of the scan configuration and inspection template used.
- Data residency: data is processed in the region where it is stored and profiles are stored in the same region or multi-region (Google Cloud data). A multi-region (for example `us`) is treated as one region distinct from `us-west1`. Zonal resources such as a Cloud SQL instance in `us-central1-a` are processed and stored in `us-central1`. Resources in unsupported regions are skipped with an error. For other clouds, profiles are stored alongside the scan configuration; an in-memory copy of the data is read in that region and the source states no guarantees about where data passes through after reaching the public internet (encrypted with SSL).
- To see profiles from all regions together, turn on **Save data profile copies to BigQuery**.
- The source discloses that Sensitive Data Protection does its best to assess customer data accurately but cannot commit to 100% accuracy across all scenarios. Improvements to the detection algorithm may automatically regenerate profiles and redo actions at no Sensitive Data Protection charge, but other services (for example BigQuery) may charge.
- Distance: BigQuery, Security Command Center, Knowledge Catalog and Pub/Sub themselves are covered by `gcp-bigquery`, `gcp-security-compliance`, `gcp-knowledge-catalog` and `gcp-messaging-workflows`.
- The source also shows a diagram, screenshots and links to per-discovery-type configuration pages (organization / folder and project level).
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/data-profiles (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [profile-project.md](./profile-project.md)
- [manage-data-profiles.md](./manage-data-profiles.md)
- [analyze-data-profiles.md](./analyze-data-profiles.md)
- [sensitivity-risk-calculation.md](./sensitivity-risk-calculation.md)
- [troubleshoot-data-profiles.md](./troubleshoot-data-profiles.md)
