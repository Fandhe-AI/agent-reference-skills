---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-training-overview
---

# AutoML Training Overview

AutoML (Automated Machine Learning) on Gemini Enterprise Agent Platform trains high-quality machine learning models with minimal effort and machine learning expertise. The workflow for training and using an AutoML model is the same regardless of data type or objective.

## Signature / Usage

### Workflow

1. Prepare your training data.
2. Create a dataset.
3. Train a model.
4. Evaluate and iterate on your model.
5. Get inferences from your model.
6. Interpret inference results.

### Train a tabular classification model (step 3, Python SDK)

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/train-model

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

## Options / Props

| Data type | Supported objectives |
|-----------|----------------------|
| Image data | Classification, object detection. |
| Tabular data | Classification/regression, forecasting. |

## Notes

- Tabular model types: binary classification models predict a binary outcome (one of two classes), for yes or no questions; generally a binary classification problem requires less data than other model types. Multi-class classification models predict one class from three or more discrete classes, for categorization. Regression models predict a continuous value. Forecasting models predict a sequence of values.
- Online inferences are synchronous requests made to a model endpoint. Batch inferences are asynchronous requests made directly to the model resource without deploying it to an endpoint; for image data, use them when no immediate response is needed and accumulated data can be processed by one request.
- Image classification returns a list of content categories for an image; image object detection returns annotations (label and bounding box) for all objects found.
- If your tabular data is stored in BigQuery ML, an AutoML tabular model can be trained directly in BigQuery ML (https://docs.cloud.google.com/bigquery/docs/reference/standard-sql/bigqueryml-syntax-create-automl); BigQuery ML is covered by the `gcp-bigquery` skill.
- Per-step image pages (prepare data, create dataset, train, evaluate, get inferences, interpret results) and the beginner's guide are on the official site: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/beginner/beginners-guide
- The source also shows example notebooks (Colab, Colab Enterprise, Workbench); they are not reproduced.
- Name change (Agent Platform name-changes table): "Vertex AI AutoML (Vision/Video/Tables)" is now "AutoML on Gemini Enterprise Agent Platform".
- Corrected from the official docs: the Python sample uses `aiplatform` without importing it, which raises `NameError`; the import line `from google.cloud import aiplatform` is taken from another page of the source (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/automl-training-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/train-model (retrieved 2026-11-28; code samples Apache 2.0)

## Related

- [datasets-overview.md](./datasets-overview.md)
- [classification-regression-overview.md](./classification-regression-overview.md)
- [train-model.md](./train-model.md)
