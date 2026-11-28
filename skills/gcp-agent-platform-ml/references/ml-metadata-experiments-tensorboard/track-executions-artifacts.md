---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/track-executions-artifacts
---

# Track Executions and Artifacts

Agent Platform Experiments tracks executions (steps in an ML workflow such as data preprocessing, training, and model evaluation) and artifacts. Executions can consume artifacts such as datasets and produce artifacts such as models.

## Signature / Usage

### Create an artifact

```python
from typing import Dict, Optional

from google.cloud import aiplatform


def create_artifact_sample(
    schema_title: str,
    project: str,
    location: str,
    uri: Optional[str] = None,
    resource_id: Optional[str] = None,
    display_name: Optional[str] = None,
    schema_version: Optional[str] = None,
    description: Optional[str] = None,
    metadata: Optional[Dict] = None,
):
    artifact = aiplatform.Artifact.create(
        schema_title=schema_title,
        uri=uri,
        resource_id=resource_id,
        display_name=display_name,
        schema_version=schema_version,
        description=description,
        metadata=metadata,
        project=project,
        location=location,
    )
    return artifact
```

### Start an execution

```python
from typing import Any, Dict, List, Optional

from google.cloud import aiplatform


def start_execution_sample(
    schema_title: str,
    display_name: str,
    input_artifacts: List[aiplatform.Artifact],
    output_artifacts: List[aiplatform.Artifact],
    project: str,
    location: str,
    resource_id: Optional[str] = None,
    metadata: Optional[Dict[str, Any]] = None,
    schema_version: Optional[str] = None,
    resume: bool = False,
):
    aiplatform.init(project=project, location=location)

    with aiplatform.start_execution(
        schema_title=schema_title,
        display_name=display_name,
        resource_id=resource_id,
        metadata=metadata,
        schema_version=schema_version,
        resume=resume,
    ) as execution:
        execution.assign_input_artifacts(input_artifacts)
        execution.assign_output_artifacts(output_artifacts)
        return execution
```

## Options / Props

| Parameter | Description |
|---|---|
| `schema_title` | Required for `Artifact.create`. Identifies the schema title used by the resource. |
| `project` | Project ID. |
| `location` | Location. |
| `uri` | Optional. URI of the artifact's location. |
| `resource_id` | Optional. The `resource_id` portion of the name, globally unique in a metadataStore: `projects/123/locations/us-central1/metadataStores/<metadata_store_id>/artifacts/<resource_id>`. |
| `display_name` | Optional for artifacts; user-defined name of the resource. |
| `schema_version` | Optional. Version used by the resource; defaults to the latest version. |
| `description` | Optional. Purpose of the resource. |
| `metadata` | Optional. Metadata information stored in the resource. |
| `input_artifacts` | Artifacts to assign as input to the execution. |
| `output_artifacts` | Artifacts that are outputs of the execution. |
| `resume` | bool. When `TRUE` the previously started run resumes; when not specified it defaults to `FALSE` and a new run is created. |

## Notes

- An artifact `resource_id` is globally unique in a metadataStore (`projects/123/locations/us-central1/metadataStores/<metadata_store_id>/artifacts/<resource_id>`); the compare-and-analyze page shows artifact lineage through **Open artifact in Metadata Store**.
- The source links a notebook sample (compare models trained and evaluated locally).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/experiments/track-executions-artifacts (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [compare-analyze-runs.md](./compare-analyze-runs.md)
- [data-model.md](./data-model.md)
- [intro-vertex-ai-experiments.md](./intro-vertex-ai-experiments.md)
