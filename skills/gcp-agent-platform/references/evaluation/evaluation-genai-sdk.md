---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-sdk
---

# Evaluate with the GenAI Client in Agent Platform SDK

Quickstart for evaluating generative AI models and applications with the GenAI Client in Agent Platform SDK: install the SDK, initialize the client, generate responses with `run_inference()` and evaluate them with `evaluate()` (default metric `GENERAL_QUALITY`). No Agent Platform resources are created by the tutorial.

## Signature / Usage

### Install and authenticate

Adapted (not in the official docs): the brackets are a shell glob pattern (the magic passes the line to a shell), so the requirement is quoted.

```text
!pip install "google-cloud-aiplatform[evaluation]"
```

In Colaboratory:

```python
from google.colab import auth
auth.authenticate_user()
```

### Initialize the GenAI Client

```python
from vertexai import Client

client = Client(project="YOUR_PROJECT_ID", location="YOUR_LOCATION")
```

### Generate responses

```python
import pandas as pd

eval_df = pd.DataFrame({
  "prompt": [
      "Explain software 'technical debt' using a concise analogy of planting a garden.",
      "Write a Python function to find the nth Fibonacci number using recursion with memoization, but without using any imports.",
      "Write a four-line poem about a lonely robot, where every line must be a question and the word 'and' cannot be used.",
      "A drawer has 10 red socks and 10 blue socks. In complete darkness, what is the minimum number of socks you must pull out to guarantee you have a matching pair?",
      "An AI discovers a cure for a major disease, but the cure is based on private data it analyzed without consent. Should the cure be released? Justify your answer."
  ]
})
```

```python
eval_dataset = client.evals.run_inference(
  model="gemini-2.5-flash",
  src=eval_df,
)
```

```python
eval_dataset.show()
```

### Run the evaluation

```python
eval_result = client.evals.evaluate(dataset=eval_dataset)
```

```python
eval_result.show()
```

## Notes

- Replace (from the source): `YOUR_PROJECT_ID` is your Google Cloud project ID; `YOUR_LOCATION` is your cloud region, for example, `us-central1`.
- Without `metrics`, `evaluate()` uses the default `GENERAL_QUALITY` adaptive rubric-based metric.
- The `!` prefix in the install command is Colab / Jupyter shell-escape syntax as written in the source, so the block is shown as `text`; in a shell the command is `pip install "google-cloud-aiplatform[evaluation]"` (the evaluate-agents page installs it with the `adk` extra as well). Outside Colaboratory, set up credentials as described on the authentication page of the source; this page links to "Authenticate to Agent Platform" for other environments.
- This is the Agent Platform SDK (`vertexai`) client, not the Google Gen AI SDK against the Gemini Developer API (use the `google-gemini-api` skill for that one).
- The source also shows Colab notebook links and screenshots.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-genai-sdk (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes `!pip install google-cloud-aiplatform[evaluation]` unquoted.

## Related

- [evaluation-overview.md](./evaluation-overview.md)
- [determine-eval.md](./determine-eval.md)
- [run-evaluation.md](./run-evaluation.md)
