---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/vizier/overview
---

# Vizier overview

Agent Platform Vizier is a black-box optimization service for any system with configurable parameters where evaluating a parameter setting is expensive. It suggests input values for each trial but does not run trials for you. It optimizes ML hyperparameters and also other evaluable systems (for example UI layouts, buffer sizes and thread counts, recipe ingredients).

## Signature / Usage

### Study configuration shape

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

## Notes

- Study configuration: the definition of the optimization problem, including the result you would like to optimize and the hyperparameters or parameters that affect it.
- Study: the implementation of a study configuration; it uses the study configuration goals (metrics) and input values (hyperparameters or parameters) to conduct experiments called trials. A study continues until it reaches a set limit of trials, or you interrupt it.
- Trial: a specific set of input values that produce a measured outcome relative to your goals. A trial continues until you indicate that it is either finished or infeasible.
- Measurement: the measured outcome of a trial. Each measurement can contain one or more metrics, and each trial can contain one or more measurements taken over a period of time; you can add a new measurement at any point before the trial is completed.
- Search algorithms: `ALGORITHM_UNSPECIFIED` is the same as not specifying an algorithm (Agent Platform chooses the best search algorithm between Gaussian process bandits, linear combination search, or their variants); `GRID_SEARCH` is a grid search within the feasible space, useful when the number of trials is greater than the number of points in the feasible space (otherwise the default algorithm can generate duplicate suggestions), and all parameters must be of type `INTEGER`, `CATEGORICAL`, or `DISCRETE`; `RANDOM_SEARCH` is a random search within the feasible space.
- The default algorithm (when none is specified) applies Bayesian optimization.
- Vizier is an independent service usable for ML and non-ML use cases, with training jobs or with other systems (even multi cloud). Hyperparameter tuning for custom training is a built-in feature that uses Vizier for training jobs.
- The source does not show Vizier study API code (the study configuration reference is https://docs.cloud.google.com/gemini-enterprise-agent-platform/reference/rest/v1/projects.locations.studies). The page links to "Random Hypervolume Scalarizations for Provable Multi-Objective Black Box Optimization" (https://arxiv.org/abs/2006.04655) for multi-objective tuning.
- Vizier is not in the Agent Platform name-changes table; the name is kept as the source writes it.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/training/using-hyperparameter-tuning (a hyperparameter tuning job configuration; built-in hyperparameter tuning uses Vizier, and in the aiplatform v1 Discovery document its `studySpec` has the same type, `StudySpec`, as the `studySpec` of a Vizier `Study`)
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/vizier/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [hyperparameter-tuning-overview.md](./hyperparameter-tuning-overview.md)
- [using-hyperparameter-tuning.md](./using-hyperparameter-tuning.md)
