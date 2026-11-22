---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation
---

# Run an evaluation

Run evaluations for generative language models and applications with the Gen AI evaluation service using a client-based process: `run_inference()` generates responses, then `evaluate()` computes metrics. Includes multi-candidate comparison, pre-generating rubrics, asynchronous `batch_evaluate()` and third-party models through `litellm`.

## Signature / Usage

### Install and authenticate

Adapted (not in the official docs): the brackets are a shell glob pattern (the magic passes the line to a shell), so the requirement is quoted.

```text
!pip install -q "google-cloud-aiplatform[evaluation]"
```

Local development uses Application Default Credentials (ADC):

```bash
gcloud init
```

```bash
gcloud auth application-default login
```

In Colaboratory:

```python
from google.colab import auth
auth.authenticate_user()
```

### Run inference and evaluate

`bleu` and `rouge_1` compare the response with a reference answer, so the input JSONL must also have a `reference` field for them (not in the official docs for this page; see the input formats in [evaluation-dataset.md](./evaluation-dataset.md#required-data-by-goal)).

The snippets from here on assume `client` (a `vertexai.Client`, created as in [evaluation-genai-sdk.md](./evaluation-genai-sdk.md)) and `types` (`from vertexai import types`); the official guide does not define them on this page.

```python
eval_dataset = client.evals.run_inference(
    model="gemini-2.5-flash",
src="gs://vertex-evaluation-llm-dataset-us-central1/genai_eval_sdk/test_prompts.jsonl",
)
eval_dataset.show()

eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.RubricMetric.TEXT_QUALITY,
        types.RubricMetric.QUESTION_ANSWERING_QUALITY,
        types.Metric(name='bleu'),
        types.Metric(name='rouge_1'),
    ]
)
eval_result.show()
```

### Compare multiple candidates

Generate a response for each candidate and pass them as a list to `evaluate()`:

`prompts_df` is a pandas DataFrame of prompts (a `prompt` column, see [evaluation-dataset.md](./evaluation-dataset.md)); the official guide does not define it on this page.

Adapted (not in the official docs): the first candidate's model ID `gemini-2.0-flash` is replaced with `gemini-3.5-flash`, because the Agent Platform model versions page lists `gemini-2.0-flash` under "Retired models" with retirement date June 1, 2026.

```python
inference_result_1 = client.evals.run_inference(
    model="gemini-3.5-flash",
    src=prompts_df,
)
inference_result_2 = client.evals.run_inference(
    model="gemini-2.5-flash",
    src=prompts_df,
)

# Compare the responses against each other
comparison_result = client.evals.evaluate(
    dataset=[inference_result_1, inference_result_2],
    metrics=[
        types.RubricMetric.TEXT_QUALITY,
        types.RubricMetric.INSTRUCTION_FOLLOWING,
    ]
)

comparison_result.show()
```

### Review or re-use generated rubrics

Adapted (not in the official docs): the source passes `model=inference_model` without assigning it; the example assigns `inference_model = "gemini-2.5-flash"`, the model of the other examples on this page (Notes).

```python
inference_model = "gemini-2.5-flash"

# Step 1. Generate rubrics
# Rubrics would be saved in a group named "general_quality_rubrics".
data_with_rubrics = client.evals.generate_rubrics(
    src=prompts_df,
    rubric_group_name="general_quality_rubrics",
    predefined_spec_name=types.RubricMetric.GENERAL_QUALITY,
)

# Step 2. Run Inference
eval_dataset = client.evals.run_inference(
    model=inference_model,
    src=data_with_rubrics,
)

# Step 3. Evaluate with provided rubrics
# The group of rubric named "general_quality_rubrics" will be used for evaluation.
eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[types.RubricMetric.GENERAL_QUALITY(
      rubric_group_name="general_quality_rubrics",
    )],
)
```

### Asynchronous, large-scale evaluation

`batch_evaluate()` is a long-running batch method that returns an operation object you can poll. Its parameters are compatible with `evaluate()`.

`rouge_1` and `bleu` compare the response with a reference answer, so `prompts_df` must also have a `reference` column for them (not in the official docs for this page): computation-based metrics "require a ground truth in your dataset" (determine-eval.md), and `reference` "is often required for computation-based metrics like `bleu` and `rouge`" (evaluation-dataset.md).

```python
GCS_DEST_BUCKET = "gs://your-gcs-bucket/batch_eval_results/"

inference_result_saved = client.evals.run_inference(
    model="gemini-2.5-flash",
    src=prompts_df,
    config={'dest': GCS_DEST_BUCKET}
)
print(f"Eval dataset uploaded to: {inference_result_saved.gcs_source}")

batch_eval_job  = client.evals.batch_evaluate(
   dataset = inference_result_saved,
   metrics = [
        types.RubricMetric.FLUENCY,
        types.RubricMetric.COHERENCE,
        types.Metric(name='rouge_1'),
        types.Metric(name='bleu'),
    ],
   dest=GCS_DEST_BUCKET
)
```

### Third-party models

The service uses the `litellm` library to call the model API. Set the required API key as an environment variable (such as `OPENAI_API_KEY`). The `gpt-4o` example sends your prompts to OpenAI through LiteLLM, so use only data approved for sending to that external provider (not in the official docs).

Adapted (not in the official docs): the source's `import os` and `os.environ['OPENAI_API_KEY'] = 'YOUR_OPENAI_API_KEY'` lines are removed, so a key that you set in the environment beforehand is not overwritten by the placeholder, and `src=prompt_df` is written `src=prompts_df`, the DataFrame name of the other examples (Notes).

```python
# Run inference on an OpenAI model
gpt_response = client.evals.run_inference(
    model='gpt-4o',
    src=prompts_df
)

# You can now evaluate the responses
eval_result = client.evals.evaluate(
    dataset=gpt_response,
    metrics=[types.RubricMetric.TEXT_QUALITY]
)

eval_result.show()
```

## Options / Props

### Service agent used for model-based metrics

| Name | Description | Email address | Role |
|------|-------------|---------------|------|
| Agent Platform Rapid Eval Service Agent | The service account used to get predictions for model based evaluation. | `service-PROJECT_NUMBER@gcp-sa-vertex-eval.iam.gserviceaccount.com` | `roles/aiplatform.rapidevalServiceAgent` |

| Role | Permissions |
|------|-------------|
| Vertex AI Rapid Eval Service Agent (`roles/aiplatform.rapidevalServiceAgent`) | `aiplatform.endpoints.predict` |

## Notes

- Client methods (from the source): `run_inference()` generates responses from your model for a given set of prompts; `generate_rubrics()` generates rubrics with a predefined workflow paired with the metric; `evaluate()` computes metrics on the generated responses (or validates responses based on provided rubrics); `batch_evaluate()` is "an asynchronous, long-running batch evaluation method" that "returns an operation object that you can poll to track its progress", with parameters compatible with `evaluate()`. In google-cloud-aiplatform 2.10.0, `batch_evaluate(*, dataset, metrics, dest, config=None)` returns `types.EvaluateDatasetOperation`.
- The service account is "automatically provisioned on the first request to the Gen AI evaluation service" (source); it is used to get predictions from the Gemini API in Gemini Enterprise Agent Platform for model-based evaluation metrics.
- The `!pip` line is Colab / Jupyter shell-escape syntax as written in the source, so the block is shown as `text`; it is not a shell command as written.
- The first `run_inference` example keeps the source's line indentation of `src=`.
- Adapted from the official docs: the source sets `os.environ['OPENAI_API_KEY'] = 'YOUR_OPENAI_API_KEY'` in the sample, which overwrites a key already set in the environment with the placeholder; the source also says to "set the required API key as an environment variable (such as `OPENAI_API_KEY`)", so the example relies on that variable instead. Do not commit a real key. The source's `src=prompt_df` is written `src=prompts_df`, the name the other examples and evaluation-dataset.md use.
- Naming: the module `vertexai` and the role / service agent names keep their Vertex AI names.
- Corrected from the official docs: the first candidate was `model="gemini-2.0-flash",`. The model versions page lists `gemini-2.0-flash` in its "Retired models" table with retirement date June 1, 2026 (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21), so the example uses `gemini-3.5-flash` (listed there as available, "May 19, 2026 | May 19, 2027 or later"; the model of the Agent Runtime ADK quickstart). The second candidate, `gemini-2.5-flash`, is kept, so the two candidates still differ.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/run-evaluation (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes `!pip install -q google-cloud-aiplatform[evaluation]` unquoted.
- Adapted from the official docs: the rubric re-use example's `inference_model` is undefined in the source; the example sets it to `"gemini-2.5-flash"`.

## Related

- [evaluation-dataset.md](./evaluation-dataset.md)
- [determine-eval.md](./determine-eval.md)
- [view-evaluation.md](./view-evaluation.md)
- [evaluation-agents-client.md](./evaluation-agents-client.md)
