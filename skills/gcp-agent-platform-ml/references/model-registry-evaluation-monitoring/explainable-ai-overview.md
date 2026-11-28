---
source: https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview
---

# Vertex Explainable AI overview

Vertex Explainable AI offers feature-based and example-based explanations to give better understanding of model decision making. Feature-based explanations assign feature attributions (based on Shapley values); example-based explanations return the most similar examples (nearest neighbor search).

> Caution (quoted from the source): "Vertex Explainable AI is deprecated as of March 16, 2026. Access to Vertex Explainable AI will no longer be available on or after March 16, 2027."

## Signature / Usage

The source page has no code. Feature attribution is configured when you upload or register a model in the Model Registry; the Python upload sample takes the explanation settings as `explanation_metadata` and `explanation_parameters`:

```python
from typing import Dict, Optional, Sequence

from google.cloud import aiplatform
from google.cloud.aiplatform import explain


def upload_model_sample(
    project: str,
    location: str,
    display_name: str,
    serving_container_image_uri: str,
    artifact_uri: Optional[str] = None,
    serving_container_predict_route: Optional[str] = None,
    serving_container_health_route: Optional[str] = None,
    description: Optional[str] = None,
    serving_container_command: Optional[Sequence[str]] = None,
    serving_container_args: Optional[Sequence[str]] = None,
    serving_container_environment_variables: Optional[Dict[str, str]] = None,
    serving_container_ports: Optional[Sequence[int]] = None,
    instance_schema_uri: Optional[str] = None,
    parameters_schema_uri: Optional[str] = None,
    prediction_schema_uri: Optional[str] = None,
    explanation_metadata: Optional[explain.ExplanationMetadata] = None,
    explanation_parameters: Optional[explain.ExplanationParameters] = None,
    sync: bool = True,
):

    aiplatform.init(project=project, location=location)

    model = aiplatform.Model.upload(
        display_name=display_name,
        artifact_uri=artifact_uri,
        serving_container_image_uri=serving_container_image_uri,
        serving_container_predict_route=serving_container_predict_route,
        serving_container_health_route=serving_container_health_route,
        instance_schema_uri=instance_schema_uri,
        parameters_schema_uri=parameters_schema_uri,
        prediction_schema_uri=prediction_schema_uri,
        description=description,
        serving_container_command=serving_container_command,
        serving_container_args=serving_container_args,
        serving_container_environment_variables=serving_container_environment_variables,
        serving_container_ports=serving_container_ports,
        explanation_metadata=explanation_metadata,
        explanation_parameters=explanation_parameters,
        sync=sync,
    )

    model.wait()

    print(model.display_name)
    print(model.resource_name)
    return model
```

## Options / Props

### Feature attribution methods

| Method | Basic explanation | Recommended model types | Example use cases | Compatible `Model` resources |
|--------|-------------------|-------------------------|-------------------|------------------------------|
| Sampled Shapley | Assigns credit for the outcome to each feature, considering different permutations of the features; sampling approximation of exact Shapley values | Non-differentiable models, such as ensembles of trees and neural networks | Classification and regression on tabular data | Any custom-trained model (running in any inference container); AutoML tabular models |
| Integrated gradients | Gradients-based method with the same axiomatic properties as the Shapley value | Differentiable models, such as neural networks; especially models with large feature spaces and low-contrast images such as X-rays | Classification and regression on tabular data; classification on image data | Custom-trained TensorFlow models that use a TensorFlow prebuilt container; AutoML image models |
| XRAI (eXplanation with Ranked Area Integrals) | Based on integrated gradients; assesses overlapping regions to create a saliency map of regions rather than pixels | Models that accept image inputs; especially natural images | Classification on image data | Custom-trained TensorFlow models that use a TensorFlow prebuilt container; AutoML image models |

## Notes

- Example-based explanations use nearest neighbor search to return examples (typically from the training set) most similar to the input. Use cases: improve your data or model (retrieve similar training examples to understand why the model made mistakes), interpret novel data (classify novel inputs by the most frequently occurring label of their nearest neighbors in a labeled nearest neighbor dataset), detect anomalies (an instance far away from all of the data in the training set is likely an outlier), and active learning (identify instances that might benefit from human labeling).
- Example-based supported models: any TensorFlow model that can provide an embedding (latent representation) for inputs. Tree-based models, such as decision trees, are not supported; models from other frameworks, such as PyTorch or XGBoost, are not supported yet.
- Feature-based supported models: all types of models (AutoML and custom-trained), frameworks (TensorFlow, scikit, XGBoost), BigQuery ML models, and modalities (images, text, tabular). Configure feature attribution when you upload or register the model to the Model Registry. Feature attribution is integrated into the Google Cloud console for AutoML image models (classification models only) and AutoML tabular models (classification and regression models only).
- References: sampled Shapley, integrated gradients and XRAI are based on "Bounding the Estimation Error of Sampling-based Shapley Value Approximation" (https://arxiv.org/abs/1306.4265), "Axiomatic Attribution for Deep Networks" (https://arxiv.org/abs/1703.01365) and "XRAI: Better Attributions Through Regions" (https://arxiv.org/abs/1906.02825).
- Deprecated (deprecations page): "Vertex Explainable AI is deprecated. Beginning on March 16, 2026, no new features will be added. On March 16, 2027, the capability will be fully sunset and APIs will no longer be available." (https://docs.cloud.google.com/vertex-ai/docs/deprecations, retrieved 2026-11-28).
- Integrated gradients does not work for non-differentiable models (for example operations that decode or round in a TensorFlow graph); use sampled Shapley, which also works on differentiable models but is more computationally expensive. This applies to custom-trained TensorFlow models served with a TensorFlow prebuilt container.
- AutoML tabular models use sampled Shapley for feature importance. For AutoML types not integrated in the Console, export the model artifacts and configure feature attribution when you upload them to the Model Registry.
- Conceptual limitations: attributions are specific to individual inferences (use model feature importance, or aggregate attributions over a dataset, for generalizable insight); they do not always show whether an issue comes from the model or the data; they are subject to similar adversarial attacks as inferences in complex models.
- Snippet taken from https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/model-registry/import-model (the Python upload sample; its `explanation_metadata` and `explanation_parameters` arguments carry the feature attribution settings).
- The source also lists notebooks, educational resources, and links to the configuring pages for feature-based and example-based explanations; they are not reproduced.
- The page uses the names "Vertex Explainable AI" and "Vertex AI Model Registry"; the Agent Platform name for the Model Registry is "Model Registry on Gemini Enterprise Agent Platform".
- Source: https://docs.cloud.google.com/vertex-ai/docs/explainable-ai/overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [import-model.md](./import-model.md)
- [model-monitoring-overview.md](./model-monitoring-overview.md)
- [evaluation-introduction.md](./evaluation-introduction.md)
