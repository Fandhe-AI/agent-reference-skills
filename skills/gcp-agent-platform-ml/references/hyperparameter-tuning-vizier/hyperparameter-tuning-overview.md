---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview
---

# Hyperparameter tuning overview

Hyperparameter tuning runs multiple trials of your training application with values for the hyperparameters you choose, within limits you specify. Agent Platform tracks the result of each trial, adjusts later trials, and returns a summary of all trials and the most effective configuration according to the metric criteria you set. Tuning needs explicit communication between Agent Platform and your training application: the application accepts each tuned hyperparameter as a command-line argument and reports a numeric metric.

## Signature / Usage

### Hyperparameter and metric definition in a job config

```yaml
studySpec:
  metrics:
  - metricId: METRIC_ID
    goal: METRIC_GOAL
  parameters:
  - parameterId: HYPERPARAMETER_ID
    doubleValueSpec:
      minValue: DOUBLE_MIN_VALUE
      maxValue: DOUBLE_MAX_VALUE
trialJobSpec:
  workerPoolSpecs:
    - machineSpec:
        machineType: MACHINE_TYPE
      replicaCount: 1
      containerSpec:
        imageUri: CUSTOM_CONTAINER_IMAGE_URI
```

## Options / Props

### Hyperparameter data types (`ParameterSpec`)

| Type | Data type | Value ranges | Value data |
|---|---|---|---|
| `DoubleValueSpec` | `DOUBLE` | `minValue` \& `maxValue` | Floating-point values |
| `IntegerValueSpec` | `INTEGER` | `minValue` \& `maxValue` | Integer values |
| `CategoricalValueSpec` | `CATEGORICAL` | `categoricalValues` | List of category strings |
| `DiscreteValueSpec` | `DISCRETE` | `discreteValues` | List of values in ascending order |

## Notes

- Scaling (in a `ParameterSpec`, recommended for the DOUBLE and INTEGER data types): `SCALE_TYPE_UNSPECIFIED` applies no scaling; `UNIT_LINEAR_SCALE` scales the feasible space linearly 0 through 1; `UNIT_LOG_SCALE` scales it logarithmically 0 through 1; `UNIT_REVERSE_LOG_SCALE` scales it "reverse" logarithmically 0 through 1, so values close to the top of the feasible space are spread out more than points near the bottom. For both log scales the entire feasible space must be strictly positive.
- Search algorithms (in the `StudySpec`): `ALGORITHM_UNSPECIFIED` is the same as not specifying an algorithm (Agent Platform chooses the best search algorithm between Gaussian process bandits, linear combination search, or their variants); `GRID_SEARCH` is a grid search within the feasible space, useful when the number of trials is greater than the number of points in the feasible space (otherwise the default algorithm may generate duplicate suggestions), and all parameters must be of type `INTEGER`, `CATEGORICAL`, or `DISCRETE`; `RANDOM_SEARCH` is a random search within the feasible space.
- Hyperparameters are variables that govern the training process itself (for example the number of hidden layers in a DNN); model parameters (for example DNN weights) are adjusted by training. Parameters change during a job, hyperparameters are usually constant during a job.
- Metrics are the optimization targets (hyperparameter metrics) and must be numeric. For each metric you define a name and a goal (maximize or minimize). Model accuracy from an evaluation pass is a common metric.
- Report metrics with the `cloudml-hypertune` Python package (https://github.com/GoogleCloudPlatform/cloudml-hypertune). Define a command-line argument in the main training module for each tuned hyperparameter and use its value in the code; hyperparameters are identified in the job config by the same names as those arguments, and the training service passes them as command-line arguments.
- Default algorithm: if no algorithm is specified, the default Agent Platform algorithm applies Bayesian optimization. Agent Platform also optimizes across tuning jobs: when you tune similar models (changing only the objective function or adding an input column), tuning can improve over time.
- Conditional hyperparameters (`ConditionalParameterSpec`) add hyperparameters to a trial when the parent hyperparameter's value matches a condition, so the search space is a graph. Example in the source: a categorical `training_method` with `LINEAR_REGRESSION` and `DNN`; `num_hidden_layers` is added only when `training_method` is `DNN`; separate `learning_rate` conditional parameters are defined for each `training_method` so that the learning rates are not shared.
- Every tuned hyperparameter can increase the number of trials needed. Charges are based on the duration of the trials started by the tuning job; see https://cloud.google.com/products/gemini-enterprise-agent-platform/pricing.
- Tuning of generative models is in `gcp-agent-platform`.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/hyperparameter-tuning-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [using-hyperparameter-tuning.md](./using-hyperparameter-tuning.md)
- [vizier-overview.md](./vizier-overview.md)
