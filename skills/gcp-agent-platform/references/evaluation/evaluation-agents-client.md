---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-agents-client
---

# Evaluate a deployed agent with the GenAI Client

Preview. Create and deploy a basic Agent Development Kit (ADK) agent to Agent Runtime, run agent inference on a dataset, create an evaluation run with agent-specific adaptive rubric metrics and view the results. Deployment can take up to 10 minutes.

## Signature / Usage

### Install and initialize

Adapted (not in the official docs): the brackets are a shell glob pattern (the magic passes the line to a shell), so the requirement is quoted. The extras are written `agent-engines` (as the package metadata declares; the source writes `agent_engines`).

```text
%pip install "google-cloud-aiplatform[adk,agent-engines]"
%pip install --upgrade --force-reinstall -q "google-cloud-aiplatform[evaluation]"
```

In Colaboratory, set up your credentials before you initialize the client:

```python
from google.colab import auth
auth.authenticate_user()
```

In other environments, set up Application Default Credentials, for example with `gcloud auth application-default login` (https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning/authentication#client-libraries).

Adapted (not in the official docs): `PROJECT_ID` and `LOCATION` (undefined in the source) are written as the string placeholders `"PROJECT_ID"` and `"LOCATION"`; replace them with your project ID and region (Notes). `GCS_DEST` gets a run-specific suffix (`uuid.uuid4().hex`) and is printed, so the clean-up can delete only this run's output. The source's `BUCKET_NAME` is written `EVAL_BUCKET_NAME` here and `STAGING_BUCKET_NAME` for `staging_bucket`, two separate buckets (Notes).

```python
import uuid

import vertexai
from vertexai import Client
from google.genai import types as genai_types

GCS_DEST = f"gs://EVAL_BUCKET_NAME/output-path/{uuid.uuid4().hex}"
print(GCS_DEST)
vertexai.init(
    project="PROJECT_ID",
    location="LOCATION",
)

client = Client(
    project="PROJECT_ID",
    location="LOCATION",
    http_options=genai_types.HttpOptions(api_version="v1beta1"),
  )
```

### Develop an ADK agent

```python
from google.adk import Agent

# Define Agent Tools
def search_products(query: str):
    """Searches for products based on a query."""
    # Mock response for demonstration
    if "headphones" in query.lower():
        return {"products": [{"name": "Wireless Headphones", "id": "B08H8H8H8H"}]}
    else:
        return {"products": []}

def get_product_details(product_id: str):
    """Gets the details for a given product ID."""
    if product_id == "B08H8H8H8H":
        return {"details": "Noise-cancelling, 20-hour battery life."}
    else:
        return {"error": "Product not found."}

def add_to_cart(product_id: str, quantity: int):
    """Adds a specified quantity of a product to the cart."""
    return {"status": f"Added {quantity} of {product_id} to cart."}

# Define Agent
my_agent = Agent(
    model="gemini-2.5-flash",
    name='ecommerce_agent',
    instruction='You are an ecommerce expert',
    tools=[search_products, get_product_details, add_to_cart],
)
```

### Deploy to Agent Runtime

Adapted (not in the official docs): the staging bucket is quoted as a string (`"gs://STAGING_BUCKET_NAME"`, a bucket separate from the evaluation output; Notes); the source writes `gs://BUCKET_NAME` unquoted, which is a Python syntax error. An `import vertexai.agent_engines` line is added before the function, because `vertexai.agent_engines` is a subpackage that the earlier `import vertexai` does not load. The extras are written `agent-engines` (as the package metadata declares; the source writes `agent_engines`). Also added a `gcs_dir_name` that is unique per call (`f"eval-agent-{uuid.uuid4().hex}"`, as in quickstart-adk.md in agent-runtime-develop), assigned to a variable and printed so that the clean-up can use it and pinned `requirements` to the locally installed versions (`importlib.metadata.version`), as deploy-an-agent-configuration.md does (see below).

```python
import uuid
from importlib.metadata import version

import vertexai.agent_engines

def deploy_adk_agent(root_agent):
  """Deploy agent to agent engine.
  Args:
    root_agent: The ADK agent to deploy.
  """
  app = vertexai.agent_engines.AdkApp(
      agent=root_agent,
  )
  gcs_dir_name = f"eval-agent-{uuid.uuid4().hex}"
  print(gcs_dir_name)
  remote_app = client.agent_engines.create(
      agent=app,
      config = {
          "staging_bucket": "gs://STAGING_BUCKET_NAME",
          "gcs_dir_name": gcs_dir_name,
          "requirements": [
              f"google-cloud-aiplatform[adk,agent-engines]=={version('google-cloud-aiplatform')}",
              f"google-adk=={version('google-adk')}",
              f"cloudpickle=={version('cloudpickle')}",
          ],
          "env_vars": {"GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY": "true"}
      }
  )
  return remote_app

agent_engine = deploy_adk_agent(my_agent)
agent_engine_resource_name = agent_engine.api_resource.name
```

Without `gcs_dir_name`, the SDK writes the deployment artifacts under its default `agent_engine/` prefix (`_DEFAULT_GCS_DIR_NAME` in google-cloud-aiplatform 2.10.0, `vertexai/_genai/_agent_engines_utils.py`), where a later deployment to the same bucket overwrites them, so the example uses a new `gcs_dir_name` on each call (not in the official docs). The agent object is pickled locally and restored in Agent Runtime, so the example pins `requirements` to the locally installed versions (not in the official docs; see Package requirements in deploy-an-agent-configuration.md).

After you review the results, delete the deployed Agent Runtime resource with `client.agent_engines.delete(name=agent_engine_resource_name, force=True)`, which returns the delete operation without waiting; print its `name` and wait until the operation is done without `error`, as steps 1a and 1b of the clean-up in quickstart-adk.md in agent-runtime-develop do. Only then delete the objects under the `gcs_dir_name` prefix that the example prints (with a trailing `/`); if the operation fails or doesn't finish, keep them. Also delete the evaluation output under the printed `GCS_DEST` prefix (not in the official docs).

### Generate responses

Session inputs are required for traces.

```python
import pandas as pd
from vertexai import types

session_inputs = types.evals.SessionInput(
    user_id="user_123",
    state={},
)
agent_prompts = [
    "Search for 'noise-cancelling headphones'.",
    "Show me the details for product 'B08H8H8H8H'.",
    "Add one pair of 'B08H8H8H8H' to my shopping cart.",
    "Find 'wireless earbuds' and then add the first result to my cart.",
    "I need a new laptop for work, can you find one with at least 16GB of RAM?",
]
agent_dataset = pd.DataFrame({
    "prompt": agent_prompts,
    "session_inputs": [session_inputs] * len(agent_prompts),
})
```

```python
agent_dataset_with_inference = client.evals.run_inference(
    agent=agent_engine_resource_name,
    src=agent_dataset,
)
```

```python
agent_dataset_with_inference.show()
```

### Create the evaluation run

Adapted (not in the official docs): the second positional argument `agent_engine_resource_name` was removed; in google-cloud-aiplatform 2.10.0 `AgentInfo.load_from_agent(cls, agent)` takes only the agent, so the original call raises `TypeError`.

```python
agent_info = types.evals.AgentInfo.load_from_agent(
    my_agent,
)
```

```python
evaluation_run = client.evals.create_evaluation_run(
    dataset=agent_dataset_with_inference,
    agent_info=agent_info,
    metrics=[
        types.RubricMetric.FINAL_RESPONSE_QUALITY,
        types.RubricMetric.TOOL_USE_QUALITY,
        types.RubricMetric.HALLUCINATION,
        types.RubricMetric.SAFETY,
    ],
    dest=GCS_DEST,
)
```

### View the results

```python
evaluation_run = client.evals.get_evaluation_run(
    name=evaluation_run.name,
    include_evaluation_items=True
)

evaluation_run.show()
```

## Notes

- Replace: `EVAL_BUCKET_NAME` (in `GCS_DEST`) and `STAGING_BUCKET_NAME` (the staging bucket). Adapted from the official docs: the source uses one `BUCKET_NAME` for both; the examples use separate buckets, because write access for evaluation output would also reach the staged files that Agent Runtime loads, and a random `gcs_dir_name` is not an IAM boundary; `PROJECT_ID` is your project ID; `LOCATION` is your selected region. Adapted from the official docs: the initialization sample passes `PROJECT_ID` and `LOCATION` without defining them (a `NameError`); the example uses the string placeholders `"PROJECT_ID"` and `"LOCATION"`.
- Preview: this feature is subject to the "Pre-GA Offerings Terms" in the General Service Terms section of the Service Specific Terms. Pre-GA features are available "as is" and might have limited support.
- Corrected from the official docs: the source calls `types.evals.AgentInfo.load_from_agent(my_agent, agent_engine_resource_name)`; google-cloud-aiplatform 2.10.0 (`vertexai/_genai/types/evals.py`) and google-cloud-agentplatform 2.10.0 define `load_from_agent(cls, agent)` with a single `agent` argument. `client.evals.create_evaluation_run` in the same SDK has a separate optional `agent` (string) parameter; the source does not pass it.
- The client is created with `api_version="v1beta1"` as the source shows.
- Corrected from the official docs: the source writes `"staging_bucket": gs://BUCKET_NAME,` (unquoted); it is quoted here so the dict is valid Python.
- Adapted from the official docs: the source calls `vertexai.agent_engines.AdkApp(...)` after only `import vertexai`. In google-cloud-aiplatform 2.10.0, `vertexai/__init__.py` serves only `preview`, `Client` and `types` through `__getattr__` and does not import the `vertexai.agent_engines` subpackage, and no module-level import on the path of this sample loads it (it is imported only inside functions of `vertexai/_genai/_agent_engines_utils.py`). So the attribute access would raise `AttributeError`, and `import vertexai.agent_engines` is added.
- Deploying the agent creates an Agent Runtime resource (the source says deployment "can take up to 10 minutes"); try this in a disposable project first. Agent Runtime was formerly named Agent Engine; the SDK still uses `agent_engines` and `GOOGLE_CLOUD_AGENT_ENGINE_ENABLE_TELEMETRY`.
- The ADK `Agent` here is Google's Agent Development Kit, unrelated to Claude Code or the Claude Agent SDK.
- The `%pip` lines are IPython / notebook magic syntax as written in the source, so the block is shown as `text`; it is not a shell command as written. The source also lists LangChain, LangGraph and CrewAI agent evaluation notebooks under "What's next".
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/evaluation-agents-client (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes both `%pip install` requirements with extras unquoted.

- Adapted from the official docs: the extras are written `agent-engines`, as the google-cloud-aiplatform 2.10.0 package metadata declares them (`Provides-Extra: agent-engines`); the source writes `agent_engines`. pip normalizes extra names (PEP 685; pip 25.0.1 applies `canonicalize_name` to requested extras in `pip/_internal/resolution/resolvelib/requirements.py`), so both spellings install the same packages.
## Related

- [agent-evaluation.md](./agent-evaluation.md)
- [evaluation-dataset.md](./evaluation-dataset.md)
- [view-evaluation.md](./view-evaluation.md)
