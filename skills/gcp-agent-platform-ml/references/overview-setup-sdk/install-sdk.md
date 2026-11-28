---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk
---

# Install the Agent Platform SDK for Python

Install and initialize the Agent Platform SDK for Python (package `google-cloud-aiplatform`): create an isolated Python environment, install or update the package, then initialize the SDK with project, region and staging bucket details.

## Signature / Usage

### Install or update the package

Run in your virtual environment:

```bash
pip install --upgrade google-cloud-aiplatform
```

### Initialize the SDK

Adapted (not in the official docs): added `from typing import Optional` and `import google.auth.credentials`, because the method uses `Optional` and `google.auth.credentials.Credentials` in its signature without importing them.

```python
from typing import Optional

import google.auth.credentials


def init_sample(
    project: Optional[str] = None,
    location: Optional[str] = None,
    experiment: Optional[str] = None,
    staging_bucket: Optional[str] = None,
    credentials: Optional[google.auth.credentials.Credentials] = None,
    encryption_spec_key_name: Optional[str] = None,
    service_account: Optional[str] = None,
):

    import vertexai

    vertexai.init(
        project=project,
        location=location,
        experiment=experiment,
        staging_bucket=staging_bucket,
        credentials=credentials,
        encryption_spec_key_name=encryption_spec_key_name,
        service_account=service_account,
    )
```

## Notes

- `vertexai.init` arguments of the `init_sample` method and their types:
  - `project`: `Optional[str]`
  - `location`: `Optional[str]`
  - `experiment`: `Optional[str]`
  - `staging_bucket`: `Optional[str]`
  - `credentials`: `Optional[google.auth.credentials.Credentials]`
  - `encryption_spec_key_name`: `Optional[str]`
  - `service_account`: `Optional[str]`
- Create an isolated environment per project: activate a `venv` environment on the command line, or create an Agent Platform Workbench instance and install the SDK in a notebook there.
- The unpinned `pip install --upgrade` follows the source; see the version-2 caution in sdk-migration ("Don't install `google-cloud-aiplatform==2.0.0`"; pin `google-cloud-aiplatform < 2.0.0` until the migration to 2.0.1 is complete).
- When you initialize the SDK you specify information such as your project name, region and your staging Cloud Storage bucket; the arguments and types above are those of the source's `init_sample` method.
- Corrected from the official docs: the source's `def init_sample(` uses `project: Optional[str] = None` and `credentials: Optional[google.auth.credentials.Credentials] = None` without any import line. `from typing import Optional` is the import used by the SDK samples on https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/create-experiment; no twin shows an import for `google.auth.credentials`, so `import google.auth.credentials` was added for the annotation.
- Module and package names keep their old Vertex names (`vertexai`, `google-cloud-aiplatform`).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/start/install-sdk (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [use-python-sdk.md](./use-python-sdk.md)
- [sdk-migration.md](./sdk-migration.md)
- [cloud-environment.md](./cloud-environment.md)
- SDK reference: https://docs.cloud.google.com/python/docs/reference/aiplatform/latest/google.cloud.aiplatform
