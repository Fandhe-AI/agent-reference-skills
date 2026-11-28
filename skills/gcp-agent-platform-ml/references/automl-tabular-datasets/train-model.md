---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/train-model
---

# Train a Tabular Classification or Regression Model

Train an AutoML classification or regression model from a tabular dataset with the Google Cloud console or the Agent Platform API. Prepare the training data and create the dataset first.

## Signature / Usage

### Python SDK: classification

Adapted (not in the official docs): `from google.cloud import aiplatform` added, because the sample uses `aiplatform` without importing it.

```python
from google.cloud import aiplatform


def create_training_pipeline_tabular_classification_sample(
    project: str,
    display_name: str,
    dataset_id: str,
    location: str = "us-central1",
    model_display_name: str = None,
    target_column: str = "target_column",
    training_fraction_split: float = 0.8,
    validation_fraction_split: float = 0.1,
    test_fraction_split: float = 0.1,
    budget_milli_node_hours: int = 8000,
    disable_early_stopping: bool = False,
    sync: bool = True,
):
    aiplatform.init(project=project, location=location)

    tabular_classification_job = aiplatform.AutoMLTabularTrainingJob(
        display_name=display_name, optimization_prediction_type="classification"
    )

    my_tabular_dataset = aiplatform.TabularDataset(dataset_name=dataset_id)

    model = tabular_classification_job.run(
        dataset=my_tabular_dataset,
        target_column=target_column,
        training_fraction_split=training_fraction_split,
        validation_fraction_split=validation_fraction_split,
        test_fraction_split=test_fraction_split,
        budget_milli_node_hours=budget_milli_node_hours,
        model_display_name=model_display_name,
        disable_early_stopping=disable_early_stopping,
        sync=sync,
    )

    model.wait()

    print(model.display_name)
    print(model.resource_name)
    print(model.uri)
    return model
```

### REST: trainingPipelines.create (classification)

```text
POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/trainingPipelines
```

Request JSON body (`TRAINING_BUDGET` is a number, so the body is shown as text with that placeholder unquoted):

Adapted (not in the official docs): the source body leaves the `transformations` array unclosed (`...` elision, no `]`) and has a trailing comma after `"datasetId"`; the elision is removed after the source's two transformation elements, the array is closed and the comma removed.

```text
{
    "displayName": "TRAININGPIPELINE_DISPLAY_NAME",
    "trainingTaskDefinition": "gs://google-cloud-aiplatform/schema/trainingjob/definition/automl_tabular_1.0.0.yaml",
    "trainingTaskInputs": {
        "targetColumn": "TARGET_COLUMN",
        "weightColumn": "WEIGHT_COLUMN",
        "predictionType": "classification",
        "trainBudgetMilliNodeHours": TRAINING_BUDGET,
        "optimizationObjective": "OPTIMIZATION_OBJECTIVE",
        "transformations": [
            {"TRANSFORMATION_TYPE_1":  {"column_name" : "COLUMN_NAME_1"} },
            {"TRANSFORMATION_TYPE_2":  {"column_name" : "COLUMN_NAME_2"} }
        ]
    },
    "modelToUpload": {"displayName": "MODEL_DISPLAY_NAME"},
    "inputDataConfig": {
      "datasetId": "DATASET_ID"
    }
}
```

Save the body as `request.json`, then:

```bash
curl -X POST \
     -H "Authorization: Bearer $(gcloud auth print-access-token)" \
     -H "Content-Type: application/json; charset=utf-8" \
     -d @request.json \
     "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT/locations/LOCATION/trainingPipelines"
```

### Control the data split (REST, inside `inputDataConfig`)

```text
"fractionSplit": {
"trainingFraction": TRAINING_FRACTION,
"validationFraction": VALIDATION_FRACTION,
"testFraction": TEST_FRACTION
},
```

```text
"timestampSplit": {
  "trainingFraction": TRAINING_FRACTION,
  "validationFraction": VALIDATION_FRACTION,
  "testFraction": TEST_FRACTION,
  "key": TIME_COLUMN
}
```

```text
"predefinedSplit": {
  "key": DATA_SPLIT_COLUMN
},
```

## Options / Props

### Classification optimization objectives

| Optimization objective | API value | Use this objective if you want to... |
|---|---|---|
| AUC ROC | `maximize-au-roc` | Maximize the area under the receiver operating characteristic (ROC) curve. Distinguishes between classes. Default value for binary classification. |
| Log loss | `minimize-log-loss` | Keep inferences probabilities as accurate as possible. Only supported objective for multi-class classification. |
| AUC PR | `maximize-au-prc` | Maximize the area under the precision-recall curve. Optimizes results for inferences for the less common class. |
| Precision at Recall | `maximize-precision-at-recall` | Optimize precision at a specific recall value. |
| Recall at Precision | `maximize-recall-at-precision` | Optimize recall at a specific precision value. |

### Regression optimization objectives

| Optimization objective | API value | Use this objective if you want to... |
|---|---|---|
| RMSE | `minimize-rmse` | Minimize root-mean-squared error (RMSE). Captures more extreme values accurately. Default value. |
| MAE | `minimize-mae` | Minimize mean-absolute error (MAE). Views extreme values as outliers with less impact on model. |
| RMSLE | `minimize-rmsle` | Minimize root-mean-squared log error (RMSLE). Penalizes error on relative size rather than absolute value. Useful when both predicted and actual values can be quite large. |

### Suggested training time (console)

| Rows | Suggested training time |
|---|---|
| Less than 100,000 | 1-3 hours |
| 100,000 - 1,000,000 | 1-6 hours |
| 1,000,000 - 10,000,000 | 1-12 hours |
| More than 10,000,000 | 3 - 24 hours |

## Notes

- Replacements (REST): `LOCATION`, your region; `PROJECT`, your project ID; `TRAININGPIPELINE_DISPLAY_NAME`, display name for the training pipeline; `TARGET_COLUMN`, the column (value) you want the model to predict; `WEIGHT_COLUMN` (optional), the weight column; `TRAINING_BUDGET`, the maximum amount of time you want the model to train, in milli node hours (1,000 milli node hours equals one node hour); `OPTIMIZATION_OBJECTIVE`, required only if you do not want the default optimization objective for your prediction type; `TRANSFORMATION_TYPE`, provided for each column used to train the model; `COLUMN_NAME`, the name of the column with the specified transformation type (every column used to train the model must be specified); `MODEL_DISPLAY_NAME`, display name for the newly trained model; `DATASET_ID`, ID of the training dataset.
- Data split (a `Split` object inside `inputDataConfig`): `FractionSplit` (`trainingFraction`, `validationFraction`, `testFraction`); `PredefinedSplit` (`key`, `DATA_SPLIT_COLUMN`, the column containing the data split values `TRAIN`, `VALIDATION`, `TEST`); `TimestampSplit` (`trainingFraction`, `validationFraction`, `testFraction`, defaults 0.80 / 0.10 / 0.10, and `key`, `TIME_COLUMN`, the column containing the timestamps). If you specify any of the fractions, specify all; the fractions must add up to 1.0. The split fragments above are shown as text because the numeric placeholders are unquoted and they are fragments of a body.
- Regression: the same REST body with `"predictionType": "regression"`; in Python use `optimization_prediction_type="regression"` (the source regression sample defaults `model_display_name` to `"my_model"`).
- Training can take many hours; actual time can exceed the maximum you set because other operations are involved. The console emails you when training completes. A large number of columns also increases the training time required.
- Tabular training data in Cloud Storage or BigQuery is not imported; a snapshot of the dataset is taken when model training begins.
- Console path: open the dataset, Train new model, Other, choose `AutoML`, set display name, target column, optional BigQuery export of the test dataset, data split (Random default 80% / 10% / 10%, Manual, Chronological), column exclusions and transformations, weight column / optimization objective under Advanced options, then compute budget. Training cost: https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing#tabular-data
- Source inconsistency: the REST body uses `trainingTaskDefinition` `automl_tabular_1.0.0.yaml`, while the Java and Node.js samples use `automl_tables_1.0.0.yaml`. The REST form is kept.
- Corrected from the official docs: the REST body's `transformations` list was `{"TRANSFORMATION_TYPE_2":  {"column_name" : "COLUMN_NAME_2"} },` followed by `...` with no closing `]`, and `"datasetId": "DATASET_ID",` had a trailing comma; list one element per column used for training. Not reproduced: PowerShell, the sample response, and the Java and Node.js samples.
- Reference: https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.trainingPipelines/create (REST of `aiplatform` is in `gcp-agent-platform`). Evaluate and export: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/evaluate-model and https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/export/export-model-tabular
- Corrected from the official docs: the Python sample uses `aiplatform` without importing it, which raises `NameError`; the import line `from google.cloud import aiplatform` is taken from another page of the source (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/train-model (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-dataset.md](./create-dataset.md)
- [prepare-data.md](./prepare-data.md)
- [classification-regression-overview.md](./classification-regression-overview.md)
