---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-storage
---

# De-identify Cloud Storage data with the DLP API

Inspect a Cloud Storage resource and create de-identified copies of the data in a separate bucket, by creating an inspection job (`DlpJob`) with a `Deidentify` action through the Cloud Data Loss Prevention API of Sensitive Data Protection. The operation does not modify or remove the original content.

## Signature / Usage

### Prerequisites

- Billing is enabled, Sensitive Data Protection (`dlp.googleapis.com`) is enabled, and a Cloud Storage bucket with the data to de-identify exists.
- Storage inspection requires the OAuth scope `https://www.googleapis.com/auth/cloud-platform`. The code examples require an OAuth 2.0 access token.
- If all resources are in one project, the DLP API Service Agent role (`roles/dlp.serviceAgent`) on the service agent is sufficient (create the inspection job, read the files in the input directory, write the de-identified files in the output directory, write the transformation details in a BigQuery table).

### Request body

```text
POST https://dlp.googleapis.com/v2/projects/PROJECT_ID/dlpJobs
```

Adapted (not in the official docs): `actions` is an array in the dlp v2 Discovery document (`InspectJobConfig.actions`, `"type": "array"`), so the source's `"actions": {` is written as `"actions": [{` and its closing `}` as `}]`; nothing else changed.

```json
{
   "inspect_job": {
     "storage_config": {
       "cloud_storage_options": {
         "file_set": {
           "url": "INPUT_DIRECTORY"
         }
       }
     },
     "inspect_config": {
       "info_types": [
         {
           "name": "PERSON_NAME"
         }
       ]
     },
     "actions": [{
       "deidentify": {
         "cloud_storage_output": "OUTPUT_DIRECTORY",
         "transformation_config": {
           "deidentify_template": "DEIDENTIFY_TEMPLATE_NAME",
           "structured_deidentify_template": "STRUCTURED_DEIDENTIFY_TEMPLATE_NAME",
           "image_redact_template": "IMAGE_REDACTION_TEMPLATE_NAME"
         },
         "transformation_details_storage_config": {
           "table": {
             "project_id": "TRANSFORMATION_DETAILS_PROJECT_ID",
             "dataset_id": "TRANSFORMATION_DETAILS_DATASET_ID",
             "table_id": "TRANSFORMATION_DETAILS_TABLE_ID"
           }
         },
         "fileTypesToTransform": ["IMAGE","CSV", "TEXT_FILE"]
       }
     }]
   }
 }
```

### Create the job with cURL

Save the request body as a JSON file, then run:

```bash
curl -s \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "X-Goog-User-Project: PROJECT_ID" \
https://dlp.googleapis.com/v2/projects/PROJECT_ID/dlpJobs \
-d @PATH_TO_JSON_FILE
```

Sensitive Data Protection returns the identifier of the new `DlpJob`, its status, and a snapshot of the inspection configuration:

```text
{
  "name": "projects/PROJECT_ID/dlpJobs/JOB_ID",
  "type": "INSPECT_JOB",
  "state": "PENDING",
  ...
}
```

### Retrieve the job result

```bash
curl -s \
-H "Content-Type: application/json" \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "X-Goog-User-Project: PROJECT_ID" \
https://dlp.googleapis.com/v2/projects/PROJECT_ID/dlpJobs/JOB_ID
```

In the source's response for a completed job (`"state": "DONE"`), the `DlpJob` includes `inspectDetails.result` (`processedBytes`, `totalEstimatedBytes`, `infoTypeStats`) and `actionDetails[].deidentifyDetails` (template snapshots and `deidentifyStats` with `transformedBytes` and `transformationCount`).

## Notes

- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-storage (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API keeps the `dlp` name. The source calls the API "Cloud Data Loss Prevention API".
- Corrected from the official docs: the REST example writes `"actions": {` with a single `deidentify` object; `actions` is an array in the dlp v2 Discovery document, and the same page's `projects.dlpJobs.get` response shows `"actions": [`. The response example with `...` is shown as `text`.
- Replace `PROJECT_ID` with the ID of the project where you want to store the inspection job; `PATH_TO_JSON_FILE` with the path to the JSON file that contains the request body; `JOB_ID` with the ID returned when you created the `DlpJob`.
- `INPUT_DIRECTORY`: the Cloud Storage directory to inspect, for example `gs://input-bucket/folder1/folder1a`. If the URL ends in a trailing slash, any subdirectories inside `INPUT_DIRECTORY` aren't scanned.
- `OUTPUT_DIRECTORY`: the Cloud Storage directory where you want to store the de-identified files; it must not be in the same Cloud Storage bucket as `INPUT_DIRECTORY`.
- `DEIDENTIFY_TEMPLATE_NAME`, `STRUCTURED_DEIDENTIFY_TEMPLATE_NAME`, `IMAGE_REDACTION_TEMPLATE_NAME`: full resource names of the default de-identify template (unstructured and structured files), the template for structured files and the image redaction template, if you created them, in the format `projects/projectName/(locations/locationId)/deidentifyTemplates/templateName`.
- `TRANSFORMATION_DETAILS_PROJECT_ID`, `TRANSFORMATION_DETAILS_DATASET_ID`, `TRANSFORMATION_DETAILS_TABLE_ID`: the project, BigQuery dataset and BigQuery table where you want to store the transformation details. If you don't provide a table ID, the system automatically creates one.
- Objects in the request: `inspectJob` (the `DlpJob` configuration for both the inspection and de-identification stages); `storageConfig` (the location of the content to inspect, here `CloudStorageOptions`); `inspectConfig` (here the built-in infoType `PERSON_NAME`); `actions` (the actions to take after the inspection portion of the job is complete); `deidentify` (de-identify the matched sensitive data according to the configuration inside); `transformation_config` (how to de-identify structured files, unstructured files and images; without it, sensitive data in text is replaced with its infoType and images get a black box); `transformation_details_storage_config` (where to store metadata about each transformation); `fileTypesToTransform` (limits de-identification to the listed file types; if unset, all supported file types included in the inspection are de-identified; the example de-identifies only image, CSV and text files).
- Source inconsistency: the source describes `cloud_storage_output` as "the URL of the Cloud Storage directory that you want to inspect", while `OUTPUT_DIRECTORY` (its value) is the directory where you want to store the de-identified files.
- Optional de-identify templates: the *de-identify template* is the default `DeidentifyTemplate` for unstructured files such as freeform text files; it can't contain a `RecordTransformations` object; if absent, `ReplaceWithInfoTypeConfig` is used. The *structured de-identify template* is for structured files such as CSV files and can contain `RecordTransformations`; if absent, the default de-identify template is used, and if that is also absent, `ReplaceWithInfoTypeConfig`. The *image redaction template* is for images and must contain an `ImageTransformations` object; if absent, all findings in images are redacted with a black box.
- If you choose a cryptographic method, first create a wrapped key using Cloud Key Management Service and provide that key in your de-identification template; transient (raw) keys aren't supported.
- Resources in separate projects: the service agent of your project also needs the Storage Object Viewer role (`roles/storage.objectViewer`) on the input bucket or the project that contains it, the Storage Object Creator role (`roles/storage.objectCreator`) on the output bucket or its project, and the BigQuery Data Editor role (`roles/bigquery.dataEditor`) on the transformation details table or its project.
- The supported options for limiting the files that a job with de-identification scans are file filtering by type (`FileType`) and regular expression (`FileSet`).
- When data is written to a BigQuery table, billing and quota usage are applied to the project that contains the destination table. The transformation details table does not store the actual de-identified content.
- Output files overwrite files with the same name in the output directory (see https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-deidentify-storage); try the job in a disposable project and bucket first.
- The source also shows C#, Go, Java, Node.js, PHP and Python samples (create the job, then poll until it completes) and the full `projects.dlpJobs.get` response example; they are omitted here for size. The Python sample documents `timeout` as "The number of seconds to wait for a response from the API" but prints "Job did not complete within {timeout} minutes."
- Distance: Cloud Storage buckets are covered by `gcp-storage`, BigQuery by `gcp-bigquery`, Cloud KMS wrapped keys by `gcp-security`.
- Reference: https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.dlpJobs/create

## Related

- [concepts-deidentify-storage.md](./concepts-deidentify-storage.md)
- [deidentify-storage-console.md](./deidentify-storage-console.md)
- [redacting-sensitive-data.md](./redacting-sensitive-data.md)
