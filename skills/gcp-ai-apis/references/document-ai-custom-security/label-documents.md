---
source: https://docs.cloud.google.com/document-ai/docs/label-documents
---

# Label Documents

A labeled dataset is required to train, up-train, or evaluate a processor version. This page describes how to apply labels from the processor schema to imported documents: manual labeling, auto-labeling, importing pre-labeled `Document` JSON, labeling best practices, description prompts, resync, dataset migration, and selective labeling. It assumes a processor that supports training, a dataset, imported documents, and a defined schema.

## Signature / Usage

### Import pre-labeled documents

You can import JSON `Document` files. If the `entity` in the document matches the label in the processor schema, the `entity` is converted to a label instance by the importer. Ways to get JSON Document files: exporting a dataset from another processor, sending a processing request to an existing processor, or using the import toolkit to convert existing labels from another system (for example, CSV format label to JSON documents). The import procedure is the same as importing documents into a dataset.

Snippet taken from https://docs.cloud.google.com/document-ai/docs/create-dataset (the `dataset.importDocuments` call; this page has no code block of its own). Save the request body in `request.json` first; the request bodies are on the create dataset page.

Adapted (not in the official docs): the URL ends in `dataset:importDocuments` (custom method) instead of the source's `dataset/importDocuments`.

```bash
curl -X POST \
-H "Authorization: Bearer $(gcloud auth print-access-token)" \
-H "Content-Type: application/json; charset=utf-8" \
-d @request.json \
"https://LOCATION-documentai.googleapis.com/v1beta3/projects/PROJECT_ID/locations/LOCATION/processors/PROCESSOR_ID/dataset:importDocuments"
```

## Options / Props

### Labeling options

- Manual: manually label your documents in the Google Cloud console
- Auto-labeling: use an existing processor version to generate labels
- Import pre-labeled documents: save time if you already have labeled documents

### Use keyboard shortcuts in console

| Action | Shortcut |
|---|---|
| Zoom in | Alt + = (Option + = on macOS) |
| Zoom out | Alt + - (Option + - on macOS) |
| Zoom to fit | Alt + 0 (Option + 0 on macOS) |
| Scroll to zoom | Alt + Scroll (Option + Scroll on macOS) |
| Panning | Scroll |
| Reversed panning | Shift + Scroll |
| Drag to pan | Space + Mouse drag |
| Undo | Ctrl + Z (Control + Z on macOS) |
| Redo | Ctrl + Shift + Z (Control + +Shift + Z on macOS) |

### Resync dataset usage notes

- If you delete a document from the Cloud Storage folder, resync removes it from the dataset.
- If you add a document to the Cloud Storage folder, resync does not add it to the dataset. To add documents, import them.
- If you modify document labels in the Cloud Storage folder, resync updates the document labels in the dataset.

### Supported features and limitations

| Feature | Description | Supported |
|---|---|---|
| Support for old processors | Might not work well with old processors with previously imported dataset | No |

## Notes

- The GitHub link `https://github.com/GoogleCloudPlatform/document-ai-samples/tree/main/incubator-tools/rename_entity_type` is the source's own link to the repository's default branch (`main`), not to a commit or tag; no commit is pinned here, so the linked files can change after the retrieval date (2026-11-28).
- Field naming for generative AI extraction: use the same language the document uses (`Employer Address` becomes `employer_address`, not `emplr_addr`); spaces are not supported, use `_`; field names cannot be changed, so to test other names use the rename entity name tool (https://github.com/GoogleCloudPlatform/document-ai-samples/tree/main/incubator-tools/rename_entity_type), import the dataset, enable the new entities and disable or delete the old fields.
- Zero-shot and few-shot learning (Gemini-based models) can give high-performing models with little to no training data; few-shot is more effective with tidy, carefully labeled data, typically at least 10 testing and 10 training examples.
- Parent-child entities: label only the child entities (parents update automatically); label the first child, then associate related children with that line, and select New Parent Entity for each new line item. The source says "Parent-child entities are supported for tables with up to three layers of nesting. Foundation models support three tiers of fields (grandparent, parent, child), so child entities can have one level of children." (see the source inconsistency note below). Quick tables (Add more rows) work only on horizontally aligned rows. For checkboxes, select only the checkbox itself.
- Source inconsistency: the parent-child nesting limit is stated differently on three source pages, and the create dataset and evaluate pages do not say which model types their limit applies to: the label documents page says "Parent-child entities are supported for tables with up to three layers of nesting. Foundation models support three tiers of fields (grandparent, parent, child), so child entities can have one level of children."; the create dataset page says "Nesting depth is limited to 1, meaning that child entities cannot contain other child entities."; the evaluate page says "Parent / child entities are a Preview feature and only supported for tables with one layer of nesting." The generative AI page's "Three-level nesting" section says "Custom Extractor now provides three levels of nesting." and its note says "Three levels of nesting is only supported if using generative AI ("Foundation") model types within the Custom Extractor. Extract, classify, and splitting models only support two levels of nesting."; it determines the model type from the `ProcessorVersion` `modelType` field in v1beta3 (in the `documentai` `v1beta3` Discovery document, `GoogleCloudDocumentaiV1beta3ProcessorVersion.modelType` has the values `MODEL_TYPE_UNSPECIFIED`, `MODEL_TYPE_GENERATIVE` and `MODEL_TYPE_CUSTOM`). The custom classifier page says "Labels are flat and don't support child entities." The release notes for February 29, 2024 say "The Custom Extractor supports three levels of nesting so you can easily extract structured data from complex documents and tables". The create dataset and evaluate pages do not name a model type for their limit; their sentences are quoted as written.
- Source: https://docs.cloud.google.com/document-ai/docs/ce-with-genai#three-level_nesting (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/document-ai/docs/custom-classifier (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/document-ai/docs/release-notes (retrieved 2026-11-28)
- Auto-labeling populates labels only if the processor version supports that label; schema compliance is not enforced, so you must label all instances of each entity for training. Auto-labeled documents cannot be used to train, up-train or in the test set until you review and select Mark as Labeled.
- Best practices: create labeling instructions with common and corner cases; label all occurrences of an entity (even `REQUIRED_ONCE` / `OPTIONAL_ONCE`); prefer the default bounding box tool, then the select text tool; if OCR does not detect a value correctly, do not manually correct it, as it would be unusable for training; train annotators; review the first ~10 documents of a new labeler; have annotations checked by at least one more trained annotator.
- Description prompts (custom extractor and custom classifier): a label description helps train the processor; it can mitigate false positives between similar labels.
- Migrate a dataset: only documents and their labels are exported; schema, document assignments (training/test/unassigned) and labeling status are not exported. Copy-import then train is not identical to training the source processor (random initial values); use the `importProcessorVersion` API call to import-migrate the exact same model between projects (best practice for dev to staging to production, if policies allow). If Cloud Storage is in another project, grant the Storage Object Creator role (`roles/storage.objectCreator`) to the Document AI core service agent `service-{project-id}@gcp-sa-prod-dai-core.iam.gserviceaccount.com`. Role ID source: https://docs.cloud.google.com/iam/docs/roles-permissions/storage (retrieved 2026-11-14, as recorded in the `gcp-storage` skill's IAM reference).
- Selective labeling: recommends diverse documents to label; each run selects the most diverse (up to 30) documents. Requires a custom document extractor processor with at least 100 documents for training (25 for testing); with zero suggested documents, import more. Label the Suggested category, use Auto-label if the processor is trained, review with Review now, then Train now.
- Corrected from the official docs: the create dataset page's import command uses `.../dataset/importDocuments`; the `documentai` `v1beta3` Discovery document's path is `v1beta3/{+dataset}:importDocuments` (`POST`).
- The source's macOS redo shortcut is written `Control + +Shift + Z`; it is copied as written.
- Resync keeps the dataset's Cloud Storage folder consistent with Document AI's internal index of metadata (console: **Processor Details**, next to **Storage location**, **Re-sync Dataset**).
- Export dataset (**Export Dataset**) writes all documents as JSON `Document` files into three sub-folders, **Test**, **Train**, and **Unassigned**; a document's labeling status is not exported, so re-imported documents won't be marked **auto-labeled**.
- Console click-paths and screenshots in the source are omitted.
- Source: https://docs.cloud.google.com/document-ai/docs/label-documents (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-dataset.md](./create-dataset.md)
- [evaluate.md](./evaluate.md)
- [custom-extractor-overview.md](./custom-extractor-overview.md)
- [custom-classifier.md](./custom-classifier.md)
- [custom-splitter.md](./custom-splitter.md)
