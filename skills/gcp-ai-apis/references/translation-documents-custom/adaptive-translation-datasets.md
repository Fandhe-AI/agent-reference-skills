---
source: https://docs.cloud.google.com/translate/docs/advanced/adaptive-translation
---

# Adaptive Translation (datasets)

To use a dataset with adaptive translations (Cloud Translation - Advanced, v3), create a dataset, import sentence pairs from a TSV or TMX file (several files can go into one dataset), then request translations with it. When you use a dataset, Cloud Translation automatically selects the five reference sentences most similar to your source sentence. The dataset persists in your project until you delete it. Requirements and requests with reference sentence pairs are in [adaptive-translation.md](./adaptive-translation.md).

## Signature / Usage

### 1. Create a dataset

The source and target languages must match the languages that you intend to use in your translations ([adaptiveMtDatasets.create](https://docs.cloud.google.com/translate/docs/reference/rest/v3/projects.locations.adaptiveMtDatasets/create)).

```text
POST https://translation.googleapis.com/v3/projects/PROJECT_ID/locations/LOCATION/adaptiveMtDatasets
```

Adapted (not in the official docs): the closing quote after `DATASET_ID` in `name` is added (the source body is not valid JSON).

```json
{
  "name": "projects/PROJECT_ID/locations/LOCATION/adaptiveMtDatasets/DATASET_ID",
  "display_name": "DISPLAY_NAME",
  "source_language_code": "SOURCE_LANGUAGE",
  "target_language_code": "TARGET_LANGUAGE"
}
```

```python
def create_adaptive_mt_dataset():
  # Create a client
  client = translate.TranslationServiceClient()
  # Initialize request argument(s)
  adaptive_mt_dataset = translate.AdaptiveMtDataset()
  adaptive_mt_dataset.name = "projects/PROJECT_ID/locations/LOCATION/adaptiveMtDatasets/DATASET_ID"
  adaptive_mt_dataset.display_name = "DATASET_DISPLAY_NAME"
  adaptive_mt_dataset.source_language_code = "SOURCE_LANGUAGE_CODE"
  adaptive_mt_dataset.target_language_code = "TARGET_LANGUAGE_CODE"
  request = translate.CreateAdaptiveMtDatasetRequest(
      parent="projects/PROJECT_ID/locations/LOCATION",
      adaptive_mt_dataset=adaptive_mt_dataset,
  )
  # Make the request
  response = client.create_adaptive_mt_dataset(request=request)
  # Handle the response
  print(response)
```

### 2. Import example translations

Populate the dataset from a TSV or TMX file in Cloud Storage ([adaptiveMtDatasets.importAdaptiveMtFile](https://docs.cloud.google.com/translate/docs/reference/rest/v3/projects.locations.adaptiveMtDatasets/importAdaptiveMtFile)). `GCS_FILE_PATH` is the path to the source data file, such as `gs://example/data.tsv`.

```text
POST https://translation.googleapis.com/v3/projects/PROJECT_ID/locations/LOCATION/adaptiveMtDatasets/DATASET_ID:importAdaptiveMtFile
```

```json
{
  "gcs_input_source": {
    "input_uri": "GCS_FILE_PATH"
  }
}
```

```python
def import_adaptive_mt_file():
  # Create a client
  client = translate.TranslationServiceClient()
  gcs_input_source = translate.GcsInputSource()
  gcs_input_source.input_uri = "gs://SOURCE_LOCATION/FILE.tsv"
  # Initialize the request
  request = translate.ImportAdaptiveMtFileRequest(
      parent="projects/PROJECT_ID/locations/LOCATION/adaptiveMtDatasets/DATASET_ID",
      gcs_input_source=gcs_input_source
  )
  # Make the request
  response = client.import_adaptive_mt_file(request)
  # Handle the response
  print(response)
```

### 3. Translate with the dataset

Cloud Translation uses the source and target language from the dataset to decide the direction (an `en` to `es` dataset translates English to Spanish). Send the request to the same `:adaptiveMtTranslate` URL as with reference pairs. `DATASET_NAME` is `projects/PROJECT_ID/locations/LOCATION/adaptiveMtDatasets/DATASET_ID`; you can get dataset names by listing all datasets in your project.

```json
{
  "dataset": "DATASET_NAME",
  "content": ["SOURCE_TEXT"],
  "mimeType": "MIME_TYPE"
}
```

```python
def adaptive_mt_translate():
  # Create a client
  client = translate.TranslationServiceClient()
  # Initialize the request
  request = translate.AdaptiveMtTranslateRequest(
      parent="projects/PROJECT_ID/locations/LOCATION",
      dataset="projects/PROJECT_ID/locations/LOCATION/adaptiveMtDatasets/DATASET_ID",
      content=["Sample translation request"]
  )
  # Make the request
  response = client.adaptive_mt_translate(request)
  # Handle the response
  print(response)
```

## Notes

- `LOCATION` is the region where your dataset is located, such as `us-central1`. `MIME_TYPE` is optional (`text/html` or `text/plain`, default `text/plain`; see the Source inconsistency line on [adaptive-translation.md](./adaptive-translation.md)).
- Corrected from the official docs: the dataset create body had `"name": "projects/PROJECT_ID/locations/LOCATION/adaptiveMtDatasets/DATASET_ID,` without a closing quote.
- The import response (`adaptiveMtFile` with `name`, `displayName` and an unquoted `TOTAL_ENTRIES` placeholder for `entryCount`) and the other sample responses are omitted.
- The source's Python samples use `translate` without showing its import.
- To use a glossary with adaptive translations, see the glossary page (dataset section).
- The source also shows Java and Node.js samples for each step (the Node.js import and translate samples are not valid JavaScript as written: `} const [response] = ...`), and PowerShell commands.
- Source: https://docs.cloud.google.com/translate/docs/advanced/adaptive-translation (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [adaptive-translation.md](./adaptive-translation.md)
- [custom-translations.md](./custom-translations.md)
