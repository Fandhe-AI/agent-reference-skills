---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-caching
---

# Configure execution caching

When a pipeline runs, Agent Platform Pipelines checks whether an execution with the same interface (cache key) exists in Vertex ML Metadata for each step. If a matching execution exists, its outputs are reused and the step is skipped, which reduces cost.

## Signature / Usage

### Turn off caching for one task

```python
eval_task.set_caching_options(False)
```

### Turn off caching for a whole pipeline job

When you run a pipeline using `PipelineJob()`, the `enable_caching` argument specifies that the run does not use caching; all steps within the pipeline job won't use caching.

Adapted (not in the official docs): added `from google.cloud.aiplatform import PipelineJob`; the source calls `PipelineJob(...)` without importing it.

```python
from google.cloud.aiplatform import PipelineJob

pl = PipelineJob(
    display_name="My first pipeline",

    # Whether or not to enable caching
    # True = enable the current run to use caching results from previous runs
    # False = disable the current run's use of caching results from previous runs
    # None = defer to cache option for each pipeline component in the pipeline definition
    enable_caching=False,

    # Local or Cloud Storage path to a compiled pipeline definition
    template_path="pipeline.yaml",

    # Dictionary containing input parameters for your pipeline
    parameter_values=parameter_values,

    # Cloud Storage path to act as the pipeline root
    pipeline_root=pipeline_root,
)
```

## Notes

- The step's interface (cache key) is the combination of: (1) the pipeline step's inputs: the input parameters' value (if any) and the input artifact ID (if any); (2) the pipeline step's output definition: output parameter definition (name, if any) and output artifact definition (name, if any); (3) the component's specification: the image, commands, arguments and environment variables being used, and the order of the commands and arguments.
- Only pipelines with the same pipeline name share the cache.
- "Pipeline components should be built to be deterministic. A given set of inputs should always produce the same output. Depending on their interface, non-deterministic pipeline components can be unexpectedly skipped due to execution caching."
- The cached result has no time to live (TTL) and can be reused as long as the entry is not deleted from Vertex ML Metadata. If the entry is deleted, the task reruns to regenerate the result.
- `enable_caching`: `True` enables, `False` disables, `None` defers to each component's cache option. `eval_task` is a task in your pipeline definition, and `parameter_values` / `pipeline_root` are your input parameter dictionary and Cloud Storage pipeline root (see run-pipeline).
- Corrected from the official docs: the sample begins with `pl = PipelineJob(` and has no import; the class is `google.cloud.aiplatform.PipelineJob` (see interfaces).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/pipelines/configure-caching (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [run-pipeline.md](./run-pipeline.md)
- [build-pipeline.md](./build-pipeline.md)
