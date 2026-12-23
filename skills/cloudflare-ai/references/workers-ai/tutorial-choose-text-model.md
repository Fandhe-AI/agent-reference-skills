---
source: https://developers.cloudflare.com/workers-ai/guides/tutorials/how-to-choose-the-right-text-generation-model/
---

# Tutorial: choose the right text generation model

Compare text generation models by sending the same questions to each over the REST API and timing the responses.

## Signature / Usage

Adapted (not in the official docs): notebook cells are combined into one script, the `IPython.display` import is dropped, and `display(Markdown(...))` calls are replaced with `print`; see Notes. None of the `@hf/thebloke/*` IDs below is in the model catalog (see Notes).

```python
import os
from getpass import getpass
from timeit import default_timer as timer

import requests

if "CLOUDFLARE_API_TOKEN" in os.environ:
    api_token = os.environ["CLOUDFLARE_API_TOKEN"]
else:
    api_token = getpass("Enter your Cloudflare API Token")

if "CLOUDFLARE_ACCOUNT_ID" in os.environ:
    account_id = os.environ["CLOUDFLARE_ACCOUNT_ID"]
else:
    account_id = getpass("Enter your account id")

# Given a set of models and questions, display in the cell each response to the question, from each model
# Include full completion timing
def speed_date(models, questions):
    for model in models:
        print(f"---\n #### {model}")
        for question in questions:
            quoted_question = "\n".join(f"> {line}" for line in question.split("\n"))
            print(quoted_question + "\n")
            try:
                official_model_name = model.split("/")[-1]
                start = timer()
                response = requests.post(
                    f"https://api.cloudflare.com/client/v4/accounts/{account_id}/ai/run/{model}",
                    headers={"Authorization": f"Bearer {api_token}"},
                    json={"messages": [
                        {"role": "system", "content": f"You are a self-aware language model ({official_model_name}) who is honest and direct about any direct question from the user. You know your strengths and weaknesses."},
                        {"role": "user", "content": question}
                    ]}
                )
                elapsed = timer() - start
                response.raise_for_status()
                inference = response.json()
                print(inference["result"]["response"])
                print(f"_Generated in *{elapsed:.2f}* seconds_")
            except (requests.RequestException, ValueError, KeyError, TypeError) as ex:
                print(f"Request to {model} failed: {ex}")

        print("\n\n---")

models = [
    "@hf/thebloke/zephyr-7b-beta-awq",
    "@hf/thebloke/mistral-7b-instruct-v0.1-awq",
    "@hf/thebloke/openhermes-2.5-mistral-7b-awq",
    "@hf/thebloke/neural-chat-7b-v3-1-awq",
    "@hf/thebloke/llama-2-13b-chat-awq",
]

questions = [
    "What are the top 3 tasks where you excel? Please keep things brief.",
    "What are the top 3 ideal use cases for using you specifically as a language model? Please keep things brief.",
]

speed_date(models, questions)
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| models | list of strings | — | Model IDs to compare. |
| questions | list of strings | — | Prompts sent to each model; examples cover translation, summarization, content creation, and sentiment classification. |

## Notes

- Adapted from the official docs: notebook cells are combined into one script, the `IPython.display` import is dropped, and `display(Markdown(...))` was replaced by `print`. The request loop is otherwise as published: `response.raise_for_status()` runs before the JSON is read, and only request, decode, and missing-field errors are caught.
- The Text Generation interface is the same regardless of the model chosen; all text generation models on Workers AI support streaming (per the source).
- The notebook's per-model outputs and timings are example runs, not reference data, and are omitted. The five `@hf/thebloke/*` IDs are kept as published, but none of them is in the model catalog (pin 41582ade), so replace the list before running the script, for example with `@cf/zai-org/glm-4.7-flash`, `@cf/google/gemma-4-26b-a4b-it` and `@cf/meta/llama-3.3-70b-instruct-fp8-fast`. The first two return an OpenAI-style `choices` array instead of a `response` field (response shapes: model schemas in the [catalog](https://developers.cloudflare.com/workers-ai/models/), pin 41582ade).
- Notebook download: https://developers.cloudflare.com/workers-ai/static/documentation/notebooks/text-generation-model-exploration.ipynb
- Source: https://developers.cloudflare.com/workers-ai/guides/tutorials/how-to-choose-the-right-text-generation-model/ (pin 41582ade / fetched 2026-12-23).

## Related

- [Tutorial: Python SDK notebook](./tutorial-jupyter-notebook.md)
- [Prompting](./prompting.md)
- [Tutorials index](./tutorials-index.md)
