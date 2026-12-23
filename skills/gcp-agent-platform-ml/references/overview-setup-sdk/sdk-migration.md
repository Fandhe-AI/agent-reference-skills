---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration
---

# Agent Platform SDK migration (google-cloud-aiplatform 2.0.1)

Changes in the `google-cloud-aiplatform` package at version 2.0.1: generative AI modules move to the Google Gen AI SDK (`google-genai`), the `agentplatform` surface is restructured, and `google-cloud-agentplatform` becomes a standalone lightweight distribution. The classic ML surface (datasets, training, models, prediction, tracking, pipelines) is unaffected and has no equivalent in the Google Gen AI SDK.

## Signature / Usage

### Pin the package

Don't install `google-cloud-aiplatform==2.0.0`; treat 2.0.1 as the version 2 boundary. If you stay on the package, pin `google-cloud-aiplatform < 2.0.0` until the migration to 2.0.1 is complete.

### Replace `vertexai.init` for generative calls

Before:

```python
# pip install google-cloud-aiplatform

import vertexai
from vertexai.generative_models import GenerativeModel

vertexai.init(project="my-project", location="us-central1")

# Model identity and config are bound at construction time.
model = GenerativeModel("gemini-2.5-flash")
```

After:

```python
# pip install google-genai

from google import genai
from google.genai import types

client = genai.Client(
    enterprise=True,
    project="my-project",
    location="global",
)
```

Or configure from the environment:

```bash
export GOOGLE_GENAI_USE_ENTERPRISE=true
export GOOGLE_CLOUD_PROJECT=my-project
export GOOGLE_CLOUD_LOCATION=global
```

```python
from google import genai

client = genai.Client()
```

### Text generation (all arguments keyword-only)

```python
response = client.models.generate_content(
    model="gemini-3.5-flash",
    contents="Why is the sky blue?",
)
print(response.text)
```

### Check for blocked or empty responses

```python
if response.text is None:
    print(
        "blocked or empty:",
        response.prompt_feedback,
        response.candidates[0].finish_reason if response.candidates else None,
    )
```

### Agent Platform client (restructure)

```python
import agentplatform

client = agentplatform.Client(project="my-project", location="global")
# client.evals                  client.prompts
# client.prompt_optimizer client.datasets           client.skills
```

## Options / Props

### Silent behavior changes

| Behavior | Before | After |
|---|---|---|
| `response.text` on a blocked or empty response | Raises `ValueError` | Returns `None` |
| `response.text` with multiple candidates | Raises `ValueError` | Logs a warning, returns the first candidate |
| Client targeting | `vertexai.init()` implied Agent Platform | Omitting `vertexai=True` silently targets the Gemini Developer API |
| Embeddings `auto_truncate` | Defaults to `True` | Unset; server default applies |
| A Python function passed as a tool | Not supported | Executed automatically by the SDK |
| `system_instruction` | Bound once on the model | Must be passed on every call |

### `agentplatform` restructure

| Previous | New |
|---|---|
| `client.agent_engines.create` | `client.runtimes.create` (Deploy an Agent Runtime on Gemini Enterprise Agent Platform instance, which provides built-in Agent Platform Sessions, Sandbox code execution, and context memory configuration) `client.memory_banks.create` (Create standalone Agent Platform Memory Bank resources for persisting, managing, and retrieving memories across interactions) |
| `client.agent_engines.sandboxes` | `client.sandboxes` |
| `client.agent_engines.sandboxes.snapshots` | `client.sandboxes.snapshots` |
| `client.agent_engines.sandboxes.templates` | `client.sandboxes.templates` |
| `client.agent_engines.sessions` | `client.sessions` |
| `client.agent_engines.sessions.events` | `client.sessions.events` |
| `client.agent_engines.runtimes.revisions` | `client.runtimes.revisions` |
| `client.agent_engines.memories` | `client.memory_banks.memories` |
| `agentplatform.agent_engines.templates` | `agentplatform.frameworks` |
| `vertexai.Client` | `agentplatform.Client` (old emits `FutureWarning`) |
| `vertexai.rag` | `agentplatform.Client().rag` |

## Notes

- Deprecated `vertexai` modules (moved to `google-genai`):
  - `vertexai.generative_models`
  - `vertexai.language_models`
  - `vertexai.vision_models`
  - `vertexai.caching`
  - `vertexai.tuning`
- Importing them emits: `UserWarning: This feature is deprecated as of June 24, 2025 and will be removed on June 24, 2026. For details, see https://cloud.google.com/vertex-ai/generative-ai/docs/deprecations/genai-vertexai-sdk.` Run tests with `-W error::UserWarning` to catch missed imports.
- `google-cloud-agentplatform` is a standalone lightweight distribution (recommended for agent-only workloads; no generative AI modules); extras: `[adk]`, `[a2a]`, `[agent_engines]`, `[langchain]`, `[ag2]`, `[llama_index]`, `[evaluation]`, `[bigquery]`, `[live]`, `[all]`.
- Keep `google-cloud-aiplatform` installed for evaluation, Agent Runtime, prompts, datasets, skills and the whole classic ML surface; `google-genai` is now a hard dependency and both coexist. `vertexai.batch_prediction` is not deprecated, but a Google Gen AI SDK equivalent exists and is the recommended tool.
- Keep `vertexai.init()` if you also use the classic ML surface: it carried `staging_bucket`, `experiment`, `encryption_spec_key_name`, `service_account`, `network`, which `genai.Client` has no equivalent for.
- Two spellings of the same setting: step 3 says to use `genai.Client(enterprise=True, ...)` and that `enterprise=True` is required, while the same list says "`enterprise=True` spelling is accepted as of `google-genai` 2.20.0, but the older version `vertexai=True` works on every release and is the safer choice".
- The restructure: the global initializer is removed; agent frameworks no longer read project and location from `aiplatform.init()` or `vertexai.init()`, so use environment variables ("breaks silently rather than raising an error"). `evals.run_inference(agent=...)` takes `types.Runtime`, not `types.AgentEngine`. Session and streaming calls now surface the underlying API error: catch `google.api_core.exceptions.GoogleAPICallError`. OAuth access tokens are ephemeral and must be supplied on each request. The `a2a.tasks` module was removed without a replacement.
- Omitted: the task-based call changes of the source (streaming, asynchronous generation, chat sessions, configuration and safety settings, multimodal input, function calling and grounding, embeddings, token counting, context caching, batch prediction and tuning) with their Before / After blocks, the Before block of text generation, and the `client.rag.create_corpus(...)` call (a `...` elision). These are the Google Gen AI SDK side, covered by `gcp-agent-platform`.
- The generative-AI side (Gen AI SDK, Gemini models, RAG Engine, Agent Runtime) is covered by the `gcp-agent-platform` skill.
- Deprecated: `vertexai.Client` emits a `FutureWarning` on first instantiation: "The vertexai.Client class is deprecated. Please use agentplatform.Client instead." `vertexai.rag` emits a `UserWarning` at module import time, not on call (the last two table rows come from this step of the source, not from its table).
- Starting in `google-cloud-agentplatform` version 2.12.0, `client.memory_banks.create()` and `client.memory_banks.list()` use the Preview `MemoryBank` resource and return `MemoryBank` resource names (`projects/{project}/locations/{location}/memoryBanks/{id}`) instead of `ReasoningEngine` names, and `list()` returns only `MemoryBank` resources (not `ReasoningEngine`-only instances). Existing `reasoningEngines/{id}` names still work with `get()`, `update()`, `delete()`, `ingest_events()` and `memories.*`. To keep creating or listing instances with the `ReasoningEngine` API, use a version before 2.12.0.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/python-sdk/sdk-migration (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [use-python-sdk.md](./use-python-sdk.md)
- [install-sdk.md](./install-sdk.md)
