---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk
---

# Introduction to the Agent Platform SDK for Python

The Agent Platform SDK for Python automates data ingestion, model training and prediction on Gemini Enterprise Agent Platform by calling the Agent Platform API from Python. It is recommended for experienced ML and AI engineers and data scientists who want to automate their workflow programmatically. The SDK is higher-level and less granular than the Python client library; installing `google-cloud-aiplatform` installs both.

## Signature / Usage

### Install and import

```bash
pip install --upgrade google-cloud-aiplatform
```

```python
from google.cloud import aiplatform
```

Preview features: import `vertexai.preview`.

```python
import vertexai.preview
```

If you use a local shell, create local authentication credentials (not needed in Cloud Shell):

```bash
gcloud auth application-default login
```

### Use the client library in the same script

The client library namespace is `google.cloud.aiplatform.gapic`, which maps to `google.cloud.aiplatform_v1`; the two can be used interchangeably. Import one of:

```python
from google.cloud import aiplatform_v1
```

```python
from google.cloud.aiplatform import gapic
```

## Notes

- Agent Platform SDK for Python compared with the Python client library:
  - Abstraction: Agent Platform SDK for Python: Higher level; suits most common data science workflows; Python client library: Lower level; use when you need more flexibility, control or a method the SDK lacks
  - Namespace: Agent Platform SDK for Python: `google.cloud.aiplatform`; Python client library: `google.cloud.aiplatform.gapic` = `google.cloud.aiplatform_v1`
  - Languages: Agent Platform SDK for Python: Python; Python client library: Python, Java, Node.js (REST API otherwise)
- Preview: features still in preview are imported through `vertexai.preview`.
- The unpinned `pip install` follows the source; see sdk-migration for the `google-cloud-aiplatform` 2.0.0 caution.
- The `google-cloud-aiplatform` package includes the Agent Platform SDK, the SDK preview and the Python client libraries; the Python reference documents all of them.
- Source inconsistency: this page says the client library is available for Python, Java and Node.js; the interfaces page also lists C# and Go.
- Notebook tutorials (including "Custom training and online prediction") and samples in the `googleapis/python-aiplatform` GitHub repository show the SDK in larger workflows.
- The generative-AI classes of the SDK are covered by the `gcp-agent-platform` skill.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/use-python-sdk (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [install-sdk.md](./install-sdk.md)
- [python-sdk-class-overview.md](./python-sdk-class-overview.md)
- [sdk-migration.md](./sdk-migration.md)
- Python reference: https://docs.cloud.google.com/python/docs/reference/aiplatform/latest
