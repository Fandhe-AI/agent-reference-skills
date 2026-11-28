---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-deidentify-storage
---

# De-identification of Cloud Storage data (concepts)

How Sensitive Data Protection creates de-identified copies of data stored in Cloud Storage, plus the limitations of the operation. An inspection job scans the files in the specified location, de-identifies any data that matches your criteria and writes each file, with the same filename, to an output directory in a different bucket.

## Signature / Usage

### Process

- Create an inspection job (`DlpJob`) configured to make de-identified copies of the Cloud Storage files.
- Each file is written to the output directory with the same filename as the original. If a file is included in the scan but no data matches the de-identification criteria, and there are no errors in its processing, the file is copied, unaltered, to the output directory.
- The output directory must be in a Cloud Storage bucket different from the bucket containing the input files. In the output directory, the file structure of the input directory is mirrored.
- Example: input `gs://input-bucket/folder1/folder1a`, output `gs://output-bucket/output-directory` gives `gs://output-bucket/output-directory/folder1/folder1a`.
- If a file exists in the output directory with the same filename as a de-identified file, that file is overwritten. If you don't want existing files to be overwritten, change the output directory before running the operation, or consider enabling object versioning on the output bucket.
- File-level access control lists (ACLs) of the original files are copied to the new files, regardless of whether sensitive data was found and de-identified. If the output bucket is configured only for uniform bucket-level permissions, and not fine-grained (object-level) permissions, the ACLs aren't copied.

### Inspection job with a de-identification action

Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-storage (the REST JSON input of a `DlpJob` with a `Deidentify` action):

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

- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/concepts-deidentify-storage (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/deidentify-storage
- Corrected from the official docs (in the borrowed snippet): the REST example writes `"actions": {` with a single `deidentify` object; `actions` is an array in the dlp v2 Discovery document.
- Use cases named by the source: generate anonymized datasets for non-production environments; share sanitized file repositories with third parties; automate privacy pipelines for ingested documents; enforce data residency and compartmentalization.
- Supported file type groups: CSV; Image (for supported image types, see https://docs.cloud.google.com/sensitive-data-protection/docs/supported-file-types); Text; TSV.
- Default de-identification behavior: you can provide de-identify templates for unstructured files (like text files with freeform text), structured files (like CSV files) and images. Without any de-identify template, findings in unstructured and structured files are replaced with their corresponding infoType (infoType replacement), and findings in images are covered with a black box.
- Disk space: only content stored in Cloud Storage is supported. The operation makes a copy of each file and does not modify or remove the original content; the copied data takes up roughly the same amount of additional disk space as the original data.
- Write access: the service agent of your project must have write access on the Cloud Storage output bucket.
- Sampling and finding limits: the operation doesn't support sampling; with the API you can't use `bytesLimitPerFile` and `bytesLimitPerFilePercent` in `CloudStorageOptions`, and you can't set a `FindingLimits` object in the `DlpJob`.
- Inspection: the data is first inspected according to the inspection configuration before de-identification; inspection can't be skipped.
- File extensions: file types of the input files are identified by file extension; files without extensions might not be de-identified, even if they are of supported types.
- Skipped files: files that exceed 60,000 KB (consider breaking large files into smaller chunks); file types not listed as supported; file types excluded from the `file_types_to_transform` field of the `Deidentify` action; files that encountered transformation errors.
- Order of output rows: there is no guarantee that the order of rows in a de-identified table matches the original table; to compare rows, use a unique identifier for each record. The inspection findings summary shows row numbers of the original table, not the de-identified table.
- Transient keys: if you choose a cryptographic method as the transformation method, first create a wrapped key using Cloud Key Management Service and provide that key in your de-identification template. Transient (raw) keys aren't supported.
- The job overwrites same-named files in the output directory; try it in a disposable project and bucket first.
- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP); the API stays `dlp.googleapis.com`. Pricing: see the Sensitive Data Protection pricing page ("Inspection and transformation of data in storage").
- Distance: Cloud Storage bucket features (object versioning, ACLs) are covered by `gcp-storage`; Cloud KMS wrapped keys by `gcp-security`.

## Related

- [deidentify-storage.md](./deidentify-storage.md)
- [deidentify-storage-console.md](./deidentify-storage-console.md)
- [redacting-sensitive-data.md](./redacting-sensitive-data.md)
