---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/overview
---

# Managed Datasets Overview

A managed dataset provides the source data used to train AutoML and custom models on Gemini Enterprise Agent Platform. A managed dataset is required for AutoML and is optional for custom training.

## Signature / Usage

### Create a tabular dataset with the Vertex AI SDK for Python

Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/create-dataset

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

## Notes

- Where the source sends you to create a managed dataset: for AutoML image models, image classification (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/classification/prepare-data) and image object detection (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/image-data/object-detection/prepare-data); for AutoML tabular models, classification and regression (prepare-data.md and create-dataset.md in this category) and forecasting (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/forecasting/prepare-data); for custom trained models the instructions are the same regardless of data type or model objective (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-managed-datasets).
- Permissions: when a dataset is created from data in a Cloud Storage bucket, Agent Platform uses a Google-managed service account known as a Service Agent to access the data. Roles required and how the Service Agent works: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/general/access-control#service-agents
- AutoML datasets can be created with the Google Cloud console or the Agent Platform API; the steps vary slightly by data type and model objective. Start by preparing the training data.
- Knowledge Catalog (a fully managed metadata management service integrated with Agent Platform) provides a central place to search for datasets across projects and regions, and to enrich them with aspects. See https://docs.cloud.google.com/dataplex/docs/enrich-entries-metadata.
- Corrected from the official docs: the Python sample starts with `def ...(` and uses `aiplatform`, `Union` and `List` without importing them, which raises `NameError`; the import lines `from google.cloud import aiplatform` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment) and `from typing import List, Union` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/compare-analyze-runs) are taken from other pages of the source.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/datasets/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/tabular-data/classification-regression/create-dataset (retrieved 2026-11-28; code samples Apache 2.0)

## Related

- [create-dataset.md](./create-dataset.md)
- [prepare-data.md](./prepare-data.md)
- [automl-training-overview.md](./automl-training-overview.md)
