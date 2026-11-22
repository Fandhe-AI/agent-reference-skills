---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval
---

# Define evaluation metrics

After creating an evaluation dataset, define the metrics that measure model performance. The Gen AI evaluation service uses a test-driven framework with adaptive rubrics (recommended, start with `GENERAL_QUALITY`), static rubrics, computation-based metrics, and custom function metrics (local or remote).

## Signature / Usage

### General quality metric (adaptive rubrics)

The snippets on this page assume `client` (a `vertexai.Client`, created as in [evaluation-genai-sdk.md](./evaluation-genai-sdk.md)) and `eval_dataset`, an evaluation dataset (see [evaluation-dataset.md](./evaluation-dataset.md)); the official guide does not define them on this page.

```python
from vertexai import types

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.RubricMetric.GENERAL_QUALITY,
    ],
)
```

Generate rubrics separately to review or re-use them across models and agents:

`eval_dataset_df` is a pandas DataFrame of prompts; the official guide does not define it on this page.

Adapted (not in the official docs): `generate_rubrics()` adds rubrics but no responses, so the example runs `client.evals.run_inference(model="gemini-2.5-flash", src=data_with_rubrics)` and passes its result to `evaluate()`, as in [run-evaluation.md](./run-evaluation.md#review-or-re-use-generated-rubrics) (Notes).

```python
from vertexai import types

# Use GENERAL_QUALITY recipe to generate rubrics, and store them
# as a rubric group named "general_quality_rubrics".
data_with_rubrics = client.evals.generate_rubrics(
    src=eval_dataset_df,
    rubric_group_name="general_quality_rubrics",
    predefined_spec_name=types.RubricMetric.GENERAL_QUALITY,
)

eval_dataset = client.evals.run_inference(
    model="gemini-2.5-flash",
    src=data_with_rubrics,
)

# Specify the group of rubrics to use for the evaluation.
eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[types.RubricMetric.GENERAL_QUALITY(
      rubric_group_name="general_quality_rubrics",
    )],
)
```

Guide `GENERAL_QUALITY` with natural language guidelines:

```python
from vertexai import types

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.RubricMetric.GENERAL_QUALITY(
            metric_spec_parameters={
                "guidelines": "The response must maintain a professional tone and must not provide financial advice."
            }
        )
    ],
)
```

### Targeted adaptive rubrics

```python
from vertexai import types

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.RubricMetric.TEXT_QUALITY,
        types.RubricMetric.INSTRUCTION_FOLLOWING,
    ],
)
```

### Static rubrics

`GROUNDING` needs a `context` column with the grounding text (its input is "`prompt` - `response` - `context`", see rubric-metric-details.md), so add it to the dataset before you run this example (not in the official docs).

```python
from vertexai import types

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.RubricMetric.SAFETY,
        types.RubricMetric.GROUNDING,
        types.RubricMetric.FLUENCY,
    ],
)
```

Custom static rubric:

```python
# Define a custom metric to evaluate language simplicity
simplicity_metric = types.LLMMetric(
    name='language_simplicity',
    prompt_template=types.MetricPromptBuilder(
        instruction="Evaluate the story's simplicity for a 5-year-old.",
        criteria={
            "Vocabulary": "Uses simple words.",
            "Sentences": "Uses short sentences.",
        },
        rating_scores={
            "5": "Excellent: Very simple, ideal for a 5-year-old.",
            "4": "Good: Mostly simple, with minor complex parts.",
            "3": "Fair: Mix of simple and complex; may be challenging for a 5-year-old.",
            "2": "Poor: Largely too complex, with difficult words/sentences.",
            "1": "Very Poor: Very complex, unsuitable for a 5-year-old."
        }
    )
)

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        simplicity_metric
    ],
)
```

### Computation-based metrics

`bleu`, `rouge_l` and `exact_match` compare the response with a reference answer, so the dataset needs a `reference` column (not in the official docs for this page; see [evaluation-dataset.md](./evaluation-dataset.md#required-data-by-goal)).

```python
from vertexai import types

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.Metric(name='bleu'),
        types.Metric(name='rouge_l'),
        types.Metric(name='exact_match')
    ],
)
```

### Custom function metric (runs locally per dataset row)

```python
# Define a custom function to check for the presence of a keyword
def contains_keyword(instance: dict) -> dict:
    keyword = "magic"
    response_text = instance.get("response", "")
    score = 1.0 if keyword in response_text.lower() else 0.0
    return {"score": score}

keyword_metric = types.Metric(
    name="keyword_check",
    custom_function=contains_keyword
)

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[keyword_metric]
)
```

### Remote custom function metric (runs in a remote sandbox per dataset row)

```python
import pandas as pd
from vertexai import types

code_snippet = """
def evaluate(instance):
    if instance['response'] == instance['reference']:
        return 1.0
    return 0.0
"""

custom_metric = types.Metric(
    name="my_custom_code_metric",
    remote_custom_function=code_snippet,
)

prompts_df = pd.DataFrame(
    {
        "prompt": ["What is 2+2?", "What is 3+3?"],
        "response": ["4", "5"],
        "reference": ["4", "6"],
    }
)

eval_dataset = types.EvaluationDataset(
    eval_dataset_df=prompts_df,
    candidate_name="test_model",
)

evaluation_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[custom_metric],
)
```

## Notes

- Adaptive rubric metrics named in the source: `GENERAL_QUALITY` ("generates a set of rubrics covering a variety of tasks such as instruction following, formatting, tone, style, depending on the input prompt"; recommended as the default); `INSTRUCTION_FOLLOWING` (how well the response adheres to the specific constraints and instructions in the prompt); `TEXT_QUALITY` (linguistic quality: fluency, coherence and grammar). Multi-turn conversation: `multi_turn_general_quality`, `multi_turn_text_quality`. Agent evaluation: `final_response_reference_free` (an agent's final answer without a reference answer), `final_response_quality` (an agent's final answer based on the agent's configuration and tool usage), `hallucination` (whether an agent's text responses are grounded based on the agent's configuration and tool usage), `tool_use_quality` (correctness of function calls made by the agent to address a user prompt).
- Static rubric metrics named in the source: `GROUNDING` (factuality and consistency against a provided source text; "crucial for RAG systems") and `SAFETY` (violations of safety policies, such as hate speech or dangerous content); metric prompt templates such as `FLUENCY` can also be used.
- Computation-based metrics (from the source; they require a ground truth in the dataset): `rouge_l`, `rouge_1` (overlap of n-grams with a reference text; commonly used for summarization), `bleu` (matching n-grams against a high-quality reference text; the standard metric for translation quality), `exact_match` (percentage of responses identical to the reference answer).
- Remote custom function `instance` fields (from the source; any fields populated in the REST v1beta1 `EvaluationInstance` of `evaluateInstances` are available as `instance[field_name]`): `prompt`, `response`, `reference` (the ground truth used to compare against the response), `rubric_groups`, `other_data` (data used to populate placeholders based on their key), `agent_eval_data` (agent configurations and traces).
- Remote custom function technical constraints (from the source): custom code executes in a sandboxed environment with no network access; the grading execution itself is limited to 1 minute; the total size of uploaded code, combined with any data loaded during execution, must not exceed 1.5 GB. Third-party packages available at execution time: `altair`, `chess`, `cv2`, `deepdiff`, `editdistance`, `jsonschema`, `matplotlib`, `mpmath`, `nltk`, `numpy`, `pandas`, `pdfminer`, `pydantic`, `rdkit`, `reportlab`, `scipy`, `seaborn`, `sklearn`, `sqlparse`, `statsmodels`, `striprtf`, `sympy`, `tabulate`.
- The remote custom function snippet must define a function named `evaluate` that takes an `instance` dictionary as an argument and returns a `float` score (source note).
- Custom function metrics are Agent Platform SDK only (overview page). The source executes the `custom_function` "for each row of your dataset"; `remote_custom_function` "executes securely in a remote sandboxed environment".
- The source recommends trying guidelines with `GENERAL_QUALITY` before customizing static rubrics.
- Static-rubric example from the source: a 1-5 text-quality scale (5 Very good ... 1 Very bad). Metric prompt templates (for example `FLUENCY`) are described on a separate page.
- The evaluation-dataset and view pages of the source use `types.PrebuiltMetric.GENERAL_QUALITY`, while this page uses `types.RubricMetric.GENERAL_QUALITY`. Both work: in google-cloud-aiplatform 2.10.0 (`vertexai/_genai/_evals_metric_loaders.py`) and google-cloud-agentplatform 2.10.0, `RubricMetric = PrebuiltMetric` is the same loader object.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/determine-eval (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source passes `data_with_rubrics` from `generate_rubrics()` straight to `evaluate()`; the example first runs `run_inference()` on it, because the rubric dataset has no responses.

## Related

- [rubric-metric-details.md](./rubric-metric-details.md)
- [evaluation-dataset.md](./evaluation-dataset.md)
- [run-evaluation.md](./run-evaluation.md)
