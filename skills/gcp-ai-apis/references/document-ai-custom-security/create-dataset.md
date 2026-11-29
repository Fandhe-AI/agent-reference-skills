---
source: https://docs.cloud.google.com/document-ai/docs/create-dataset
---

# Create a Dataset and Import Documents

A labeled dataset of documents is required to train, up-train, or evaluate a processor version. This page covers creating the dataset (Google-managed or a Cloud Storage location you provide), importing and deleting documents through the `v1beta3` API, and assigning documents to the training or test set. Defining the processor schema is on the dataset schema page. It assumes a processor that supports training, up-training, or evaluation already exists (the console then shows a **Train** tab).

## Signature / Usage

Replacements used in the samples: `LOCATION` (your processor location), `PROJECT_ID`, `PROCESSOR_ID` (the ID of your custom processor), `GCS_URI` (your Cloud Storage URI where dataset documents are stored).

### Create the dataset (`processors.updateDataset`)

A dataset resource is a singleton resource in a processor, which means that there is no create resource RPC. Instead, you use the `updateDataset` RPC to set the preferences.

```text
PATCH https://LOCATION-documentai.googleapis.com/v1beta3/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/dataset
```

Request body for a Cloud Storage bucket you provide.

Adapted (not in the official docs): added the comma after `"name"`, the colons after `"gcs_managed_config"` and `"gcs_prefix"`, and removed `"spanner_indexing_config" {}`, which is not a `Dataset` field.

```json
{
    "name":"projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/dataset",
    "gcs_managed_config": {
        "gcs_prefix": {
            "gcs_uri_prefix": "GCS_URI"
        }
    }
}
```

Request body for a Google-managed dataset.

Adapted (not in the official docs): added the comma after `"name"` and removed `"spanner_indexing_config": {}`, which is not a `Dataset` field.

```json
{
    "name":"projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/dataset",
    "unmanaged_dataset_config": {}
}
```

Save the request body in a file named `request.json`, then:

```bash
curl -X PATCH \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
-d @request.json \
"https://LOCATION-documentai.googleapis.com/v1beta3/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/dataset"
```

You should receive a JSON response similar to the following:

```json
{
    "name": "projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID"
}
```

### Import documents (`dataset.importDocuments`)

Additional replacements: `DATASET_TYPE` is the dataset type to which you want to add documents, either `DATASET_SPLIT_TRAIN` or `DATASET_SPLIT_TEST`; `TRAINING_SPLIT_RATIO` is the ratio of documents which you want to autoassign to the training set. The source writes `DATASET_TYPE` and `GCS_URI` (train or test body) and `TRAINING_SPLIT_RATIO` (auto-split body) without quotes, so these bodies are shown as `text`; `DATASET_TYPE` and `GCS_URI` are JSON strings and `TRAINING_SPLIT_RATIO` is a number. In the auto-split body, `"GCS_URI"` is quoted because it replaces the source's quoted bucket literal.

Add documents to either the training or the test dataset.

Adapted (not in the official docs): `batch_documents_import_configs` is a list, so its value is wrapped in `[` `]`, and a comma is added after `"dataset_split": DATASET_TYPE`.

```text
{
    "batch_documents_import_configs": [{
        "dataset_split": DATASET_TYPE,
        "batch_input_config": {
        "gcs_prefix": {
            "gcs_uri_prefix": GCS_URI
        }
        }
    }]
}
```

Autosplit the documents between the training and test dataset.

Adapted (not in the official docs): `batch_documents_import_configs` is wrapped in `[` `]`, and the source's bucket `"gs://test_sbindal/pdfs-1-page/"` is replaced by the `GCS_URI` placeholder.

```text
{
    "batch_documents_import_configs": [{
        "auto_split_config": {
        "training_split_ratio": TRAINING_SPLIT_RATIO
        },
        "batch_input_config": {
        "gcs_prefix": {
            "gcs_uri_prefix": "GCS_URI"
        }
        }
    }]
}
```

Save the request body in `request.json`, then:

Adapted (not in the official docs): the URL ends in `dataset:importDocuments` (custom method) instead of the source's `dataset/importDocuments`.

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
-d @request.json \
"https://LOCATION-documentai.googleapis.com/v1beta3/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/dataset:importDocuments"
```

The response is an operation name (`projects/PROJECT_ID/locations/LOCATION/operations/OPERATION_ID`). You can use `ImportDocumentsMetadata` to get the status of each document import; the source suggests storing all the `DocumentId` returned as part of import metadata, which can be used to get and delete individual documents from the dataset.

### Delete documents (`dataset.batchDeleteDocuments`)

`DOCUMENT_ID` is the document ID blob returned by the `ImportDocuments` request (a `DocumentId` object), so the body is shown as `text`.

Adapted (not in the official docs): `document_ids` is a list of `DocumentId` objects, so `DOCUMENT_ID` is wrapped in `[` `]`.

```text
{
"dataset_documents": {
    "individual_document_ids": {
    "document_ids": [DOCUMENT_ID]
    }
    }
}
```

Adapted (not in the official docs): the URL ends in `dataset:batchDeleteDocuments` (custom method) instead of the source's `dataset/batchDeleteDocuments`.

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
-d @request.json \
"https://LOCATION-documentai.googleapis.com/v1beta3/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/dataset:batchDeleteDocuments"
```

The response is an operation name, as for the import.

### Sample datasets

Public Cloud Storage folders with pre-labeled and unlabeled sample `Document` JSON files of multiple document types, usable for up-training or custom extractors depending on the document type:

```text
gs://cloud-samples-data/documentai/Custom/
gs://cloud-samples-data/documentai/Custom/1040/
gs://cloud-samples-data/documentai/Custom/Invoices/
gs://cloud-samples-data/documentai/Custom/Patents/
gs://cloud-samples-data/documentai/Custom/Procurement-Splitter/
gs://cloud-samples-data/documentai/Custom/W2-redacted/
gs://cloud-samples-data/documentai/Custom/W2/
gs://cloud-samples-data/documentai/Custom/W9/
```

## Options / Props

### Import assignment options

- Training: Assign to training set.
- Test: Assign to test set.
- Auto-split: Randomly shuffles documents in training and test set.
- Unassigned: Is not used in training or evaluation. You can manually assign later.

You can always modify the assignments later (console: **Data split**).

## Notes

- Source: https://docs.cloud.google.com/document-ai/docs/create-dataset (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the provided-bucket body was `"name":"projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/dataset"` (no comma), `"gcs_managed_config" {`, `"gcs_prefix" {` and `"spanner_indexing_config" {}`; the Google-managed body had `"unmanaged_dataset_config": {}` and `"spanner_indexing_config": {}` without commas. The `documentai` `v1beta3` Discovery document's `GoogleCloudDocumentaiV1beta3Dataset` has the fields `documentWarehouseConfig`, `gcsManagedConfig`, `name`, `satisfiesPzi`, `satisfiesPzs`, `state`, `unmanagedDatasetConfig` and no Spanner field; `google-cloud-documentai` 3.17.0 (`documentai_v1beta3.types.Dataset`, checked 2026-11-28) has none either.
- Corrected from the official docs: the import bodies wrote `"batch_documents_import_configs": {` (an object) and `"dataset_split": DATASET_TYPE` without a comma; the Discovery document defines `batchDocumentsImportConfigs` as an array. The delete body wrote `"document_ids": DOCUMENT_ID`; the Discovery document defines `documentIds` as an array of `GoogleCloudDocumentaiV1beta3DocumentId`.
- Adapted from the official docs: the auto-split import body hard-codes the bucket `"gcs_uri_prefix": "gs://test_sbindal/pdfs-1-page/"`; it is replaced by the `GCS_URI` placeholder used everywhere else on the page.
- Corrected from the official docs: the source's HTTP method lines and `curl` commands use `.../dataset/importDocuments` and `.../dataset/batchDeleteDocuments`; the Discovery document's paths are `v1beta3/{+dataset}:importDocuments` and `v1beta3/{+dataset}:batchDeleteDocuments` (`POST`).
- Dataset storage options: Google-managed or a custom location Cloud Storage. Unless you have special requirements (for example to keep documents in a set of CMEK-enabled folders), the source recommends the simpler Google-managed storage option. Once created, the dataset storage option cannot be changed for the processor. The folder or subfolder for a custom Cloud Storage location must start empty and be treated as strictly read-only; any manual changes to its contents might make the dataset unusable, risking its loss. In the console, the choice is made in the advanced options while creating a new processor (**Google-managed** storage or **I'll specify my own storage location**).
- Each imported document can contain up to 50 pages. Make sure the file names don't contain the unsupported characters `* ? [ ] %`.
- If your Cloud Storage is in a different Google Cloud project, grant the Storage Object Viewer role (`roles/storage.objectViewer`) to Document AI's core service agent `service-{project-id}@gcp-sa-prod-dai-core.iam.gserviceaccount.com`. Role ID source: https://docs.cloud.google.com/iam/docs/roles-permissions/storage (retrieved 2026-11-14, as recorded in the `gcp-storage` skill's IAM reference).
- Import brings in all supported file types as well as JSON `Document` files; for JSON `Document` files, Document AI imports the document and converts its `entities` into label instances. Document AI does not modify the import folder or read from the folder after import is complete. The **Activity** panel lists the files that were successfully imported as well as those that failed to import.
- Import with auto-labeling (when a previous processor version exists) auto-labels documents with that version. You cannot train or up-train on auto-labeled documents, or use them in the test set, without marking them as labeled; review and correct them, then select **Save**.
- Test set best practices: create it at the beginning of the processor development cycle and lock it in; at least 100 documents per document type are recommended; it should be representative of production traffic in terms of frequency (for example, if you expect 70% of W2 forms to be for year 2020 and 30% for 2019, then ~70% of the test set should consist of W2 2020 documents); if you extract people's names from international forms, include forms from all targeted countries.
- Training set best practices: documents already in the test set shouldn't be included in the training set. The final training set doesn't need to be as strictly representative; skewing it toward difficult labels might give better performance. Start with a small, randomly-sampled initial training set of roughly 10% of the total number of documents you plan to annotate, then iteratively evaluate and add more training data.
- The `documentai` `v1beta3` Discovery document describes `datasets.update` (required by `updateDataset`) as highly privileged: a principal with it can create new processors that can interact with any Cloud Storage bucket in your project.
- Deleting documents from a dataset is destructive; try these calls in a disposable project first.
- Omitted: the console steps and screenshots.

## Related

- [create-dataset-schema.md](./create-dataset-schema.md)
- [label-documents.md](./label-documents.md)
- [evaluate.md](./evaluate.md)
- [custom-extractor-overview.md](./custom-extractor-overview.md)
- [custom-classifier.md](./custom-classifier.md)
- [custom-splitter.md](./custom-splitter.md)
