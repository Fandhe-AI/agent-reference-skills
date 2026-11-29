---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-storage-console
---

# De-identify Cloud Storage data in the Google Cloud console

Inspect a Cloud Storage directory and create de-identified copies of the supported files in a separate bucket, using Sensitive Data Protection in the Google Cloud console: configure an inspection job and enable its **Make a de-identified copy** action.

## Signature / Usage

### Prerequisites

- Billing and Sensitive Data Protection are enabled, and a Cloud Storage bucket with the data to de-identify exists.
- Storage inspection requires the OAuth scope `https://www.googleapis.com/auth/cloud-platform`.
- If all resources are in one project, the DLP API Service Agent role (`roles/dlp.serviceAgent`) on the service agent is sufficient (create the inspection job, read the files in the input directory, write the de-identified files in the output directory, write the transformation details in a BigQuery table).

### Create the job (console steps)

1. Go to **Create job or job trigger** and complete each step.
2. **Choose input data**: optionally a **Name**; **Resource location** (**Global** or a region); **Location** = **Google Cloud Storage**; **URL** = the input directory, for example `gs://input-bucket/folder1/folder1a` (to scan recursively, add a trailing slash and select **Scan recursively**); **Sampling method** = **No sampling**.
3. **Configure detection**: choose infoTypes from the list of predefined infoTypes, or select a template if one exists.
4. **Add actions**: turn on **Make a de-identified copy**; optionally set templates and **Export transformation details to BigQuery**; set **Cloud Storage output location**; optionally select **File types**.
5. **Schedule**: keep **None** to run the scan once, or click **Create a trigger to run the job on a periodic schedule**.
6. **Review** the configuration and click **Create**. If you didn't schedule the job, it starts immediately; after it completes, the console opens the **Job details** page.
7. To confirm: on **Job details** > **Configuration**, follow the links in **Output bucket for de-identified Cloud Storage data** and **Transformation Details**.

### API request for the same task

Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-storage (the REST JSON input of a `DlpJob` with a `Deidentify` action, from the API version of this task):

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

## Notes

- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-storage-console (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-storage
- Corrected from the official docs (in the borrowed snippet): the REST example writes `"actions": {` with a single `deidentify` object; `actions` is an array in the dlp v2 Discovery document.
- Add actions fields: **De-identification template** (optional) is the full resource name of the default de-identify template, if you created one. **Structured de-identification template** (optional) is the template for structured files; if you did not create one, the default template is used if you created one. **Image redaction template** (optional) is the template for images. **Export transformation details to BigQuery** (optional) takes **Project ID**, **Dataset ID** and **Table ID**; the table is created with the table ID that you provide, and if you don't provide one, the system automatically creates one. **Cloud Storage output location** is the URL of the directory for the de-identified files and must not be in the same Cloud Storage bucket as the input directory. **File types** (optional) selects the types of files to transform; by default all supported file types included in the scan are transformed.
- Without templates: the de-identify template's absence means the infoType replacement method is used for unstructured files; without a structured de-identify template, the default de-identify template is used, then infoType replacement; without an image redaction template, all findings in images are redacted with a black box. The de-identify template for unstructured files can't contain record transformations.
- Resources in separate projects: the service agent of your project also needs the Storage Object Viewer role (`roles/storage.objectViewer`) on the input bucket or the project that contains it, the Storage Object Creator role (`roles/storage.objectCreator`) on the output bucket or its project, and the BigQuery Data Editor role (`roles/bigquery.dataEditor`) on the transformation details table or its project.
- Sampling isn't supported on jobs and job triggers configured with de-identification.
- If you choose a cryptographic method, first create a wrapped key using Cloud Key Management Service and provide that key in your de-identification template; transient (raw) keys aren't supported.
- The BigQuery table contains one row for each transformation (description, success or error code, error details, bytes transformed, location of the transformed content, inspection job name) and does not contain the actual de-identified content. When data is written to a BigQuery table, billing and quota usage are applied to the project that contains the destination table.
- Output files overwrite same-named files in the output directory (see https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-deidentify-storage); try the job in a disposable project and bucket first.
- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API stays `dlp.googleapis.com`.
- Distance: Cloud Storage is covered by `gcp-storage`, BigQuery by `gcp-bigquery`, Cloud KMS by `gcp-security`.

## Related

- [concepts-deidentify-storage.md](./concepts-deidentify-storage.md)
- [deidentify-storage.md](./deidentify-storage.md)
- [redacting-sensitive-data.md](./redacting-sensitive-data.md)
