---
source: https://docs.cloud.google.com/translate/docs/advanced/automl-upgrade
---

# Upgrade AutoML Resources

Resources created with the deprecated AutoML API (legacy datasets and models) can be upgraded to Cloud Translation (native) resources and managed through the Cloud Translation - Advanced API without service interruption or additional cost. The upgrade copies legacy resources and creates native ones; legacy resources are not changed. Future enhancements to datasets and custom models (such as additional language pair support) apply only to Cloud Translation.

## Signature / Usage

The upgrade itself is done in the Google Cloud console (Cloud Translation, Datasets or Models, then Upgrade, select resources, Start upgrading). You can upgrade some or all of your resources. When you upgrade a dataset, any models associated with it are also upgraded automatically; only models without an underlying dataset (for example, the dataset was deleted) can be upgraded manually on their own. The native resources are identical to legacy resources except for their resource IDs.

After upgrading, call the Cloud Translation API with the native resource IDs. The example below (taken from the Document Translation page) references a model by its resource name in a document translation request.

```json
{
  "source_language_code": "SOURCE_LANGUAGE",
  "target_language_code": "TARGET_LANGUAGE",
  "document_input_config": {
    "gcsSource": {
      "inputUri": "gs://INPUT_FILE_PATH"
    }
  },
  "document_output_config": {
    "gcsDestination": {
      "outputUriPrefix": "gs://OUTPUT_FILE_PREFIX"
    }
  },
  "model": "projects/MODEL_PROJECT_ID/locations/MODEL_LOCATION/models/MODEL_ID",
  "glossary_config": {
    "glossary": "projects/GLOSSARY_PROJECT_ID/locations/MODEL_LOCATION/glossaries/GLOSSARY_ID"
  }
}
```

## Options / Props

### Legacy vs native resources

| Feature | Legacy | Native |
|---|---|---|
| Import data into datasets (API) | CSV file specifying source file locations in Cloud Storage | TMX and TSV file locations in Cloud Storage |
| Export data | Segment pairs from a dataset, or data from the model evaluation (test set with model predictions) | Segment pairs from a dataset only |
| Data splits by source file | Console lists source files and the split per file; imported data can be deleted by source file | Not applicable; native datasets don't track source file information |
| Model evaluation | Against a new test set or an existing dataset | Against a new test set only |
| Cancel operations | Dataset import and model creation can be canceled | Long-running operations cannot be canceled |

## Notes

- Upgraded and legacy resources coexist but are managed by different APIs; use the Cloud Translation API (`projects.locations.datasets`, `projects.locations.models`) for native resources, not the deprecated AutoML API. Update code and commands to the correct APIs and native resource IDs; use the Cloud Translation API for predictions (translating text with a custom model).
- After upgrading at least one resource, the Google Cloud console switches to the Cloud Translation API for the whole project (other users see it too): new datasets are native by default and new custom models are trained through the Cloud Translation API.
- Deleting legacy resources (console: Datasets or Models, legacy tables, More > Delete, Confirm) is destructive; do it only after you have fully migrated, and try the flow in a disposable project first.
- Deprecated: the source calls the AutoML API "the [deprecated](https://docs.cloud.google.com/translate/automl/docs/deprecations) AutoML API".
- Snippet taken from https://docs.cloud.google.com/translate/docs/advanced/translate-documents (the page has no code of its own).
- Deprecated: "| Feature | Deprecated date | Shutdown date | Details |" and "| AutoML Translation | September 16, 2024 | September 30, 2025 | Migrate your applications to Cloud Translation - Advanced to replicate the functionality of AutoML Translation. |" Source: https://docs.cloud.google.com/translate/automl/docs/deprecations (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/translate/docs/advanced/automl-upgrade (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [custom-translation-quickstart.md](./custom-translation-quickstart.md)
- [custom-translations.md](./custom-translations.md)
- [translate-documents.md](./translate-documents.md)
