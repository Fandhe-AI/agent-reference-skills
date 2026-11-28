---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/introduction
---

# Model evaluation for predictive AI models

The predictive AI model evaluation service lets you evaluate model performance across specific use cases (observability into a model's performance). Review evaluation metrics after training and before deployment, compare metrics across models to decide which to deploy, and periodically evaluate a deployed model with new incoming data; if performance degrades, consider re-training (*continuous evaluation*). How you interpret the metrics depends on your business need, for example a lower tolerance for false positives than for false negatives.

## Signature / Usage

### Get a model evaluation (Vertex AI SDK for Python)

The source page has no code. The following block, from the Vertex AI SDK model classes page, gets the evaluation metrics of a model:

Adapted (not in the official docs): added `from google.cloud import aiplatform`; the source snippet uses `aiplatform` without importing it.

```python
from google.cloud import aiplatform

model = aiplatform.Model('projects/my-project/locations/us-central1/models/{model-id}')

# Return the first evaluation with no arguments. You can also specify a model
# using its model ID.
evaluation = model.get_model_evaluation()

eval_metrics = evaluation.metrics
```

### Typical workflow

1. Train a model (AutoML or custom training in Agent Platform).
2. Run a batch inference job on the model to generate inference results.
3. Prepare the *ground truth* data (the "correctly labeled" data as determined by humans, usually the test dataset used during training).
4. Run an evaluation job that evaluates the accuracy of the batch inference results compared to the ground truth data.
5. Analyze the resulting metrics.
6. Iterate: run multiple evaluation jobs and compare the results across models or model versions.

Run model evaluation by creating evaluations through Model Registry in the Google Cloud console, or as a pipeline component with Agent Platform Pipelines (the model evaluation component by itself, or with other components such as the batch inference component).

## Notes

- Requirements: a trained model, a batch inference output, and a ground truth dataset.
- Supported model types: image classification, tabular classification, tabular regression, forecasting. For each type, schema files can be viewed and downloaded from `gs://google-cloud-aiplatform/schema/modelevaluation/`.
- Image classification metrics:
  - AuPRC: the area under the precision-recall (PR) curve, also referred to as average precision; ranges from zero to one, higher is better.
  - Log loss: the cross-entropy between the model inferences and the target values; ranges from zero to infinity, lower is better.
  - Confidence threshold: a model returns inferences at this value or higher; a higher threshold increases precision but lowers recall. Agent Platform returns confidence metrics at different threshold values.
  - Recall: the fraction of examples whose ground truth is this class that the model correctly predicted as this class, TP / (TP + FN) (true positive rate). Precision: the fraction of classification inferences produced by the model that were correct.
  - Confusion matrix: how often a model correctly predicted a result and, for incorrect results, what it predicted instead.
- Tabular classification metrics: AuPRC, AuROC (area under the receiver operating characteristic curve; zero to one, higher is better), log loss, confidence threshold, recall, precision and confusion matrix as above, and:
  - Recall at 1 / Precision at 1: recall / precision when only considering the label that has the highest inference score and not below the confidence threshold for each example.
  - F1 score: the harmonic mean of precision and recall, useful for a balance between precision and recall with an uneven class distribution. F1 score at 1: the harmonic mean of recall at 1 and precision at 1.
  - True negative / true positive / false negative / false positive count: the number of times a model correctly (true) or mistakenly (false) predicted a negative or positive class.
  - False positive rate: the fraction of actual negative examples that the model incorrectly predicted as positive, FP / (FP + TN). False positive rate at 1: the false positive rate when only considering the label that has the highest inference score and not below the confidence threshold for each example.
  - Model feature attributions: how much each feature impacts a model, as a percentage per feature (the higher the percentage, the more impact on model training).
- Tabular regression metrics:
  - MAE: the average absolute difference between the target and predicted values; zero to infinity, lower is better.
  - RMSE: the square root of the average squared difference between the target and predicted values; more sensitive to outliers than MAE.
  - RMSLE: like RMSE but uses the natural logarithm of the predicted and actual values plus 1; penalizes under-inference more heavily than over-inference.
  - r^2 (`rSquared`): the square of the Pearson correlation coefficient between the labels and predicted values; zero to one, higher means a closer fit to the regression line. It is not the general coefficient of determination 1 - SSE/SST (see Notes).
  - MAPE: the average absolute percentage difference between the labels and the predicted values; zero to infinity, lower is better. "MAPE is not shown if the target column contains any 0 values. In this case, MAPE is undefined."
  - Model feature attributions, as for tabular classification.
- Forecasting metrics: MAE, RMSE, RMSLE, r^2 (the same Pearson-based `rSquared`, not 1 - SSE/SST) and MAPE as for regression, and:
  - WAPE: the overall difference between the predicted and the observed values over the observed values.
  - RMSPE: RMSE as a percentage of the actual values; lower is better.
  - Quantile: the probability that an observed value will be below the predicted value (at the 0.5 quantile, observed values are expected to be lower than predicted 50% of the time). Observed quantile: the percentage of true values that were less than the predicted value for a given quantile.
  - Scaled pinball loss: the scaled pinball loss at a particular quantile; lower is better.
- Corrected from the official docs: the source defines "**False positive rate**: The fraction of incorrectly predicted results out of all predicted results." That denominator (all predictions) describes the misclassification rate. The false positive rate is "the proportion of all actual negatives that were classified incorrectly as positives", FP / (FP + TN) (Google Machine Learning Crash Course, https://developers.google.com/machine-learning/crash-course/classification/accuracy-precision-recall, retrieved 2026-11-28). False positive rate at 1 uses the same denominator.
- r^2 is Pearson-based: the evaluation schemas define `rSquared` as "Coefficient of determination as Pearson correlation coefficient. Undefined when ground truth or predictions are constant or near constant." (https://storage.googleapis.com/google-cloud-aiplatform/schema/modelevaluation/regression_metrics_1.0.0.yaml and https://storage.googleapis.com/google-cloud-aiplatform/schema/modelevaluation/forecasting_metrics_1.0.0.yaml, retrieved 2026-11-28), and the source describes it as the square of the Pearson correlation coefficient. It therefore ranges from 0 to 1 and differs from the general coefficient of determination 1 - SSE/SST, which can be negative: for labels [1, 2, 3] and predictions [2, 3, 4], the squared Pearson correlation is 1 while 1 - SSE/SST is 1 - 3/2 = -0.5. A systematically shifted prediction can thus have r^2 = 1; check MAE or RMSE as well.
- Corrected from the official docs: the source defines "**Recall** : The fraction of inferences with this class that the model correctly predicted. Also called *true positive rate*." Recall (the true positive rate) is "the proportion of all actual positives that were classified correctly as positives", TP / (TP + FN) (same Machine Learning Crash Course page), so the denominator is the examples whose ground truth is the class, not the inferences of that class.
- "The model evaluation service described on this page is separate from the evaluation metrics that are automatically generated during the AutoML training".
- Corrected from the official docs: the model classes snippet (`model = aiplatform.Model('projects/my-project/locations/us-central1/models/{model-id}')`) had no import; `from google.cloud import aiplatform` was added.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/model-classes
- Distance line: this page covers predictive AI (ML) models. The generative AI evaluation service (https://docs.cloud.google.com/vertex-ai/generative-ai/docs/models/evaluation-overview) belongs to `gcp-agent-platform`.
- The source also links notebook tutorials (AutoML tabular and custom tabular batch prediction evaluation, importing a custom model evaluation to Model Registry); they are not reproduced.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/evaluation/introduction (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [versioning.md](./versioning.md)
- [model-monitoring-overview.md](./model-monitoring-overview.md)
