---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/data-classes
---

# Agent Platform SDK data classes

Classes that store and read data used to train a model. Each represents an Agent Platform managed dataset with structured data, unstructured data or Feature Store data. After you create a dataset, you use it to train your model.

## Signature / Usage

### Retrieve a dataset by resource name

Adapted (not in the official docs): `location` changed to `locations` in the resource name (the aiplatform v1 Discovery pattern is `projects/*/locations/*/datasets/*`).

```python
dataset = aiplatform.ImageDataset('projects/my-project/locations/my-region/datasets/{DATASET_ID}')
```

### Tabular dataset from a CSV file

```python
my_dataset = aiplatform.TabularDataset.create(
    display_name="my-dataset", gcs_source=['gs://path/to/my/dataset.csv'])
```

### Tabular dataset from a pandas DataFrame (staged in BigQuery)

```python
my_dataset = aiplatform.TabularDataset.create_from_dataframe(
    df_source=my_pandas_dataframe,
    staging_path=f"bq://{bq_dataset_id}.table-unique"
)
```

### Time series dataset

```python
my_dataset = aiplatform.TimeSeriesDataset.create(
    display_name="my-dataset", gcs_source=['gs://path/to/my/dataset.csv'])
```

Adapted (not in the official docs): `bq_source` is a string (`'bq://path/to/my/bigquerydataset.train'`) instead of the source's one-element list; `TimeSeriesDataset.create` takes `bq_source: Optional[str]` (see Notes).

```python
my_dataset = aiplatform.TimeSeriesDataset.create(
    display_name="my-dataset", bq_source='bq://path/to/my/bigquerydataset.train')
```

### Image dataset

Adapted (not in the official docs): `import_schema_uri` is a string (`'gs://path/to/my/schema.yaml'`) instead of the source's one-element list; `ImageDataset.create` takes `import_schema_uri: Optional[str]` (see Notes). `gcs_source` accepts a string or a list and is kept as written.

```python
my_dataset = aiplatform.ImageDataset.create(
    display_name="my-image-dataset",
    gcs_source=['gs://path/to/my/image-dataset.csv'],
    import_schema_uri='gs://path/to/my/schema.yaml'
    )
```

### Feature Store classes

```python
entity_type = aiplatform.EntityType.create(
        entity_type_id=my_entity_type_name, featurestore_name=featurestore_name
    )
```

```python
my_feature = aiplatform.Feature.create(
    feature_id='my_feature_id',
    value_type='INT64',
    entity_type_name='my_entity_type_id',
    featurestore_id='my_featurestore_id',
)
```

## Notes

- Data classes:
  - `TabularDataset`: Data: Structured; Notes: Create from a CSV file, BigQuery or a pandas `DataFrame`
  - `TimeSeriesDataset`: Data: Structured; Notes: Data at different time intervals plus at least one time-dependent variable; used for forecasting; create from CSV in Cloud Storage or a BigQuery table
  - `ImageDataset`: Data: Unstructured; Notes: Needs a CSV data source file and a YAML schema file (schema optional for a custom model), both in Cloud Storage; objectives: single-label classification, multi-label classification, object detection
  - `Featurestore`: Data: Feature Store; Notes: Top-level class of the hierarchy; `create_entity_type`; serve with `batch_serve_to_bq` (BigQuery table), `batch_serve_to_df` (pandas DataFrame), `batch_serve_to_gcs` (CSV or TFRecord)
  - `EntityType`: Data: Feature Store; Notes: Collection of semantically related features, created with `Featurestore.create_entity_type` or `EntityType.create`; `entity_type_id` is alphanumeric and unique in a featurestore
  - `Feature`: Data: Feature Store; Notes: Measurable property of an entity type; unique within an entity type; you must specify a value type (for example `BOOL_ARRAY`, `DOUBLE`, `DOUBLE_ARRAY`, `STRING`)
- Deprecated: the source links the Feature Store overview (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/featurestore/latest/overview) and does not say which Feature Store generation the `Featurestore`, `EntityType` and `Feature` classes belong to. The deprecations page states "Vertex AI Feature Store Optimized online serving is deprecated. Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the capability will be fully sunset and APIs will no longer be available." and "Vertex AI Feature Store (Legacy) is deprecated. Beginning on May 17, 2026, no new features will be added and only critical patches will be provided. On February 17, 2027, the service will be fully sunset and APIs will no longer be available." (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28). Bigtable online serving is not deprecated.
- Corrected from the official docs: the source writes `projects/my-project/location/my-region/datasets/{DATASET_ID}`.
- Omitted: the source's "two distinct steps" sample, which calls `my_dataset.import(` (`import` is a Python keyword, so it is a syntax error) on a `TextDataset` under a tabular heading.
- Left out: the source's `aiplatform.featurestore.create_entity_type(entity_type_id=my_entity_type_name, description=my_entity_type_description)` sample. The same page says to use the `Featurestore`.`create_entity_type` method (a method of a `Featurestore`, not a module function); the source's `EntityType.create` sample is kept.
- Corrected from the official docs: the source passes `bq_source=['bq://path/to/my/bigquerydataset.train']` to `TimeSeriesDataset.create` and `import_schema_uri=['gs://path/to/my/schema.yaml']` to `ImageDataset.create`. In the Vertex AI SDK for Python 2.10.0 the parameters are `bq_source: Optional[str] = None` (`datasets/time_series_dataset.py`; the value is put into the dataset metadata as `{"inputConfig": {"bigquerySource": {"uri": bq_source}}}` in `datasets/_datasources.py`) and `import_schema_uri: Optional[str] = None` (`datasets/image_dataset.py`), while `gcs_source` is `Optional[Union[str, Sequence[str]]]` (https://github.com/googleapis/python-aiplatform/tree/v2.10.0/google/cloud/aiplatform/datasets, retrieved 2026-11-28). In the `aiplatform.v1` Discovery document `GoogleCloudAiplatformV1ImportDataConfig.importSchemaUri` is a string. Other official samples pass strings: `TabularDataset.create(display_name=display_name, bq_source=bq_source)` with `bq_source: str` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/create-dataset) and `ImageDatasetCreateOp(..., import_schema_uri=aiplatform.schema.dataset.ioformat.image.single_label_classification)` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/build-pipeline).
- The source also links the Feature Store data model ("Data model and resources") and source data requirements pages.
- The generative-AI side of the SDK is covered by the `gcp-agent-platform` skill.
- The snippets are fragments as in the source: they assume `from google.cloud import aiplatform` (the import shown on the SDK introduction page, https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk) and names such as `dataset` defined elsewhere.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/data-classes (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [training-classes.md](./training-classes.md)
- [python-sdk-class-overview.md](./python-sdk-class-overview.md)
- Tabular data: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/overview
