---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/a2a-protocol
---

# Deploy a remote sub-agent for A2A

Custom remote agents can be deployed on Google Cloud services to act as sub-agents for CX Agent Studio A2A Protocol tools. This page covers hosting an Agent Development Kit (ADK) agent on Cloud Run and on Agent Runtime (formerly Vertex AI Agent Engine). It belongs to the A2A Protocol tools page.

## Signature / Usage

### Deploy to Cloud Run

Create a `Dockerfile` in your agent project directory:

Not in the official docs: the Dockerfile's `CMD` runs `python -m app.a2a_rest_server`, but the official docs do not show `app/a2a_rest_server.py` or say which sample provides it. Supply a module there that serves the A2A app on Cloud Run's port (the container contract: "The ingress container within an instance must listen for requests on `0.0.0.0` on the port to which requests are sent."; `PORT` is "The port your HTTP server should listen on."), or use the `to_a2a()` app on [a2a-pass-through.md](./a2a-pass-through.md#configure-an-adk-remote-agent-for-token-streaming-to_a2a) with the streaming `CMD` shown below.

Adapted (not in the official docs): the source's two `RUN pip install` lines (`-r requirements.txt`, then the `google-adk` and `a2a-sdk` pins) are merged into one, so pip resolves the app's requirements and the pins together and the build fails on a conflict instead of a later install replacing a version that `requirements.txt` needs; the Agent Runtime install below does the same. `COPY . .` became `COPY app ./app`, so the image gets only the `app` package that `CMD` runs (`python -m app.a2a_rest_server`) besides `pyproject.toml` and `requirements.txt`. `COPY app ./app` copies everything under `app/` that is in the build context, so files such as `app/key.json` or `app/.env` stay out of the image only if they are kept out of the context: with `gcloud run deploy --source`, by the `.gcloudignore` below (it decides what is uploaded); with a local `docker build`, by the `.dockerignore` below (the `.gcloudignore` does not apply there).

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt "google-adk[a2a]==1.32.0" "a2a-sdk[all]==0.3.26"

COPY app ./app

ENV PORT=8080
ENV PYTHONUNBUFFERED=1

EXPOSE 8080

CMD ["python", "-m", "app.a2a_rest_server"]
```

Not in the official docs: `gcloud run deploy --source=.` uploads the directory to build it. The GA help says that for a local directory it "skips the files specified in the --ignore-file. If --ignore-file is not specified, use .gcloudignore file", and `gcloud topic gcloudignore` says "If multiple patterns match the file name, the last matching pattern takes precedence." Before you deploy, add a `.gcloudignore` in the same directory that uploads only the files the build needs, and check the list by running `gcloud meta list-files-for-upload .` in that directory (`gcloud topic gcloudignore`: "To display files that will be uploaded run: gcloud meta list-files-for-upload"). Read the whole list, including every file under `app/`, before you deploy. The `.gcloudignore` below uploads only `.py` files under `app/`; if the app needs other files there (for example data files), add each one explicitly with a `!/app/PATH` line and check the list again. What is uploaded is the build context, which you check with that list before you deploy. What goes into the image is set by the `COPY` lines: `COPY app ./app` copies only what was uploaded under `app/`, `COPY pyproject.toml requirements.txt ./` copies those two files, and the `Dockerfile` itself is used for the build.

Adapted (not in the official docs): an allowlist `.gcloudignore` in the gitignore syntax that `gcloud topic gcloudignore` describes, for the files this page's Dockerfile uses: the top-level `Dockerfile`, `pyproject.toml` and `requirements.txt`, and only the `.py` files under `app/` (`/app/**` ignores everything in `app/`, `!/app/**/` keeps its subdirectories so they can be searched, and `!/app/**/*.py` takes the Python files back). Checked with gcloud 593.0.0 `gcloud meta list-files-for-upload .` in a test directory: it listed `Dockerfile`, `pyproject.toml`, `requirements.txt`, `app/__init__.py`, `app/a2a_rest_server.py`, `app/sub/__init__.py`, `app/sub/x.py` and `app/sub/.hidden.py`, and left out `.env`, `key.json`, `README.md`, `.git/`, `app/.env`, `app/.env.local`, `app/key.json`, `app/data.json` and `app/__pycache__/`.

```text
/*
!/Dockerfile
!/pyproject.toml
!/requirements.txt
!/app/
/app/**
!/app/**/
!/app/**/*.py
```

Not in the official docs: for a local `docker build` of the same directory, add a `.dockerignore` with the same allowlist. The Docker build context reference says "Leading and trailing slashes in ignore patterns are disregarded", that "Docker also supports a special wildcard string `**` that matches any number of directories (including zero)", that "You can prepend lines with a `!` (exclamation mark) to make exceptions to exclusions", and that "the last line of the `.dockerignore` that matches a particular file determines whether it's included or excluded." Before a local `docker build`, list `app/` with `find app requirements.txt -ls` (the listing under "Deploy to Agent Runtime") and check it for any directory (type `d`) whose name ends in `.py`: the `.dockerignore` pattern `!app/**/*.py` also matches such a directory, so its contents, such as an `.env` file, would enter the build context and `COPY app ./app`. If one exists, stop, and rename it or build from a context that contains only the files you have verified. (With the `.gcloudignore` above, gcloud 593.0.0 `gcloud meta list-files-for-upload .` did not list `app/assets.py/.env` or `app/assets.py/data.bin` in the same layout.)

Adapted (not in the official docs): a `.dockerignore` allowlist that matches the `.gcloudignore` above: exclude everything, then take back `Dockerfile`, `pyproject.toml`, `requirements.txt` and the `.py` files under `app/`. Checked with Docker 29.9.3 and buildx v0.38.1: a test build (`FROM scratch`, `COPY . /ctx`, `--output type=local`) of a directory with `app/key.json`, `app/.env`, `app/.env.local`, `app/data.json`, `app/__pycache__/`, `.env`, `key.json`, `README.md` and `.git/` produced only `pyproject.toml`, `requirements.txt`, `app/__init__.py`, `app/a2a_rest_server.py`, `app/sub/__init__.py`, `app/sub/x.py` and `app/sub/.hidden.py`. `!app/**/*.py` also matches a directory whose name ends in `.py`, and Docker then includes its contents (in the same test, `app/assets.py/.env` and `app/assets.py/data.bin` were included); see the stop condition above.

```text
*
!Dockerfile
!pyproject.toml
!requirements.txt
!app/**/*.py
```

Deploy the container to Cloud Run:

Not in the official docs: deploy only if you have confirmed that only the principals you intend can invoke the service (`run.routes.invoke`): count bindings on the service, bindings inherited from the project, folders and organization, conditional bindings, and every principal that can impersonate a service account that is allowed to invoke it (the impersonation page: "Impersonating a service account lets an authenticated principal access whatever the service account can access."). Run this sample only in a dedicated test project where no one else and no automation creates Cloud Run services, because `gcloud run deploy` updates an existing service with the same name; later deploys, such as the second pass that sets `SERVICE_HOST` on [a2a-pass-through.md](./a2a-pass-through.md#configure-an-adk-remote-agent-for-token-streaming-to_a2a), go only to the test service you created there. This page gives no procedure to verify that; see Cloud Run access control (https://docs.cloud.google.com/run/docs/securing/managing-access), Policy Analyzer (https://docs.cloud.google.com/policy-intelligence/docs/analyze-iam-policies) and service account impersonation (https://docs.cloud.google.com/iam/docs/service-account-impersonation). If you cannot confirm it, do not deploy.

Adapted (not in the official docs): `--service-account=AGENT_SA_EMAIL` (a runtime service account granted only the permissions the agent needs; GA help: `--service-account` "represents the identity of the running revision, and determines what permissions the revision has."), `--no-allow-unauthenticated` and `--invoker-iam-check` are added. `--max-instances=1` is added for testing (GA help: "The maximum number of container instances for this Revision to run or 'default' to remove."), because the `to_a2a()` samples keep sessions in memory; it caps the instances of the deployed revision only. GA `gcloud run deploy` help (gcloud 593.0.0): "Use --allow-unauthenticated to enable and --no-allow-unauthenticated to disable." and "Use --invoker-iam-check to enable and --no-invoker-iam-check to disable."

```bash
gcloud run deploy my-adk-agent \
  --project=PROJECT_ID \
  --region=us-central1 \
  --source=. \
  --service-account=AGENT_SA_EMAIL \
  --memory=4Gi \
  --no-cpu-throttling \
  --no-allow-unauthenticated \
  --invoker-iam-check \
  --max-instances=1
```

Not in the official docs: if the agent calls Gemini models through Agent Platform (as the streaming example on [a2a-pass-through.md](./a2a-pass-through.md#configure-an-adk-remote-agent-for-token-streaming-to_a2a) does with `gemini-2.5-flash`), the container needs the backend, project and location, and the runtime service account needs access; the source's deploy command sets neither. The ADK Cloud Run page deploys with `--set-env-vars="GOOGLE_CLOUD_PROJECT=$GOOGLE_CLOUD_PROJECT,GOOGLE_CLOUD_LOCATION=$GOOGLE_CLOUD_LOCATION,GOOGLE_GENAI_USE_ENTERPRISE=$GOOGLE_GENAI_USE_ENTERPRISE"` (with `GOOGLE_GENAI_USE_ENTERPRISE=True`), so add `--update-env-vars=GOOGLE_CLOUD_PROJECT=PROJECT_ID,GOOGLE_CLOUD_LOCATION=LOCATION,GOOGLE_GENAI_USE_ENTERPRISE=True` to the agent's deploy command (`--update-env-vars`, not the ADK page's `--set-env-vars`: the GA `gcloud run deploy` help says `--set-env-vars` sets the variables after "All existing environment variables will be removed first", which would drop variables an existing service already uses, while `--update-env-vars` is a "List of key-value pairs to set as environment variables" without removing others), where `LOCATION` is a location where your model is available (not stated on this page). The ADK page on connecting to Google Cloud says "`GOOGLE_GENAI_USE_ENTERPRISE` was previously `GOOGLE_GENAI_USE_VERTEXAI`" and "If you set `GOOGLE_GENAI_USE_ENTERPRISE` and your agent does not connect to Agent Platform, you're on an older ADK version. Use `GOOGLE_GENAI_USE_VERTEXAI` instead"; it does not say which ADK versions are older, so with the source's `google-adk[a2a]==1.32.0`, check which name your version reads. The same page says to create a service account and "grant it the `Agent Platform User` role" (`roles/aiplatform.user`); grant it to `AGENT_SA_EMAIL`.

Then grant the `roles/run.invoker` role on the Cloud Run service to your calling project's CX Agent Studio service agent (`service-PROJECT_NUMBER@gcp-sa-ces.iam.gserviceaccount.com`; not in the official docs: grant it to that service agent only), and attach the Cloud Run service URL as described in [Configure an A2A Protocol tool](https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/a2a-protocol#configure-the-a2a-tool).

Not in the official docs: to run the token-streaming executor on [a2a-pass-through.md](./a2a-pass-through.md#configure-an-adk-remote-agent-for-token-streaming-to_a2a) on Cloud Run, change the Dockerfile at the top of this section before you run the deploy command: replace `"google-adk[a2a]==1.32.0"` in the Dockerfile's `RUN pip install` line with `"google-adk[a2a]==2.15.0"` (keep `-r requirements.txt` in the same line, so the app's requirements are resolved with it) (see that page for the combination and what was checked). That example only builds the app (`app = to_a2a(...)` returns a Starlette application) and does not start a server, so `python -m app.a2a_rest_server` would exit without listening. If you save it as `app/a2a_rest_server.py`, start it with uvicorn instead: the `to_a2a()` docstring in `google-adk` 2.15.0 says "A Starlette application that can be run with uvicorn" and "Then run with: uvicorn module:app --host localhost --port 8000", and `uvicorn>=0.34,<1` is a core `Requires-Dist` of `google-adk` 2.15.0. `google-adk` 2.15.0 needs Python 3.11 or later (`Requires-Python: >=3.11`), which the Dockerfile's `python:3.11-slim` base image meets. Cloud Run passes the port in `PORT`; the Dockerfile reference says "Using the exec form doesn't automatically invoke a command shell. This means that normal shell processing, such as variable substitution, doesn't happen.", so the command runs `sh -c` to expand it.

Not in the official docs: `--max-instances=1` in the deploy command caps the instances of this revision only (the help says "for this Revision"); if traffic is split across revisions, turns can still reach different processes. To try the in-memory sample, deploy it as a dedicated test service and confirm in the service's traffic settings that 100% of the traffic goes to the revision you just deployed (the `gcloud run deploy` help does not state how a new revision receives traffic by default). A restart still loses the in-memory sessions, and for multi-instance or restart-surviving conversations a shared persistent session store is needed (see the session stop condition on [a2a-pass-through.md](./a2a-pass-through.md#configure-an-adk-remote-agent-for-token-streaming-to_a2a)).

Adapted (not in the official docs): the Dockerfile's `CMD` for the streaming example, built from the `to_a2a()` docstring's uvicorn command with `--host 0.0.0.0` (the address the source's examples bind) and `--port "${PORT}"`, run through `sh -c` as the Dockerfile reference describes for variable substitution; `exec` makes uvicorn the main process.

```dockerfile
CMD ["sh", "-c", "exec uvicorn app.a2a_rest_server:app --host 0.0.0.0 --port \"${PORT}\""]
```

Not in the official docs: this Dockerfile pins `a2a-sdk[all]==0.3.26`, so in the agent card set `protocolVersion` to `"0.3"` (`"0.3"` for `a2a-sdk` 0.3.x, and `"1.0"` for `a2a-sdk` 1.0 or later), as in the second agent card on [a2a-protocol.md](./a2a-protocol.md) (the first card, as the source writes it, uses `"1.0"`). Choose `protocolBinding` by the routes your server mounts: the only server this page configures concretely is the `to_a2a()` app, which needs `JSONRPC` (below); that second card uses `"HTTP+JSON"`, which needs a server that implements the REST routes (`POST BASE_URL/v1/message:send`); for the token-streaming example built with `to_a2a()`, which "mounts JSON-RPC routes by default" (source), use `"protocolBinding": "JSONRPC"` with `"protocolVersion": "0.3"`, as in the create example on [a2a-pass-through.md](./a2a-pass-through.md). The source does not say which routes `app.a2a_rest_server` mounts. With `"0.3"`, the request path or method depends on `protocolBinding`: for `HTTP+JSON` it is `POST BASE_URL/v1/message:send` (`POST BASE_URL/v1/message:stream` with streaming), for `JSONRPC` it is `"method": "message/send"` (`"method": "message/stream"`); see [Transport and endpoint mapping](./a2a-pass-through.md#transport-and-endpoint-mapping) on a2a-pass-through.md.

### Deploy to Agent Runtime (Vertex AI Agent Engine)

Define your dependencies in `requirements.txt`:

```text
a2a-sdk==0.3.26
google-adk[a2a]>=1.15.0,<2.0.0
```

Not in the official docs: keep this `requirements.txt` as it is for Agent Runtime. The token-streaming example on [a2a-pass-through.md](./a2a-pass-through.md#configure-an-adk-remote-agent-for-token-streaming-to_a2a) is for Cloud Run only. It builds a Starlette `app` with `to_a2a()`, while the Agent Runtime deploy script below imports `agent_runtime` from `app.agent_runtime_app` and calls `agent_runtime.register_operations()`, which that example does not provide; the official docs give no Agent Runtime entry point for it.

Not in the official docs: the deploy script below needs the Vertex AI SDK (`google-cloud-aiplatform`, which provides `vertexai.Client` and `vertexai.agent_engines`) and the app's own dependencies in the environment that runs it, because it imports `app.agent_runtime_app` locally and calls `register_operations()` before anything is uploaded. The source does not say which version of the SDK to use. Install both into one virtual environment (Python 3.10 or later; the package's `Requires-Python: >=3.10`) in the agent project directory, before you copy the files below. Every `google-adk` release from 1.15.0 to 1.39.1 on PyPI requires `google-cloud-aiplatform[agent-engines]` below 2 (1.32.0: `>=1.148.1,<2`), so `google-cloud-aiplatform` 2.x and this `requirements.txt` cannot be installed together: `pip install --dry-run` (pip in Python 3.12) with `google-cloud-aiplatform==2.10.0`, `a2a-sdk==0.3.26` and `google-adk[a2a]>=1.15.0,<2.0.0` ends with "ResolutionImpossible". With `google-cloud-aiplatform[agent-engines]==1.165.1` the same dry-run resolves (to `google-adk` 1.39.1). `google-cloud-aiplatform` 1.165.1 has `vertexai.Client`, `client.agent_engines.create` and the private helper `_generate_class_methods_spec_or_raise` (see Notes).

Adapted (not in the official docs): installs `google-cloud-aiplatform[agent-engines]==1.165.1` together with the deployment's `requirements.txt` (`-r requirements.txt`), in the same `pip install` form the source's Dockerfile uses, so pip resolves both in one step.

```bash
python3 -m pip install "google-cloud-aiplatform[agent-engines]==1.165.1" -r requirements.txt
```

Not in the official docs: the script sends `source_packages` (`app` and `requirements.txt`) to Agent Runtime. In `google-cloud-aiplatform` 1.165.1 (and 2.10.0), `_create_base64_encoded_tarball` (`vertexai/_genai/_agent_engines_utils.py`) adds each entry with `tar.add(file)`, which includes every file under `app`, also hidden ones, and rejects a path outside the current directory. The Cloud Run `.gcloudignore` above does not apply here. So the deploy uploads everything under `app/` recursively: list it with the command below. Only regular files (`-` as the first character of the type and permissions column) and directories (`d`) are allowed; if the listing shows any other entry type (a symbolic link `l`, a FIFO `p`, a socket `s`, a device `b` or `c`) or any file you do not intend to upload (`.env` files, keys or any other file), stop and remove it from `app/`. Do not run the deploy script until the listing shows only the files you intend to upload; nothing below blocks the upload automatically.

Adapted (not in the official docs): one listing of every `source_packages` entry, for you to read before the deploy. `find ... -ls` prints every entry, hidden files such as `app/.env` included, with its type in the first character of the permissions column, so symbolic links, which Python's `tarfile` would add as links ("If dereference is False, add symbolic and hard links to the archive."), FIFOs and other special files show up too. The command only lists; it does not stop the deploy.

```bash
find app requirements.txt -ls
```

Deploy the engine using the Vertex AI SDK:

Not in the official docs: run the script below with `PYTHONDONTWRITEBYTECODE=1` set (or with `python -B`), so that importing `app.agent_runtime_app` does not write `__pycache__` files into `app/` after the `find` check, and do not change `app/` after the final `find` check; if anything under `app/` changed, run the `find` commands again.

Adapted (not in the official docs): the source's `"env_vars": {"GOOGLE_CLOUD_LOCATION": "us-central1"}` is removed from `agent_config`, because the Agent Runtime deployment page says not to set `GOOGLE_CLOUD_LOCATION`; the location comes from `vertexai.Client(project="PROJECT_ID", location="us-central1")` in the same script.

```python
import os
import sys
from google.protobuf import json_format
import vertexai
from vertexai.agent_engines import _agent_engines

sys.path.append("./")
from app.agent_runtime_app import agent_runtime

client = vertexai.Client(project="PROJECT_ID", location="us-central1")

ops = agent_runtime.register_operations()
class_methods_proto = _agent_engines._generate_class_methods_spec_or_raise(
    agent_engine=agent_runtime,
    operations=ops
)
class_methods_list = [
    json_format.MessageToDict(cm, preserving_proto_field_name=True)
    for cm in class_methods_proto
]

agent_config = {
    "entrypoint_module": "app.agent_runtime_app",
    "entrypoint_object": "agent_runtime",
    "source_packages": ["app", "requirements.txt"],
    "requirements_file": "requirements.txt",
    "class_methods": class_methods_list,
    "agent_framework": "google-adk",
    "min_instances": 1,
    "max_instances": 10,
    "resource_limits": {"cpu": "4", "memory": "8Gi"},
}

engine = client.agent_engines.create(config=agent_config)
print(f"Deployed Engine Resource Name: {engine.api_resource.name}")
```

Then grant the `roles/aiplatform.user` role on the target project to your calling project's CX Agent Studio service agent, and attach the Agent Engine endpoint as described in [Configure an A2A Protocol tool](https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/a2a-protocol#configure-the-a2a-tool). Not in the official docs: this grant covers every Vertex AI resource in the target project, so use a project dedicated to the remote agent; the source does not say which permissions the service agent needs on the engine or whether a grant on the engine alone is enough, so the page keeps the source's project grant.

## Notes

- Adapted from the official docs: the source's `gcloud run deploy` command has no `--allow-unauthenticated`, and leaving that flag out is not documented to remove an existing unauthenticated binding on a redeploy; the page adds `--no-allow-unauthenticated` and `--invoker-iam-check`. Grant `roles/run.invoker` on the service only to the calling project's CX Agent Studio service agent, `service-PROJECT_NUMBER@gcp-sa-ces.iam.gserviceaccount.com` (the outbound identity on the A2A Protocol tools page; `PROJECT_NUMBER` is the calling project's number), and not to `allUsers`, `allAuthenticatedUsers` or other principals. Do not make the service public. `--no-allow-unauthenticated` handles only `allUsers` (gcloud 593.0.0 `command_lib/run/serverless_operations.py`: `ALLOW_UNAUTH_POLICY_BINDING_MEMBER = 'allUsers'`), so the page states, before the deploy, that only intended principals may invoke the service and gives no verification procedure (not in the official docs). `--no-cpu-throttling`, `--memory` and `--source` exist in GA `gcloud run deploy` (gcloud 593.0.0).
- Adapted from the official docs: the source's Dockerfile copies the whole build context (`COPY . .`) and deploys with `--source=.`; the page copies only `app` and adds an allowlist `.gcloudignore`, checked with `gcloud meta list-files-for-upload`. With `gcloud run deploy --source`, that `.gcloudignore` decides what is uploaded; for a local `docker build`, the page adds a `.dockerignore` with the same allowlist, checked with a buildx test build. The `.gcloudignore` uploads only the `.py` files under `app/`, so other files there, such as `app/key.json` or `app/.env.local`, are not uploaded or copied; a file in `app/` whose name ends in `.py` still is, so keep secrets out of `app/`. For a local `docker build`, the `.gcloudignore` does not apply; the page adds a `.dockerignore` with the same allowlist for that case.
- Adapted from the official docs: the deploy command passes `--service-account=AGENT_SA_EMAIL`, a runtime service account granted only what the agent needs, instead of the default runtime identity. Which permissions the agent itself needs is not stated in the official docs.
- Not in the official docs: the source's Cloud Run deploy sets no environment variables and no model access for the runtime service account; the page points to the ADK Cloud Run and Google Cloud connection pages for `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION`, `GOOGLE_GENAI_USE_ENTERPRISE` (formerly `GOOGLE_GENAI_USE_VERTEXAI`) and the `Agent Platform User` role. `google-genai` 2.34.0 (the version pip resolved for `google-adk` 2.15.0) reads `GOOGLE_GENAI_USE_ENTERPRISE`, `GOOGLE_GENAI_USE_VERTEXAI`, `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` (`google/genai/_api_client.py`).
- Adapted from the official docs: before the deploy, the page states a stop condition (only intended principals may invoke the service, counting inherited and conditional bindings and impersonation) instead of giving a verification procedure. The Agent Runtime staging step also lists symbolic links (`find ... -type l`), which `source_packages` would add as links.
- Source: https://adk.dev/deploy/cloud-run/ ("Deploy using `gcloud`", `--set-env-vars`; retrieved 2026-11-22 JST)
- Adapted from the official docs: the env-var step uses `--update-env-vars` instead of the ADK page's `--set-env-vars`. GA `gcloud run deploy` help (gcloud 593.0.0): `--set-env-vars` "List of key-value pairs to set as environment variables. All existing environment variables will be removed first."; `--update-env-vars` "List of key-value pairs to set as environment variables." The CX Agent Studio source sets no environment variables.
- Corrected from the official docs: the source's Agent Runtime deploy script sets `"env_vars": {"GOOGLE_CLOUD_LOCATION": "us-central1"}`, while the Agent Runtime deployment page says: "You shouldn't set the following environment variables: `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_QUOTA_PROJECT`, `GOOGLE_CLOUD_LOCATION`, `PORT`, `K_SERVICE`, `K_REVISION`, `K_CONFIGURATION`, and `GOOGLE_APPLICATION_CREDENTIALS`. Also, you should avoid the prefix `GOOGLE_CLOUD_AGENT_ENGINE` to avoid naming conflicts with Agent Runtime environment variables." The page removes `env_vars`; the script sets neither `GOOGLE_CLOUD_PROJECT` nor `GOOGLE_GENAI_USE_VERTEXAI`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent (Define environment variables, the warning on variables not to set; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/run/docs/container-contract ("Container deployed to services must listen for requests on the correct port", `PORT`; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Source: https://adk.dev/get-started/google-cloud/ (`GOOGLE_GENAI_USE_ENTERPRISE`, `Agent Platform User` role; retrieved 2026-11-22 JST)
- Source: https://docs.python.org/3/using/cmdline.html#envvar-PYTHONDONTWRITEBYTECODE ("If this is set to a non-empty string, Python won’t try to write .pyc files on the import of source modules. This is equivalent to specifying the -B option."; retrieved 2026-11-22 JST)
- Source: https://docs.python.org/3/library/tarfile.html (`dereference`; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/run/docs/securing/managing-access (Cloud Run access control; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/iam/docs/service-account-impersonation ("Impersonating a service account lets an authenticated principal access whatever the service account can access."; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/policy-intelligence/docs/analyze-iam-policies (Policy Analyzer; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/run/deploy (`--source`, `--service-account`, `--[no-]allow-unauthenticated`, `--[no-]invoker-iam-check`; checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/topic/gcloudignore (syntax, `gcloud meta list-files-for-upload`; checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Not in the official docs: the source attaches the Cloud Run service URL as in Configure an A2A Protocol tool, whose agent card example uses `"protocolVersion": "1.0"`; the source's own `to_a2a()` steps say "Set `"protocolVersion": "1.0"` when using `a2a-sdk` version 1.0 or later, or `"0.3"` for `a2a-sdk` 0.3.x", so with this page's `a2a-sdk[all]==0.3.26` the page says to use `"0.3"` and the 0.3 paths of the transport and endpoint mapping table.
- Agent Runtime: the source calls it "Vertex AI Agent Engine"; it was renamed Agent Runtime on Gemini Enterprise Agent Platform. The sample uses the private helper `vertexai.agent_engines._agent_engines._generate_class_methods_spec_or_raise`, which is copied from the source and is not a documented public API. It does not use the deprecated Vertex AI SDK generative AI module.
- Caution (not in the official docs): the deploy script depends on `vertexai.agent_engines._agent_engines._generate_class_methods_spec_or_raise`, a private function (leading underscore) that is not part of the documented API and can change or disappear in another `google-cloud-aiplatform` release. The page pins `google-cloud-aiplatform[agent-engines]==1.165.1`, where the function is defined in `vertexai/agent_engines/_agent_engines.py` (it is also in 2.10.0); the `agent-engines` extra is the one that `google-adk` 1.x requires, and whether the script itself needs it is not stated in the official docs.
- Adapted from the official docs: the Agent Runtime steps add a listing of every entry under `app/` and `requirements.txt` (`find ... -ls`, which shows each entry's type) and a stop condition that allows only regular files and directories before the deploy script, because `source_packages` sends everything under `app`; nothing is blocked automatically.
- Source: https://docs.docker.com/build/concepts/context/ (".dockerignore files", "Syntax", "Matching", "Negating matches"; retrieved 2026-11-22 JST)
- Source: https://docs.docker.com/reference/dockerfile/ ("Variable substitution" under shell and exec form; retrieved 2026-11-22 JST)
- Not in the official docs: the source grants `roles/aiplatform.user` "on the target project" (outbound table: "Granted to the calling project's service agent on the target project."). The `aiplatform` v1 Discovery document (revision 20261106) has `projects.locations.reasoningEngines.setIamPolicy` ("Sets the access control policy on the specified resource."), so an engine has its own IAM policy, but the source does not say which permission CX Agent Studio needs on the engine (for example `aiplatform.reasoningEngines.query`) or that a grant on the engine alone works for it; the page therefore keeps the project grant and asks for a project dedicated to the remote agent.
- Source: https://aiplatform.googleapis.com/$discovery/rest?version=v1 (Discovery document `aiplatform.v1`, revision 20261106; `projects.locations.reasoningEngines.setIamPolicy`)
- Source: https://pypi.org/project/google-cloud-aiplatform/1.165.1/ (`google-cloud-aiplatform` 1.165.1 wheel; retrieved 2026-11-22 JST)
- Source: https://pypi.org/project/google-cloud-aiplatform/2.10.0/ (`google-cloud-aiplatform` 2.10.0; retrieved 2026-11-22 JST)
- Source: https://pypi.org/pypi/google-adk/json (`requires_dist` of `google-adk` 1.15.0 to 1.39.1; retrieved 2026-11-22 JST)
- Creating an engine deploys a billable service with `min_instances` 1 and `max_instances` 10 and resource limits `cpu` 4 / `memory` 8Gi; try it in a disposable project first. `client.agent_engines.create` waits for the create operation to finish before returning (in the `google-cloud-aiplatform` 1.165.1 and 2.10.0 sources, `vertexai/_genai/agent_engines.py` polls the operation with `_await_operation`). The private helper `_generate_class_methods_spec_or_raise` exists in `vertexai/agent_engines/_agent_engines.py` of both releases, and the `create` config keys the script uses (`entrypoint_module`, `source_packages`, `class_methods`, `agent_framework`, `min_instances`, `resource_limits` and the others) appear in both.
- Pinned versions in the source: `google-adk[a2a]==1.32.0` and `a2a-sdk[all]==0.3.26` in the Dockerfile (in a second `RUN pip install` after `-r requirements.txt`; the page installs them in one `pip install`); `a2a-sdk==0.3.26` and `google-adk[a2a]>=1.15.0,<2.0.0` in `requirements.txt` for Agent Runtime.
- Third-party endpoints (such as ServiceNow or Salesforce) are configured through the A2A tool with the authentication the endpoint requires and credentials stored in Secret Manager; see the A2A Protocol tools page.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/a2a-protocol (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [a2a-protocol.md](./a2a-protocol.md)
- [a2a-pass-through.md](./a2a-pass-through.md)
