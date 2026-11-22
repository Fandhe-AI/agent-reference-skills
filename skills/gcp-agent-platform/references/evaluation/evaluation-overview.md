---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview
---

# Gen AI evaluation service overview

The Gen AI evaluation service provides tools for objective, data-driven assessment of generative AI models. It supports model migrations, prompt editing and fine-tuning. Its defining feature is adaptive rubrics: a set of tailored pass or fail tests generated for each individual prompt. This page covers evaluation of generative AI models; agent evaluation and predictive AI model evaluation have separate pages.

## Signature / Usage

### Quick evaluation with the GenAI Client in Agent Platform SDK

Adapted (not in the official docs): `PROJECT_ID` and `LOCATION` (undefined in the source) are written as the string placeholders `"PROJECT_ID"` and `"LOCATION"`; replace them with your project ID and region (Notes).

```python
from vertexai import Client
from vertexai import types
import pandas as pd

client = Client(project="PROJECT_ID", location="LOCATION")

# Create an evaluation dataset
prompts_df = pd.DataFrame({
    "prompt": [
        "Write a simple story about a dinosaur",
        "Generate a poem about Agent Platform",
    ],
})

# Get responses from one or multiple models
eval_dataset = client.evals.run_inference(model="gemini-2.5-flash", src=prompts_df)

# Define the evaluation metrics and run the evaluation job
eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[types.RubricMetric.GENERAL_QUALITY]
)

# View the evaluation results
eval_result.show()
```

### Evaluation workflow

1. Create an evaluation dataset (include reference answers if you plan to use computation-based metrics).
2. Define evaluation metrics.
3. Generate model responses. The Agent Platform SDK supports any model callable through `LiteLLM`; the console supports Gemini models.
4. Run the evaluation job.
5. Interpret the results (aggregated scores and individual responses).

### Adaptive rubrics: two-step process per prompt

1. Rubric generation: the service analyzes the prompt and generates verifiable tests that a good response should meet.
2. Rubric validation: the service assesses the response against each rubric with a `Pass` or `Fail` verdict and a rationale.

The result is an aggregated pass rate plus a breakdown per rubric. Example from the source: three rubrics (summary of the article, exactly four sentences, optimistic tone); a response passing two of three has a pass rate of 66.7%.

## Notes

- Evaluation methods (from the source): adaptive rubrics (recommended; a unique set of pass or fail rubrics for each individual prompt); static rubrics (a fixed set of scoring criteria across all prompts; a single numerical score such as 1-5 per prompt); computation-based metrics (deterministic algorithms like `ROUGE` or `BLEU` when a ground truth is available; a numerical score such as 0.0-1.0 per prompt); custom function metrics (Agent Platform SDK only; your own metric through a Python function).
- Evaluation dataset sources (from the source): upload a file containing complete prompt instances, or a prompt template with a file of variable values; sample directly from production logs; use synthetic data generation for a large number of consistent examples for any prompt template.
- Supported interfaces (from the source): the Google Cloud console (guided, end-to-end workflow with datasets, evaluations and interactive reports) and the Python SDK (side-by-side model comparisons in Colab or Jupyter).
- SDK interfaces (from the source): "GenAI Client in Agent Platform SDK (Recommended) (Preview)", written as `from vertexai import client`, which "supports all evaluation methods"; and "Evaluation module in Agent Platform SDK (GA)", `from vertexai.evaluation import EvalTask`, "maintained for backward compatibility with existing workflows but no longer under active development". In google-cloud-aiplatform 2.10.0 the client class is `vertexai.Client` (capital C, as in the sample above); `vertexai` has no lowercase `client` attribute.
- Supported regions (from the source): Iowa (`us-central1`), South Carolina (`us-east1`), Northern Virginia (`us-east4`), Columbus, Ohio (`us-east5`), Dallas, Texas (`us-south1`), Oregon (`us-west1`), Las Vegas, Nevada (`us-west4`), Warsaw, Poland (`europe-central2`), Finland (`europe-north1`), Madrid, Spain (`europe-southwest1`), Belgium (`europe-west1`), Netherlands (`europe-west4`), Milan, Italy (`europe-west8`), Paris, France (`europe-west9`), Global (`global`).
- Adapted from the official docs: the source's sample passes `project=PROJECT_ID, location=LOCATION` without defining them (a `NameError`); the example uses the string placeholders `"PROJECT_ID"` and `"LOCATION"`.
- The source also shows Colab notebook links, a notebook table (quick start, third-party models, model migration, Gecko text-to-image and text-to-video) and a Console path.
- Use cases named in the source: model migrations, finding the best model (head-to-head with third-party models), prompt improvement, model fine-tuning, agent evaluation.
- Naming: the Python module is still `vertexai` (Vertex AI SDK name); the product is Gemini Enterprise Agent Platform.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-overview (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [determine-eval.md](./determine-eval.md)
- [evaluation-dataset.md](./evaluation-dataset.md)
- [run-evaluation.md](./run-evaluation.md)
- [evaluation-genai-sdk.md](./evaluation-genai-sdk.md)
- [agent-evaluation.md](./agent-evaluation.md)
