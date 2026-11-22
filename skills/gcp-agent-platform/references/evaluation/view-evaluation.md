---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/view-evaluation
---

# View and interpret evaluation results

The `.show()` method, available on `EvaluationDataset` and `EvaluationResult` objects (and `EvaluationRun` for reports), renders an interactive HTML report in Colab or Jupyter notebooks.

## Signature / Usage

### Visualize generated rubrics in a dataset

The snippets on this page assume `client` (a `vertexai.Client`, created as in [evaluation-genai-sdk.md](./evaluation-genai-sdk.md)), `types` (`from vertexai import types`) and `prompts_df`, a pandas DataFrame of prompts (see [evaluation-dataset.md](./evaluation-dataset.md)); the official guide does not define them on this page.

```python
# Example: Generate rubrics using a predefined method
data_with_rubrics = client.evals.generate_rubrics(
    src=prompts_df,
    rubric_group_name="general_quality_rubrics",
    predefined_spec_name=types.RubricMetric.GENERAL_QUALITY,
)

# Display the dataset with the generated rubrics
data_with_rubrics.show()
```

### Visualize inference results

Set `OPENAI_API_KEY` in the runtime environment before you run this `gpt-4o` example, as for the third-party models in run-evaluation.md (not in the official docs). The `gpt-4o` example sends your prompts to OpenAI through LiteLLM, so use only data approved for sending to that external provider (not in the official docs). This example runs a new inference with `run_inference`; it doesn't only display earlier results.

Adapted (not in the official docs): `src=prompt_df` is written `src=prompts_df`, the DataFrame name of the other examples on this page (Notes).

```python
# First, run inference to get an EvaluationDataset
gpt_response = client.evals.run_inference(
    model='gpt-4o',
    src=prompts_df
)

# Now, visualize the inference results
gpt_response.show()
```

### Single candidate evaluation report

`eval_dataset` is an evaluation dataset with responses (for example the result of `client.evals.run_inference`); the official guide does not define it on this page. For `rouge_1` it must also have a `reference` column (not in the official docs for this page): computation-based metrics "require a ground truth in your dataset" (determine-eval.md), and `reference` "is often required for computation-based metrics like `bleu` and `rouge`" (evaluation-dataset.md).

```python
# First, run an evaluation on a single candidate
eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[
        types.RubricMetric.TEXT_QUALITY,
        types.RubricMetric.FLUENCY,
        types.Metric(name='rouge_1'),
    ]
)

# Visualize the detailed evaluation report
eval_result.show()
```

### Adaptive rubric report with verdicts

```python
eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[types.PrebuiltMetric.GENERAL_QUALITY],
)

eval_result.show()
```

### Multi-candidate comparison report

Adapted (not in the official docs): the first candidate's model ID `gemini-2.0-flash` is replaced with `gemini-3.5-flash`, because the Agent Platform model versions page lists `gemini-2.0-flash` under "Retired models" with retirement date June 1, 2026.

```python
# Example of comparing two models
inference_result_1 = client.evals.run_inference(
    model="gemini-3.5-flash",
    src=prompts_df,
)
inference_result_2 = client.evals.run_inference(
   model="gemini-2.5-flash",
    src=prompts_df,
)

comparison_result = client.evals.evaluate(
    dataset=[inference_result_1, inference_result_2],
    metrics=[types.PrebuiltMetric.TEXT_QUALITY]
)

comparison_result.show()
```

## Notes

- Report sections (from the source) when `.show()` is called on an `EvaluationResult` or `EvaluationRun`: Summary metrics ("an aggregated view of all metrics, showing the mean score and standard deviation across the entire dataset"); Detailed results (a case-by-case breakdown of the prompt, reference, candidate response, and the score and explanation for each metric; for agent evaluation, also traces); Agent information (agent evaluation only: developer instruction, agent description and tool definitions).
- After `generate_rubrics()`, the dataset has a `rubric_groups` column that you can inspect per prompt before evaluating.
- For agent inference, `.show()` on the dataset also displays session inputs (if provided) and intermediate events (if generated).
- Adaptive-rubric reports show each rubric, its verdict (Pass or Fail) and the reasoning; each verdict card expands to raw JSON with the full rubric description, rubric type, importance and detailed reasoning. All reports have a **View Raw JSON** section for structured formats such as Gemini or OpenAI Chat Completion.
- A multi-candidate report is side by side and adds win or tie-rate calculations to the summary table.
- The source mixes `types.RubricMetric.*` and `types.PrebuiltMetric.*` accessors across pages; examples are kept as written. In google-cloud-aiplatform 2.10.0 and google-cloud-agentplatform 2.10.0, `RubricMetric = PrebuiltMetric` (the same loader object).
- Corrected from the official docs: the first candidate was `model="gemini-2.0-flash",`. The model versions page lists `gemini-2.0-flash` in its "Retired models" table with retirement date June 1, 2026 (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, retrieved 2026-11-21), so the example uses `gemini-3.5-flash` (listed there as available, "May 19, 2026 | May 19, 2027 or later"; the model of the Agent Runtime ADK quickstart). The second candidate, `gemini-2.5-flash`, is kept, so the two candidates still differ.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/view-evaluation (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's inference example passes `src=prompt_df`, while its other examples and evaluation-dataset.md use `prompts_df`; the example uses `prompts_df`.

## Related

- [run-evaluation.md](./run-evaluation.md)
- [view-results.md](./view-results.md)
- [evaluation-genai-sdk.md](./evaluation-genai-sdk.md)
