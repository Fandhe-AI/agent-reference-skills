---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/overview
---

# Tabular Classification and Regression Overview

Binary classification, multi-class classification and regression models on Agent Platform follow a six-step workflow from data preparation to inferences.

## Signature / Usage

### Create a tabular dataset from BigQuery (step 2, Python SDK)

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/create-dataset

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

## Options / Props

### Workflow

| Steps | Description |
|---|---|
| 1. Prepare training data | Prepare your training data for model training. |
| 2. Create a dataset | Create a new dataset and associate your prepared training data with it. |
| 3. Train a model | Train a classification or regression model in Gemini Enterprise Agent Platform using your dataset. |
| 4. Evaluate your model | Evaluate your newly trained model for inference accuracy. |
| 5. View model architecture | View the hyperparameter logs of the tuning trials and the hyperparameter logs of the final model. |
| 6. Get inferences from your model | To get real-time inferences, deploy your model and get online inferences. If you don't need real-time inferences, make batch inference requests directly to your model. |

## Notes

- Model types: binary classification models predict a binary outcome (one of two classes), for yes or no questions; generally a binary classification problem requires less data than other model types. Multi-class classification models predict one class from three or more discrete classes, for categorization. Regression models predict a continuous value.
- Step pages: steps 1 to 3 are prepare-data.md, create-dataset.md and train-model.md in this category; evaluate (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/evaluate-model), model architecture (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/logging), online inferences (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-online-predictions) and batch inferences (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/get-batch-predictions).
- The source also links example notebooks for AutoML tabular classification and for regression with BigQuery (online and batch); they are not reproduced.
- Corrected from the official docs: the Python sample uses `aiplatform` without importing it, which raises `NameError`; the import line `from google.cloud import aiplatform` is taken from another page of the source (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/create-dataset (retrieved 2026-11-28; code samples Apache 2.0)

## Related

- [prepare-data.md](./prepare-data.md)
- [create-dataset.md](./create-dataset.md)
- [train-model.md](./train-model.md)
- [automl-training-overview.md](./automl-training-overview.md)
