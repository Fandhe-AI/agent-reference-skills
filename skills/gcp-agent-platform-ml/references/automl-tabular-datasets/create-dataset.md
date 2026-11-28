---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/create-dataset
---

# Create a Tabular Dataset for Classification and Regression

Create an Agent Platform dataset from prepared tabular data (Cloud Storage CSV or BigQuery) with the Google Cloud console or the API, so you can train classification and regression models.

## Signature / Usage

### Python SDK: data in Cloud Storage

Adapted (not in the official docs): `from typing import List, Union` and `from google.cloud import aiplatform` added, because the sample uses `List`, `Union` and `aiplatform` without importing them.

```python
from typing import List, Union

from google.cloud import aiplatform


def create_and_import_dataset_tabular_gcs_sample(
    display_name: str,
    project: str,
    location: str,
    gcs_source: Union[str, List[str]],
):

    aiplatform.init(project=project, location=location)

    dataset = aiplatform.TabularDataset.create(
        display_name=display_name,
        gcs_source=gcs_source,
    )

    dataset.wait()

    print(f'\tDataset: "{dataset.display_name}"')
    print(f'\tname: "{dataset.resource_name}"')
```

### Python SDK: data in BigQuery

Adapted (not in the official docs): `from google.cloud import aiplatform` added, because the sample uses `aiplatform` without importing it.

```python
from google.cloud import aiplatform


def create_and_import_dataset_tabular_bigquery_sample(
    display_name: str,
    project: str,
    location: str,
    bq_source: str,
):

    aiplatform.init(project=project, location=location)

    dataset = aiplatform.TabularDataset.create(
        display_name=display_name,
        bq_source=bq_source,
    )

    dataset.wait()

    print(f'\tDataset: "{dataset.display_name}"')
    print(f'\tname: "{dataset.resource_name}"')
```

### REST: data in Cloud Storage

```text
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/datasets
```

Adapted (not in the official docs): the source body writes `[URI1, URI2, ...]` (unquoted placeholders and an elision, which is not valid JSON); URIs are quoted and the elision removed.

```json
{
  "display_name": "DATASET_NAME",
  "metadata_schema_uri": "METADATA_SCHEMA_URI",
  "metadata": {
    "input_config": {
      "gcs_source": {
        "uri": ["URI1", "URI2"]
      }
    }
  }
}
```

### REST: data in BigQuery

Same URL as above.

Adapted (not in the official docs): the source body is missing the closing quote after `"uri": "URI`; it is added so the JSON parses.

```json
{
  "display_name": "DATASET_NAME",
  "metadata_schema_uri": "METADATA_SCHEMA_URI",
  "metadata": {
    "input_config": {
      "bigquery_source" :{
        "uri": "URI"
      }
    }
  }
}
```

### Send the request (save the body as `request.json`)

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/datasets"
```

## Notes

- Replacements (REST): `LOCATION`, region where the dataset will be stored; it must be a region that supports dataset resources, for example `us-central1`. `PROJECT`, your project ID. `DATASET_NAME`, display name for the dataset. `METADATA_SCHEMA_URI`, the URI to the schema file for your objective: `gs://google-cloud-aiplatform/schema/dataset/metadata/tabular_1.0.0.yaml`. `URI` (Cloud Storage), paths to the Cloud Storage buckets containing the training data (there can be more than one), each of the form `gs://GCSprojectId/bucketName/fileName`. `URI` (BigQuery), path to the BigQuery table containing the training data, of the form `bq://bqprojectId.bqDatasetId.bqTableId`. `PROJECT_NUMBER`, your project's automatically generated project number (it appears in the response operation name).
- Tabular training data in Cloud Storage or BigQuery is not imported into Agent Platform (local files are imported into Cloud Storage). The data is associated with the dataset; changes to the source after creation are incorporated into models subsequently trained with that dataset. A snapshot of the dataset is taken when model training begins.
- Creating a dataset returns a long-running operation (name `projects/PROJECT_NUMBER/locations/LOCATION/datasets/DATASET_ID/operations/OPERATION_ID`); the Python `dataset.wait()` blocks until it finishes. Long-running operations: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/long-running-operations
- If the data source is in a different project, set up the permissions in https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#foreign-project.
- Console path: Datasets page, Create, Tabular tab, Regression/classification objective, choose a region. CMEK for the dataset (Advanced options) is marked Preview in the source.
- Source inconsistency: the REST and Node.js samples use `metadata_schema_uri` ending in `tabular_1.0.0.yaml`, while the Java samples use `.../tables_1.0.0.yaml`. The REST form is kept.
- Corrected from the official docs: BigQuery body `"uri": "URI` (missing closing quote) and Cloud Storage body `"uri": [URI1, URI2, ...]` (unquoted, with an elision). Also not reproduced: the PowerShell request, the truncated sample response (its JSON is missing a closing brace), and the Java and Node.js samples.
- Dataset REST reference: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.datasets/create. Cloud Storage is covered by `gcp-storage`, BigQuery by `gcp-bigquery`.
- Corrected from the official docs: both Python samples use `aiplatform`, and the Cloud Storage sample also `Union` and `List`, without importing them, which raises `NameError`; the import lines `from google.cloud import aiplatform` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment) and `from typing import List, Union` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs) are taken from other pages of the source.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/create-dataset (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [prepare-data.md](./prepare-data.md)
- [train-model.md](./train-model.md)
- [datasets-overview.md](./datasets-overview.md)
