---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset
---

# Prepare an evaluation dataset

The Gen AI evaluation service (Preview) automatically detects and handles several common data formats: a flattened Pandas DataFrame, the Gemini batch prediction format (JSONL) and the OpenAI Chat Completion format (JSONL). Multi-turn history is extracted into `conversation_history`.

## Signature / Usage

### Pandas DataFrame

The snippets on this page assume `client` (a `vertexai.Client`, created as in [evaluation-genai-sdk.md](./evaluation-genai-sdk.md)) and `types` (`from vertexai import types`); the official guide does not define them on this page.

To evaluate existing responses directly, the DataFrame needs a `response` column; without one, run `run_inference()` first and evaluate its result, as below (not in the official docs).

Adapted (not in the official docs): the source's comment about using the DataFrame directly with either method is reworded (Notes).

```python
import pandas as pd

# Example DataFrame with prompts and ground truth references
prompts_df = pd.DataFrame({
    "prompt": [
        "What is the capital of France?",
        "Who wrote 'Hamlet'?",
    ],
    "reference": [
        "Paris",
        "William Shakespeare",
    ]
})

# Use with run_inference(); evaluate() needs a response column
eval_dataset = client.evals.run_inference(model="gemini-2.5-flash", src=prompts_df)
eval_result = client.evals.evaluate(
    dataset=eval_dataset,
    metrics=[types.PrebuiltMetric.GENERAL_QUALITY]
)
eval_result.show()
```

### Gemini batch prediction format (JSONL)

One line of a JSONL file (typically in Cloud Storage):

```json
{"request": {"contents": [{"role": "user", "parts": [{"text": "Why is the sky blue?"}]}]}, "response": {"candidates": [{"content": {"role": "model", "parts": [{"text": "The sky appears blue to the human eye as a result of a phenomenon known as Rayleigh scattering."}]}}]}}
```

Evaluate pre-generated responses from a batch job:

```python
# Cloud Storage path to your batch prediction output file
batch_job_output_uri = "gs://path/to/your/batch_output.jsonl"

# Evaluate the pre-generated responses directly
eval_result = client.evals.evaluate(
    dataset=batch_job_output_uri,
    metrics=[types.PrebuiltMetric.GENERAL_QUALITY]
)
eval_result.show()
```

### OpenAI Chat Completion format (JSONL)

```json
{"request": {"messages": [{"role": "system", "content": "You are a helpful assistant."}, {"role": "user", "content": "What's the capital of France?"}], "model": "gpt-4o"}}
```

The `gpt-4o` example sends your prompts to OpenAI through LiteLLM, so use only data approved for sending to that external provider (not in the official docs).

```python
# Ensure your third-party API key is set
# e.g., os.environ['OPENAI_API_KEY'] = 'Your API Key'

openai_request_uri = "gs://path/to/your/openai_requests.jsonl"

# Generate responses using a LiteLLM-supported model string
openai_responses = client.evals.run_inference(
    model="gpt-4o",  # LiteLLM compatible model string
    src=openai_request_uri,
)

# The resulting openai_responses object can then be evaluated
eval_result = client.evals.evaluate(
    dataset=openai_responses,
    metrics=[types.PrebuiltMetric.GENERAL_QUALITY]
)
eval_result.show()
```

### Multi-turn conversations (Gemini format)

The record is pretty-printed for display; put each record on a single line before you save it to a JSONL file, for example with `jq -c . record.json >> dataset.jsonl` (not in the official docs).

```json
{
  "request": {
    "contents": [
      {"role": "user", "parts": [{"text": "I'm planning a trip to Paris."}]},
      {"role": "model", "parts": [{"text": "That sounds wonderful! What time of year are you going?"}]},
      {"role": "user", "parts": [{"text": "I'm thinking next spring. What are some must-see sights?"}]}
    ]
  },
  "response": {
    "candidates": [
      {"content": {"role": "model", "parts": [{"text": "For spring in Paris, you should definitely visit the Eiffel Tower, the Louvre Museum, and wander through Montmartre."}]}}
    ]
  }
}
```

Parsing: the last user message becomes `prompt`, the preceding messages become `conversation_history`, and the model reply is taken from `response`. The same applies to `request.messages` in the OpenAI format.

## Options / Props

### Required data by goal

| Goal | Required data | SDK workflow |
|------|---------------|--------------|
| Generate new responses and then evaluate them | `prompt` | `run_inference()` → `evaluate()` |
| Evaluate existing responses | `prompt` and `response`, plus metric inputs (Added, Notes) | `evaluate()` |
| Generate new agent running results and then evaluate them | `prompt`; also `session_inputs` for traces (Added, Notes) | `run_inference()` → `evaluate()` |
| Evaluate existing agent responses and intermediate events | `prompt`, `response`, and `intermediate_events`, plus metric inputs (Added, Notes) | `evaluate()` |

## Notes

- Dataset fields (from the source) that `client.evals.evaluate()` and `client.evals.create_evaluation_run()` look for: `prompt` (required; the input to the model, ideally representative of production inputs); `response` (required; the output of the model or application being evaluated); `reference` (optional; the ground truth or "golden" answer, "often required for computation-based metrics like `bleu` and `rouge`"); `conversation_history` (optional; preceding turns, extracted automatically from supported formats); `session_inputs` (optional; input to initialize a session to run an agent; the source says "This is only optional for the `run_inference()` → `evaluate()` workflow"; required to generate traces, see the Added item); `intermediate_events` (optional; agent traces of a single turn including function calls, function responses and intermediate model responses; "not required for the `run_inference()` → `evaluate()` workflow").
- Preview: this feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support.
- The source's examples use `types.PrebuiltMetric.GENERAL_QUALITY`, while other pages of the same section use `types.RubricMetric.GENERAL_QUALITY`; both are kept as written. In google-cloud-aiplatform 2.10.0 (`vertexai/_genai/_evals_metric_loaders.py`) and google-cloud-agentplatform 2.10.0, `RubricMetric = PrebuiltMetric`, so the two names are the same object.
- Third-party model calls go through LiteLLM and need the provider API key in an environment variable (for example `OPENAI_API_KEY`).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-dataset (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's comment `# You can use this DataFrame directly with run_inference or evaluate` is written `# Use with run_inference(); evaluate() needs a response column`, because this DataFrame has no `response` column.
- Added to the source's table: responses alone need only `prompt`, but traces also need `session_inputs`, because the agent evaluation page says "Session inputs are required for traces." ([evaluation-agents-client.md](./evaluation-agents-client.md)). The column is the common minimum; some metrics need more, such as `context` for `GROUNDING`, `reference` for `bleu` / `rouge_1`, and `developer_instruction` / `tool_declarations` for `TOOL_USE_QUALITY` (**Input** rows in [rubric-metric-details.md](./rubric-metric-details.md)).

## Related

- [determine-eval.md](./determine-eval.md)
- [run-evaluation.md](./run-evaluation.md)
- [evaluation-agents-client.md](./evaluation-agents-client.md)
