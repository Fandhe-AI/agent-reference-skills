---
source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/README.md
---

# Client setup

Point the OpenAI SDK at the Meta Model API base URL and pass the key explicitly.

## Signature / Usage

```bash
export MODEL_API_KEY="LLM|{numeric_id}|{secret}"
pip install openai
```

```python
import os

from openai import OpenAI

# The OpenAI SDK does not auto-read MODEL_API_KEY, so pass it explicitly.
client = OpenAI(
    base_url="https://api.meta.ai/v1",
    api_key=os.environ["MODEL_API_KEY"],
)

response = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[{"role": "user", "content": "Hello, world!"}],
)

print(response.choices[0].message.content)
```

The setup cell that opens the Python notebooks under `01_api_fundamentals/` reads the key from Colab secrets or the environment:

```python
import os

from openai import OpenAI

# Auth: in Colab, read the key from the secrets manager (the key icon in the
# left sidebar); otherwise read the MODEL_API_KEY environment variable.
try:
    from google.colab import userdata

    api_key = userdata.get("MODEL_API_KEY")
except Exception:
    api_key = os.environ.get("MODEL_API_KEY")

if not api_key:
    raise RuntimeError(
        "Set MODEL_API_KEY in your environment (or add it to Colab secrets)."
    )

# The OpenAI SDK does not auto-read MODEL_API_KEY, so pass it explicitly.
client = OpenAI(base_url="https://api.meta.ai/v1", api_key=api_key)
```

It then runs a one-line connectivity check:

```python
# Connectivity check: a one-line call that confirms the key and endpoint work.
ping = client.chat.completions.create(
    model="muse-spark-1.3",
    messages=[{"role": "user", "content": "Reply with the single word: ready"}],
)
print(ping.choices[0].message.content)
```

## Options / Props

Parameters shown in the cookbook at a734562; not an exhaustive list.

| Name | Value | Description |
| --- | --- | --- |
| `base_url` | `https://api.meta.ai/v1` | Model API base URL |
| `api_key` | value of `MODEL_API_KEY` | Format shown as `LLM\|{numeric_id}\|{secret}`; the value above is a placeholder |
| `model` | `muse-spark-1.3` | Default model of the cookbook |

## Notes

- The OpenAI SDK does not auto-read `MODEL_API_KEY`, so pass it as `api_key`. Keep the key in the environment and never hard-code it.
- Over plain HTTP the cookbook's cURL examples send `Authorization: Bearer $MODEL_API_KEY`; see [Models seen in the cookbook](./models-seen.md).
- The API fundamentals README says the official Model API client package is out of date and to use the OpenAI SDK instead. It does not name the package.
- The cookbook README also says the API is compatible with the Anthropic SDK, but shows no path, header, or code for it, so that is not covered here.
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/README.md (commit a734562; retrieved 2026-12-23)
- Source: https://github.com/meta-models/meta-model-cookbook/blob/a734562c09ab810319e6d0f8eb132d208de42923/01_api_fundamentals/01_chat_completions.ipynb (commit a734562; retrieved 2026-12-23)

## Related

- [OpenAI compatibility](./openai-compatibility.md)
- [List models](./list-models.md)
- [Chat completion](../chat-completions/create.md)
