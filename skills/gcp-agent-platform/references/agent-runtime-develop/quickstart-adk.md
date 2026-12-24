---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart-adk
---

# Quickstart: develop and deploy an ADK agent on Agent Runtime

Create, deploy and test a currency exchange agent built with ADK on Agent Runtime: install the Agent Platform SDK for Python and ADK, develop the agent, deploy it as a `reasoningEngine` resource, test it, and clean up.

## Signature / Usage

### Install and initialize

Adapted (not in the official docs): the requirement is quoted because an unquoted `>=1.112` is parsed by the shell as an output redirection to a file named `=1.112`. The version is pinned to `==2.10.0`, the version these pages were checked against, instead of the source's lower bound: google-cloud-aiplatform 1.112.0 has no `IdentityType` in `vertexai/_genai/types` (checked in its wheel), and the lowest version with every feature the later code uses was not determined. The extras are written `agent-engines` (as the package metadata declares; the source writes `agent_engines`).

```bash
pip install --upgrade --quiet "google-cloud-aiplatform[agent-engines,adk]==2.10.0"
```

```bash
gcloud auth application-default login
```

Adapted (not in the official docs): added `http_options=dict(api_version="v1beta1")`, which the deploy step's `types.IdentityType.AGENT_IDENTITY` needs (see the official Agent Identity guide, https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity), so the version does not depend on `GOOGLE_GENAI_API_VERSION` (setup.md).

```python
import vertexai

client = vertexai.Client(
    project="PROJECT_ID",               # Your project ID.
    location="LOCATION",                # Your cloud region.
    http_options=dict(api_version="v1beta1"),
)
```

### Develop the agent

Adapted (not in the official docs): added `timeout=10` to `requests.get` and `response.raise_for_status()` before `response.json()`, so a hung or failing exchange-rate service fails the tool call instead of blocking it or passing an error body to the model as rate data. Also, `currency_date` is checked to be `latest` or a `YYYY-MM-DD` date (`datetime.datetime.strptime(currency_date, "%Y-%m-%d")` raises `ValueError` otherwise) and the parsed date, normalized with `.date().isoformat()` (for example `2023-1-5` becomes `2023-01-05`), is what goes in the URL path, so a model-supplied value cannot point the request at another path or query and the request always uses the `YYYY-MM-DD` form. `currency_from` and `currency_to` are normalized with `.strip().upper()` and must each be three ASCII letters (`len(code) == 3 and code.isascii() and code.isalpha()`, `ValueError` otherwise, as for an invalid date), so the request carries only a single 3-letter currency code in each parameter.
```python
def get_exchange_rate(
    currency_from: str = "USD",
    currency_to: str = "EUR",
    currency_date: str = "latest",
):
    """Retrieves the exchange rate between two currencies on a specified date."""
    import datetime
    import requests

    currency_from = currency_from.strip().upper()
    currency_to = currency_to.strip().upper()
    for code in (currency_from, currency_to):
        if not (len(code) == 3 and code.isascii() and code.isalpha()):
            raise ValueError(f"Invalid currency code: {code!r}")
    if currency_date != "latest":
        currency_date = datetime.datetime.strptime(
            currency_date, "%Y-%m-%d"
        ).date().isoformat()

    response = requests.get(
        f"https://api.frankfurter.app/{currency_date}",
        params={"from": currency_from, "to": currency_to},
        timeout=10,
    )
    response.raise_for_status()
    return response.json()
```

Before you run the next block, `unset GOOGLE_CLOUD_LOCATION` in the shell or set it to the same `LOCATION`: `set_up` keeps an existing value and the model calls use it (not in the official docs; Notes). In a notebook or Python session that is already running, the shell command does not change its environment; set it in Python before the local test instead, for example `os.environ["GOOGLE_CLOUD_LOCATION"] = "LOCATION"` after `import os`.

Adapted (not in the official docs): added `import vertexai` and `vertexai.init(project="PROJECT_ID", location="LOCATION")` before the `AdkApp` is created, because the local `AdkApp` does not use `client` and takes its project and location from the global configuration (Notes).

```python
import vertexai
from google.adk.agents import Agent
from vertexai import agent_engines

vertexai.init(project="PROJECT_ID", location="LOCATION")

agent = Agent(
    model="gemini-3.5-flash",
    name='currency_exchange_agent',
    tools=[get_exchange_rate],
)

app = agent_engines.AdkApp(agent=agent)
```

Before the local test (not in the official docs), enable the API with `gcloud services enable aiplatform.googleapis.com --project=PROJECT_ID`.

Test locally (in-memory sessions):

```python
async for event in app.async_stream_query(
    user_id="USER_ID",
    message="What is the exchange rate from US dollars to SEK today?",
):
    print(event)
```

### Deploy

Before you deploy, make sure the Agent Platform API (`aiplatform.googleapis.com`) is enabled in the project (see the local test step), which needs the `serviceusage.services.enable` permission (Notes), and create the Cloud Storage bucket `gs://BUCKET_NAME` that you pass as `staging_bucket` (steps in [Create a staging bucket](setup.md#create-a-staging-bucket)). The source's Before you begin section shows only the note on the enable permission, not a command; with gcloud, the command shown on other pages of the source is `gcloud services enable aiplatform.googleapis.com`; run it as `gcloud services enable aiplatform.googleapis.com --project=PROJECT_ID` (not in the official docs), so the API is enabled in the `PROJECT_ID` that the SDK client uses. The example sets a unique `gcs_dir_name` per run (`GCS_DIR_NAME`, printed after the deploy), so each run writes its artifacts to `gs://BUCKET_NAME/GCS_DIR_NAME/` instead of the SDK's default `agent_engine/` prefix (`_DEFAULT_GCS_DIR_NAME` in google-cloud-aiplatform 2.10.0), where a later deployment to the same bucket would overwrite them ([Create a staging bucket](setup.md#create-a-staging-bucket)).

Adapted (not in the official docs): `"STAGING_BUCKET"` is written as `"gs://BUCKET_NAME"` (the bucket from [Create a staging bucket](setup.md#create-a-staging-bucket)), because google-cloud-aiplatform 2.10.0 rejects a value without the prefix (Notes). Also, `requirements` pins `google-cloud-aiplatform`, `google-adk` and `cloudpickle` to the locally installed versions (`importlib.metadata.version`), because the agent object is pickled locally and restored in Agent Runtime. Also added `"gcs_dir_name": GCS_DIR_NAME`, a unique folder per run, and `print(GCS_DIR_NAME)` for the clean-up step. The extras are written `agent-engines` (as the package metadata declares; the source writes `agent_engines`).

```python
import uuid
from importlib.metadata import version

from vertexai import types

GCS_DIR_NAME = f"agent-quickstart-{uuid.uuid4().hex}"

remote_agent = client.agent_engines.create(
    agent=app,
    config={
        "requirements": [
            f"google-cloud-aiplatform[agent-engines,adk]=={version('google-cloud-aiplatform')}",
            f"google-adk=={version('google-adk')}",
            f"cloudpickle=={version('cloudpickle')}",
        ],
        "staging_bucket": "gs://BUCKET_NAME",
        "gcs_dir_name": GCS_DIR_NAME,
        "identity_type": types.IdentityType.AGENT_IDENTITY,
    }
)
print(GCS_DIR_NAME)
```

Not in the official docs: the agent object is pickled with your local Python, so run the deployment from a supported Python minor version; the SDK sets the runtime's Python from `python_version` in `config`, which defaults to the local minor version (google-cloud-aiplatform 2.10.0 `CreateAgentEngineConfig.python_version`: "If not specified, it will use the current Python version of the environment. Supported versions: "3.10", "3.11", "3.12", "3.13", "3.14"."), so do not set it to a different version.

### Use the deployed agent

This example is for a single user (not in the official docs). In a shared service, set `user_id` on the server side from the authenticated principal, not from a value the client sends, and use an existing `session_id` only after confirming that the session's `user_id` matches it, and grant the runtime's query permission (such as `aiplatform.reasoningEngines.query`) and the `aiplatform.sessions.*` permissions only to the backend's service identity, not to end users, so that every call goes through this check (see use-an-agent.md in agent-runtime-deploy-manage).

```python
async for event in remote_agent.async_stream_query(
    user_id="USER_ID",
    message="What is the exchange rate from US dollars to SEK today?",
):
    print(event)
```

### Clean up

This deletes the Agent Runtime instance created by the quickstart. `force=True` also deletes its child resources (sessions and memories), such as the session the query above created; without it the call fails with `FAILED_PRECONDITION` while any remain (google-cloud-aiplatform 2.10.0, `vertexai/_genai/types/common.py`). This runtime was created by this quickstart, so `force=True` deletes only its own sessions and memories; do not use `force=True` on a runtime that others use. This cannot be undone.

Adapted (not in the official docs): the source calls `remote_agent.delete(force=True)`, which returns `None` without waiting for the delete operation. The clean-up runs in the same Python session as the deploy step, in step 1a, step 1b and step 2. Step 1a sets `runtime_deleted = False` and `operation_name = None`, reads the bucket and folder of this deployment's staged pickle from `remote_agent.api_resource.spec.package_spec.pickle_object_gcs_uri` into `STAGING_BUCKET` and `STAGING_PREFIX`, stops if the folder is not `GCS_DIR_NAME`, sends the delete request once with `client.agent_engines.delete`, which returns the operation, and only then keeps and prints its name as `operation_name`, so a rerun whose delete request fails leaves `operation_name` unset instead of keeping the previous run's operation. `delete` does not remove the staging bucket or the uploaded artifacts (Notes).

```python
runtime_deleted = False
operation_name = None

# This deployment's staged pickle: gs://BUCKET_NAME/GCS_DIR_NAME/agent_engine.pkl
pickle_uri = remote_agent.api_resource.spec.package_spec.pickle_object_gcs_uri
STAGING_BUCKET, _, object_name = pickle_uri.removeprefix("gs://").partition("/")
STAGING_PREFIX = object_name.rpartition("/")[0] + "/"
if STAGING_PREFIX != f"{GCS_DIR_NAME}/":
    raise ValueError("The staged files are not in this run's GCS_DIR_NAME; nothing deleted")

operation = client.agent_engines.delete(name=remote_agent.api_resource.name, force=True)
operation_name = operation.name
print(operation_name)
```

Step 1b waits for that operation: it requests `operation_name` from `LOCATION`-aiplatform.googleapis.com (the `LOCATION` set for this quickstart) until it is done, as in Wait for the operation on manage-deployed-agents.md in agent-runtime-deploy-manage, stopping if it has `error`, or with the operation name if it is not done after 10 minutes (`deadline`). Only when the operation is done without `error` does it set `runtime_deleted = True`, which step 2 checks. If step 1b times out or a request fails transiently, run step 1b again in the same session, not step 1a: the delete request has already been sent.

Adapted (not in the official docs): waits for the delete operation that step 1a started, and stops if step 1a did not set `operation_name` (Notes).

```python
import time

import google.auth
from google.auth.transport.requests import AuthorizedSession

if not globals().get("operation_name"):
    raise RuntimeError("Step 1a did not send a delete request; run step 1a first")

credentials, _ = google.auth.default(scopes=["https://www.googleapis.com/auth/cloud-platform"])
session = AuthorizedSession(credentials)
url = f"https://LOCATION-aiplatform.googleapis.com/v1/{operation_name}?fields=name,done,error"
deadline = time.monotonic() + 600
while True:
    response = session.get(url, timeout=30)
    response.raise_for_status()
    op = response.json()
    if op.get("done"):
        break
    if time.monotonic() > deadline:
        raise RuntimeError(f"The delete operation {operation_name} is not done after 10 minutes; staged files kept")
    time.sleep(10)
if "error" in op:
    raise RuntimeError(f"The delete operation failed, staged files kept: {op['error']}")
runtime_deleted = True
```

Step 2 runs only after step 1b finished without an exception: step 1b sets `runtime_deleted = True` only after the delete operation is done without `error`, and step 2 stops before deleting anything if it is not set. It deletes the objects under `STAGING_PREFIX` in `STAGING_BUCKET`, the values step 1a keeps in memory, and does not use the runtime, so if it stops partway (for example, a missing permission or a transient error), run step 2 again in the same session; do not run step 1a again, because the delete request has already been sent. Each run lists only the objects that are left, so the objects of other deployments in a shared bucket, which are not under this folder, are not touched.

Prerequisite for step 2 (not in the official docs): the staging bucket must not have Object Versioning enabled. Check it with `gcloud storage buckets describe gs://BUCKET_NAME --format="default(versioning_enabled)"` (the Cloud Storage "Use Object Versioning" page; the response is `null` when it is not enabled and shows `enabled: true` when it is). With Object Versioning, "each time a live object version is replaced or deleted, that version becomes a noncurrent version", and `list_blobs` returns noncurrent versions only with `versions=True` ("Whether object versions should be returned as separate blobs", google-cloud-storage 3.17.1), so step 2 would leave them in the bucket. This page does not remove noncurrent versions; use a staging bucket without Object Versioning (https://docs.cloud.google.com/storage/docs/using-object-versioning).

Soft delete (not in the official docs for this quickstart): "Soft delete is enabled by default for all buckets that support it, with a default retention duration of 7 days", and "Soft-deleted objects continue to accrue storage charges until their retention period expires and they're permanently deleted" (https://docs.cloud.google.com/storage/docs/soft-delete). So after step 2 the staged pickle and dependency files are gone from a normal listing (`list_blobs` returns soft-deleted objects only with `soft_deleted=True`, google-cloud-storage 3.17.1), but they can still be restored and are billed until the retention ends. Check the bucket's policy with `gcloud storage buckets describe gs://BUCKET_NAME --format="default(soft_delete_policy)"` (https://docs.cloud.google.com/storage/docs/use-soft-delete). If that matters and the bucket is used only by this quickstart, disable soft delete before step 2 with `gcloud storage buckets update --clear-soft-delete gs://BUCKET_NAME` (https://docs.cloud.google.com/storage/docs/disable-soft-delete); that page says objects already soft-deleted at that time "are retained until the previously applied retention duration expires", and that afterwards "Cloud Storage doesn't retain newly deleted objects".

Adapted (not in the official docs): deletes the staged files of this deployment with google-cloud-storage, only if step 1b set `runtime_deleted` (Notes).

```python
from google.cloud import storage

if not globals().get("runtime_deleted"):
    raise RuntimeError("Step 1b did not confirm the runtime deletion; staged files kept")

storage_client = storage.Client(project="PROJECT_ID")
for blob in storage_client.list_blobs(STAGING_BUCKET, prefix=STAGING_PREFIX):
    blob.delete()
```

Not in the official docs: if you lose the Python session before step 2 has finished, this page gives no automatic way to resume. Check that the delete operation is done without `error` with the operation name that step 1a printed (Wait for the operation on manage-deployed-agents.md in agent-runtime-deploy-manage). Then list the bucket with `gcloud storage ls gs://BUCKET_NAME/`, confirm which folder belongs to this deployment (the `GCS_DIR_NAME` that the deploy step printed), and delete that folder by hand; this page does not give a command for that.

Only if you created the bucket for this quickstart and nothing else uses it: after the folder above is deleted, delete the bucket. `buckets.delete` "Deletes an empty bucket." (Discovery `storage.v1`), so the command fails if any object is left, instead of deleting it; the gcloud 593.0.0 help of `gcloud storage buckets delete` does not state this.

Adapted (not in the official docs): the source has no command to delete the staging bucket.

```bash
gcloud storage buckets delete gs://BUCKET_NAME
```

## Notes

- `PROJECT_ID`: Google Cloud project ID under which you develop and deploy agents.
- `LOCATION`: One of the supported regions for Agent Runtime.
- `USER_ID`: User-defined ID with a character limit of 128.
- `BUCKET_NAME`: the staging bucket name; `staging_bucket` takes it prefixed by `gs://`.
- Required roles:
  - `roles/aiplatform.user`: Agent Platform User. It doesn't include Sessions or Memory Bank permissions; to access sessions directly, also get `roles/aiplatform.sessionUser` (from the runtime setup page, retrieved 2026-12-24; see setup.md).
  - `roles/storage.admin`: Storage Admin, on the project, to create the staging bucket. To deploy into an existing bucket, a role on that bucket with `storage.buckets.get`, `storage.objects.create` and `storage.objects.delete` (such as `roles/storage.legacyBucketWriter`) is enough; see [Create a staging bucket](setup.md#create-a-staging-bucket). The clean-up step 2 also needs `storage.objects.list` for `list_blobs` and `storage.objects.delete` for `blob.delete()`: the JSON API pages say "The authenticated user must have the `storage.objects.list` IAM permission to use this method" (objects.list, https://docs.cloud.google.com/storage/docs/json_api/v1/objects/list) and "The authenticated user must have the `storage.objects.delete` IAM permission to use this method" (objects.delete, https://docs.cloud.google.com/storage/docs/json_api/v1/objects/delete); `roles/storage.legacyBucketWriter` contains `storage.objects.list` as well (https://docs.cloud.google.com/iam/docs/roles-permissions/storage), but a custom role with only the three permissions above does not. Grant a bucket-wide write role such as `roles/storage.legacyBucketWriter` only on a staging bucket dedicated to one deployment or to principals who are all equally trusted (not in the official docs): it lets the principal overwrite or delete every object in the bucket; `gcs_dir_name` only separates object names and is not a permission boundary; and the runtime is deployed from the staged files, because the SDK sets the Cloud Storage URIs of "the pickled python object", the `requirements.txt` file and "the dependency files in tar.gz format" in the package spec (Discovery `aiplatform.v1` `ReasoningEngineSpecPackageSpec`; google-cloud-agentplatform 2.10.0 `_set_package_spec`). A principal that can write to the bucket can therefore change the code that another deployment's runtime loads. Not in the official docs: of Storage Admin, creating the bucket needs only `storage.buckets.create`; alternatively, an administrator can create the staging bucket and grant you a role on that bucket only, instead of project-wide Storage Admin. `roles/storage.objectAdmin` alone is not enough, because it lacks `storage.buckets.get` (https://docs.cloud.google.com/iam/docs/roles-permissions/storage, retrieved 2026-11-14).
  - `roles/serviceusage.serviceUsageAdmin`: Only if you lack `serviceusage.services.enable` to enable APIs.
- Top-level `async for` (as the source writes it) runs in a notebook such as Colab, which the source covers for authentication; in a plain Python script, put them inside an `async def` function and run it with `asyncio.run(...)`.
- Deploying an ADK agent automatically generates a managed session resource; it is deleted together with the agent in the clean-up step.
- Adapted from the official docs: added two cleanups, which the source omits: deleting this deployment's folder (in the Python clean-up after the delete operation is done, in the same session), then `gcloud storage buckets delete`, which deletes only an empty bucket, for a bucket created only for this quickstart.
- `delete(force=True)` is destructive and irreversible; try the quickstart in a disposable project first.
- `roles/storage.admin` grants full control of Cloud Storage buckets and objects in the project. The source says "ask your administrator to grant you the following IAM roles on your project" and lists Agent Platform User (`roles/aiplatform.user`) and Storage Admin (`roles/storage.admin`); the bucket-level alternative is not in the source (see setup.md for the SDK staging operations it is based on).
- Adapted from the official docs: the source writes `pip install --upgrade --quiet google-cloud-aiplatform[agent_engines,adk]>=1.112` unquoted.
- The source also links alternative quickstarts: the ADK quickstart (runs entirely locally) and the Agent Starter Pack (production-ready agent templates).
- The source also shows Colab and Cloud Shell authentication (Cloud Shell needs no action).
- Corrected from the official docs: `get_exchange_rate` called `requests.get(f"https://api.frankfurter.app/{currency_date}", params={"from": currency_from, "to": currency_to})` with no timeout and returned `response.json()` without checking the HTTP status.
- Corrected from the official docs: `get_exchange_rate` put `currency_date` into the URL path (`f"https://api.frankfurter.app/{currency_date}"`) without checking it.
- Corrected from the official docs: `get_exchange_rate` put the model-supplied `currency_date` in the URL as given; the example validates it with `strptime("%Y-%m-%d")`, which also accepts dates without zero padding such as `2023-1-5`, so it sends the normalized `date().isoformat()` value.
- Corrected from the official docs: the client was `vertexai.Client(project="PROJECT_ID", location="LOCATION")` without `http_options`; `vertexai.Client` takes `http_options` in google-cloud-aiplatform 2.10.0 (`vertexai/_genai/client.py`).
- Local `AdkApp` settings (google-cloud-aiplatform 2.10.0): `AdkApp.__init__` (`vertexai/agent_engines/templates/adk.py`) stores `initializer.global_config.project` and `.location`. Without `vertexai.init(project=..., location=...)`, `initializer.py` resolves the project from `GOOGLE_CLOUD_PROJECT` / `CLOUD_ML_PROJECT_ID` or `google.auth.default()` and the location from `GOOGLE_CLOUD_REGION` / `CLOUD_ML_REGION`, else `us-central1`; it does not read `GOOGLE_CLOUD_LOCATION`. `set_up` then sets `GOOGLE_CLOUD_PROJECT` to the stored project, sets `GOOGLE_CLOUD_LOCATION` to the stored location only if it is not set yet, and sets `GOOGLE_GENAI_USE_VERTEXAI` and `GOOGLE_GENAI_USE_ENTERPRISE` to `"1"`, so model calls go to Agent Platform. google-genai 3.6.1 reads those four variables (`_api_client.py`). `vertexai.init` is `google.cloud.aiplatform.init` (keyword arguments `project`, `location`).
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/build/runtime/quickstart-adk (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the deploy `config` had no `gcs_dir_name`; it now sets a unique `GCS_DIR_NAME` per run. `AgentEngineConfig.gcs_dir_name` is "The GCS bucket directory under `staging_bucket` to use for staging the artifacts needed." (google-cloud-aiplatform 2.10.0 `vertexai/_genai/types/common.py`), and `create` passes `config.gcs_dir_name` to the staging step (`vertexai/_genai/agent_engines.py`).
- Adapted from the official docs: `requirements` was `["google-cloud-aiplatform[agent_engines,adk]"]` without versions; it now pins `google-cloud-aiplatform`, `google-adk` and `cloudpickle` to the local versions. The SDK accepts a list of strings (`requirements`: "an ordered list of strings corresponding to each line of the requirements file", `google-cloud-aiplatform` 2.10.0 `vertexai/_genai/types/common.py`), and the deploy configuration page says "Pin your package versions for reproducible builds."
- Adapted from the official docs: the `AdkApp` example started at `from google.adk.agents import Agent` and did not call `vertexai.init`.
- Adapted from the official docs: the source writes `"staging_bucket": "STAGING_BUCKET"` (defined as "Cloud Storage bucket prefixed by `gs://`"). In google-cloud-aiplatform 2.10.0, `client.agent_engines.create` calls `_validate_staging_bucket_or_raise` (`vertexai/_genai/_agent_engines_utils.py`), which raises `ValueError` unless the value starts with `gs://`.
- Corrected from the official docs: `get_exchange_rate` passed the model-supplied `currency_from` and `currency_to` to the request unchecked, although the create-an-adk-agent docstring describes each as "(3-letter currency code)"; the example normalizes them with `.strip().upper()` and raises `ValueError` unless each is three ASCII letters.
- Role scope (not in the official docs): the roles on this page are granted on the project unless stated otherwise, and project-level grants apply to all resources in the project.

- Adapted from the official docs: the extras are written `agent-engines`, as the google-cloud-aiplatform 2.10.0 package metadata declares them (`Provides-Extra: agent-engines`); the source writes `agent_engines`. pip normalizes extra names (PEP 685; pip 25.0.1 applies `canonicalize_name` to requested extras in `pip/_internal/resolution/resolvelib/requirements.py`), so both spellings install the same packages.
- Adapted from the official docs: the clean-up uses `client.agent_engines.delete(name=..., force=True)` instead of the source's `remote_agent.delete(force=True)`. In google-cloud-aiplatform 2.10.0, `AgentEngines.delete` (`vertexai/_genai/agent_engines.py`) logs "Started AgentEngine delete operation" and returns `DeleteAgentEngineOperation` (fields `name`, `metadata`, `done`, `error`) without waiting, `DeleteAgentEngineConfig` has only `http_options` (no wait option), and the agent object's `delete` (`vertexai/_genai/types/common.py`) calls it and returns `None`. The Python clean-up (steps 1a, 1b and 2) uses only these APIs: `ReasoningEngineSpecPackageSpec.pickle_object_gcs_uri`, which `AgentEngines._set_package_spec` sets to `"{}/{}/{}".format(staging_bucket, gcs_dir_name, _BLOB_FILENAME)` with `_BLOB_FILENAME = "agent_engine.pkl"` (google-cloud-aiplatform 2.10.0); `google.auth.default` and `google.auth.transport.requests.AuthorizedSession` (google-auth 2.63.0); and `storage.Client.list_blobs(bucket_or_name, ..., prefix=...)` ("Prefix used to filter blobs.") and `Blob.delete` ("Deletes a blob from Cloud Storage.") from google-cloud-storage 3.17.1. google-cloud-aiplatform 2.10.0 requires `google-auth<3.0.0,>=2.47.0` and `google-cloud-storage<4.0.0` (`>=1.32.0` before Python 3.13, `>=3.10.0` from 3.13), so no package is added. The prefix ends with `/`, so a folder whose name starts with this one (such as `GCS_DIR_NAME` plus more characters) is not matched.
## Related

- [setup.md](./setup.md)
- [create-an-adk-agent.md](./create-an-adk-agent.md)
- [runtime.md](./runtime.md)
