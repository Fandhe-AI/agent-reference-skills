---
source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/a2a-protocol
---

# Deploy a remote sub-agent for A2A

Custom remote agents can be deployed on Google Cloud services to act as sub-agents for CX Agent Studio A2A Protocol tools. This page covers hosting an Agent Development Kit (ADK) agent on Cloud Run and on Agent Runtime (formerly Vertex AI Agent Engine). It belongs to the A2A Protocol tools page.

## Signature / Usage

### Deploy to Cloud Run

Create a `Dockerfile` in your agent project directory:

Adapted (not in the official docs): `COPY . .` became `COPY app ./app`, so the image gets only the `app` package that `CMD` runs (`python -m app.a2a_rest_server`) besides `pyproject.toml` and `requirements.txt`. `COPY app ./app` copies everything under `app/` that is in the build context, so files such as `app/key.json` or `app/.env` stay out of the image only if they are kept out of the context: with `gcloud run deploy --source`, by the `.gcloudignore` below (it decides what is uploaded); with a local `docker build`, by the `.dockerignore` below (the `.gcloudignore` does not apply there).

```dockerfile
FROM python:3.11-slim

WORKDIR /app

COPY pyproject.toml requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
RUN pip install --no-cache-dir "google-adk[a2a]==1.32.0" "a2a-sdk[all]==0.3.26"

COPY app ./app

ENV PORT=8080
ENV PYTHONUNBUFFERED=1

EXPOSE 8080

CMD ["python", "-m", "app.a2a_rest_server"]
```

Not in the official docs: `gcloud run deploy --source=.` uploads the directory to build it. The GA help says that for a local directory it "skips the files specified in the --ignore-file. If --ignore-file is not specified, use .gcloudignore file", and `gcloud topic gcloudignore` says "If multiple patterns match the file name, the last matching pattern takes precedence." Before you deploy, add a `.gcloudignore` in the same directory that uploads only the files the build needs, and check the list by running `gcloud meta list-files-for-upload .` in that directory (`gcloud topic gcloudignore`: "To display files that will be uploaded run: gcloud meta list-files-for-upload"). Read the whole list, including every file under `app/`, before you deploy. The `.gcloudignore` below uploads only `.py` files under `app/`; if the app needs other files there (for example data files), add each one explicitly with a `!/app/PATH` line and check the list again. Everything that is uploaded is also copied into the image by `COPY app ./app`.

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

Not in the official docs: for a local `docker build` of the same directory, add a `.dockerignore` with the same allowlist. The Docker build context reference says "Leading and trailing slashes in ignore patterns are disregarded", that "Docker also supports a special wildcard string `**` that matches any number of directories (including zero)", that "You can prepend lines with a `!` (exclamation mark) to make exceptions to exclusions", and that "the last line of the `.dockerignore` that matches a particular file determines whether it's included or excluded."

Adapted (not in the official docs): a `.dockerignore` allowlist that matches the `.gcloudignore` above: exclude everything, then take back `Dockerfile`, `pyproject.toml`, `requirements.txt` and the `.py` files under `app/`. Checked with Docker 29.9.3 and buildx v0.38.1: a test build (`FROM scratch`, `COPY . /ctx`, `--output type=local`) of a directory with `app/key.json`, `app/.env`, `app/.env.local`, `app/data.json`, `app/__pycache__/`, `.env`, `key.json`, `README.md` and `.git/` produced only `pyproject.toml`, `requirements.txt`, `app/__init__.py`, `app/a2a_rest_server.py`, `app/sub/__init__.py`, `app/sub/x.py` and `app/sub/.hidden.py`.

```text
*
!Dockerfile
!pyproject.toml
!requirements.txt
!app/**/*.py
```

Not in the official docs: before you deploy, for a new service and for an existing one, check grants on the project, folder and organization, because the service inherits them. In the IAM roles and permissions reference for Cloud Run, `run.routes.invoke` (the permission behind `roles/run.invoker`) is also in `roles/run.admin`, `roles/run.developer`, `roles/run.servicesInvoker`, `roles/owner`, `roles/editor` and other roles. The Policy Analyzer overview says "Policy Analyzer automatically analyzes all relevant allow policies within the specified scope, regardless of where they are in the resource hierarchy" and, for an organization scope, that it analyzes "the allow policies of any folders containing the project, and the allow policy of the organization"; with `--project`, only the project and the resources below it are analyzed. If the analysis shows inherited grants of `run.routes.invoke` (on the project, a folder or the organization) to principals that should not call the agent, do not deploy. Do not remove those inherited bindings for this service: a binding on the project, a folder or the organization also applies to every other resource below it, so removing one (for example a `roles/editor` or `roles/run.developer` binding) can take access away from other services. Check the effect on existing access first, and then use an IAM design whose inherited grants meet the requirement, for example a dedicated project for the agent, or roles granted on specific resources instead of on the project or above. The official docs do not give these steps for this page.

Adapted (not in the official docs): the Policy Analyzer gcloud example (`gcloud asset analyze-iam-policy --RESOURCE_TYPE=RESOURCE_ID --full-resource-name=FULL_RESOURCE_NAME --permissions='PERMISSIONS'`) with an organization scope, the project's full resource name (`//cloudresourcemanager.googleapis.com/projects/PROJECT_ID` from the Cloud Asset Inventory resource names page) and `run.routes.invoke`. The project is analyzed instead of the service, because a new service does not exist yet and grants on the project and above also apply to it. `--show-response` (GA help: "If true, the response will be showed as-is in the command output.") prints the response, including `fullyExplored`.

```bash
gcloud asset analyze-iam-policy \
  --organization=ORGANIZATION_ID \
  --full-resource-name=//cloudresourcemanager.googleapis.com/projects/PROJECT_ID \
  --permissions='run.routes.invoke' \
  --show-response
```

Not in the official docs: check that the analysis is complete before you rely on it. In the `cloudasset` v1 Discovery document, `AnalyzeIamPolicyResponse.fullyExplored` "Represents whether all entries in the main_analysis and service_account_impersonation_analysis have been fully explored to answer the query in the request." and `IamPolicyAnalysis.fullyExplored` (in `mainAnalysis`) "Represents whether all entries in the analysis_results have been fully explored to answer the query." Without `--show-response`, gcloud 593.0.0 prints "Your analysis request is fully explored." or "Your analysis request is NOT fully explored." (`googlecloudsdk/api_lib/asset/client_util.py`). If the command fails, or `fullyExplored` is not `true`, do not deploy yet: run the analysis again until it completes (for example with a longer `--execution-timeout`), or read the IAM policies of the project, its folders and the organization directly. The same check applies to the service analysis below.

Not in the official docs: next, check who can call the service itself. For an existing `my-adk-agent`, do it now, before any deploy; for a new service, do it after the placeholder deploy in "For a new service" below. The project analysis above does not show grants made directly on the service, and a binding whose condition depends on the resource type or the service name is not evaluated for a service that does not exist yet. Analyze `run.routes.invoke` on the service (organization scope), which includes grants on the service and inherited ones, and read the service's own IAM policy to see which grants are made on the service. `--no-allow-unauthenticated` handles only `allUsers` (gcloud 593.0.0 `command_lib/run/serverless_operations.py`: `ALLOW_UNAUTH_POLICY_BINDING_MEMBER = 'allUsers'`); a binding for `allAuthenticatedUsers` ("anyone who is authenticated with a Google account or a service account", GA `gcloud run services remove-iam-policy-binding` help), or for a group or another principal, stays. If the analysis or the service's policy shows any principal that must not call the agent (anyone other than the calling project's CX Agent Studio service agent `service-PROJECT_NUMBER@gcp-sa-ces.iam.gserviceaccount.com` and the principals you intend to allow), for example `allUsers`, `allAuthenticatedUsers` or a group, do not deploy the agent to that service. This page does not change those bindings: after an IAM change it gives no way to confirm that the revoked access has taken effect (the IAM access change propagation page says access changes "are eventually consistent" and that "principals might still be able to use a recently revoked role"). For an existing service, deploy the agent as a new service with a new name instead ("For a new service" below); for a new service, hold the deployment.

Adapted (not in the official docs): the same Policy Analyzer gcloud example with the Cloud Run service's full resource name (format `//run.googleapis.com/projects/PROJECT_ID/locations/LOCATION/services/SERVICE` from the Cloud Asset Inventory resource names page) instead of the project's, and `--show-response` as above.

```bash
gcloud asset analyze-iam-policy \
  --organization=ORGANIZATION_ID \
  --full-resource-name=//run.googleapis.com/projects/PROJECT_ID/locations/us-central1/services/my-adk-agent \
  --permissions='run.routes.invoke' \
  --show-response
```

Adapted (not in the official docs): the GA `gcloud run services get-iam-policy` help example (`gcloud run services get-iam-policy --region=us-central1 my-service`) with this page's service name and project.

```bash
gcloud run services get-iam-policy my-adk-agent \
  --project=PROJECT_ID \
  --region=us-central1
```

Deploy the container to Cloud Run. The steps differ for a new service and for an existing service that already serves traffic (not in the official docs); each has its own command below.

For a new service (not in the official docs): use a service name that does not exist yet in that project and region; in the commands of this step, `my-adk-agent` stands for that new name. Before the first deploy, run `gcloud run services describe NEW_SERVICE_NAME --project=PROJECT_ID --region=us-central1` (GA help: "To obtain details about a given service"); go on only if it fails because the service does not exist, because deploying to an existing name would replace that service's revision and set its ingress to `internal`. Then create it unreachable from outside and with a placeholder container first, check who can call it, then deploy the agent, and only then open it. `--ingress=internal` still accepts requests from inside the project's VPC networks or VPC Service Controls perimeter, and inherited IAM bindings whose conditions depend on the service name or resource type can only be checked once the service exists, so the first revision should not be the agent itself.

Adapted (not in the official docs): the first deploy uses `--image=us-docker.pkg.dev/cloudrun/container/hello:latest`, the example image named in the GA `gcloud run deploy` help (`--image=IMAGE`: "Name of the container image to deploy (e.g. us-docker.pkg.dev/cloudrun/container/hello:latest)"), instead of `--source=.`, with the same access flags as the agent's deploy below. It creates the service with a revision that has no access to your agent's tools or data. `--service-account=PLACEHOLDER_SA_EMAIL` runs it as a dedicated service account with no access to the agent's data, so it does not run as the default runtime identity (GA help: `--service-account` "represents the identity of the running revision, and determines what permissions the revision has.").

```bash
gcloud run deploy my-adk-agent \
  --project=PROJECT_ID \
  --region=us-central1 \
  --image=us-docker.pkg.dev/cloudrun/container/hello:latest \
  --service-account=PLACEHOLDER_SA_EMAIL \
  --no-allow-unauthenticated \
  --invoker-iam-check \
  --ingress=internal
```

Not in the official docs: after this deploy, run the service analysis and `gcloud run services get-iam-policy` above on the new service and check `fullyExplored` as above. Do not continue while the analysis fails or is not fully explored, or if it shows a principal that must not call the agent (see above). Otherwise deploy the agent to the same service:

Adapted (not in the official docs): for a new service, after the checks, the agent itself is deployed with `--no-allow-unauthenticated`, `--invoker-iam-check` and `--ingress=internal` added, and with `--service-account=AGENT_SA_EMAIL`, a runtime service account granted only the permissions the agent needs. GA `gcloud run deploy` help (gcloud 593.0.0): "Use --allow-unauthenticated to enable and --no-allow-unauthenticated to disable." and "Use --invoker-iam-check to enable and --no-invoker-iam-check to disable." The help does not say what a redeploy does to an existing setting when neither flag is given. With `internal`, the help says "only inbound requests from VPC networks in the same project or VPC Service Controls perimeter, as well as Pub/Sub subscriptions and Eventarc events in the same project or VPC Service Controls perimeter are allowed. All other requests are rejected."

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
  --ingress=internal
```

Not in the official docs: then skip the existing-service step below and continue with the grant.

For an existing service that already serves traffic (not in the official docs): use the next command only if the service checks above show only the principals you intend; otherwise deploy the agent as a new service with a new name ("For a new service" above). Do not use it if `my-adk-agent` does not exist yet: without `--ingress`, it would create the service with the default ingress (`--ingress=INGRESS; default="all"` in the GA help), reachable from all sources before any check; use the commands above instead. It is redeployed without `--ingress`, to keep the existing service's ingress setting so current A2A calls are not interrupted. The help does not say whether a redeploy without `--ingress` keeps an existing service's setting, so check the service's ingress setting after the redeploy.

Adapted (not in the official docs): for an existing service, `--service-account=AGENT_SA_EMAIL` (a runtime service account granted only the permissions the agent needs), `--no-allow-unauthenticated` and `--invoker-iam-check` are added, so the redeploy also turns off unauthenticated access and keeps the invoker IAM check on. GA `gcloud run deploy` help (gcloud 593.0.0): "Use --allow-unauthenticated to enable and --no-allow-unauthenticated to disable." and "Use --invoker-iam-check to enable and --no-invoker-iam-check to disable." The help does not say what a redeploy does to an existing setting when neither flag is given.

```bash
gcloud run deploy my-adk-agent \
  --project=PROJECT_ID \
  --region=us-central1 \
  --source=. \
  --service-account=AGENT_SA_EMAIL \
  --memory=4Gi \
  --no-cpu-throttling \
  --no-allow-unauthenticated \
  --invoker-iam-check
```

Not in the official docs: if the agent calls Gemini models through Agent Platform (as the streaming example on [a2a-pass-through.md](./a2a-pass-through.md#configure-an-adk-remote-agent-for-token-streaming-to_a2a) does with `gemini-2.5-flash`), the container needs the backend, project and location, and the runtime service account needs access; the source's deploy command sets neither. The ADK Cloud Run page deploys with `--set-env-vars="GOOGLE_CLOUD_PROJECT=$GOOGLE_CLOUD_PROJECT,GOOGLE_CLOUD_LOCATION=$GOOGLE_CLOUD_LOCATION,GOOGLE_GENAI_USE_ENTERPRISE=$GOOGLE_GENAI_USE_ENTERPRISE"` (with `GOOGLE_GENAI_USE_ENTERPRISE=True`), so add `--set-env-vars=GOOGLE_CLOUD_PROJECT=PROJECT_ID,GOOGLE_CLOUD_LOCATION=LOCATION,GOOGLE_GENAI_USE_ENTERPRISE=True` to the agent's deploy command, where `LOCATION` is a location where your model is available (not stated on this page). The ADK page on connecting to Google Cloud says "`GOOGLE_GENAI_USE_ENTERPRISE` was previously `GOOGLE_GENAI_USE_VERTEXAI`" and "If you set `GOOGLE_GENAI_USE_ENTERPRISE` and your agent does not connect to Agent Platform, you're on an older ADK version. Use `GOOGLE_GENAI_USE_VERTEXAI` instead"; it does not say which ADK versions are older, so with the source's `google-adk[a2a]==1.32.0`, check which name your version reads. The same page says to create a service account and "grant it the `Agent Platform User` role" (`roles/aiplatform.user`); grant it to `AGENT_SA_EMAIL`.

Then, for both, grant the `roles/run.invoker` role on the Cloud Run service to your calling project's CX Agent Studio service agent (`service-PROJECT_NUMBER@gcp-sa-ces.iam.gserviceaccount.com`; not in the official docs: grant it to that service agent only), and attach the Cloud Run service URL as described in Configure an A2A Protocol tool.

Not in the official docs: for a new service only, after those checks, open the service to the path that CX Agent Studio uses by changing its ingress setting. The official docs do not say which ingress setting CX Agent Studio needs; the source's deploy command does not pass `--ingress`, and the help gives `all` as the default.

Adapted (not in the official docs): `gcloud run services update` with `--ingress=all` (GA help: `--ingress=INGRESS; default="all"`, "all: Inbound requests from all sources are allowed."), the ingress the source's deploy command leaves at its default, with this page's service name and project.

```bash
gcloud run services update my-adk-agent \
  --project=PROJECT_ID \
  --region=us-central1 \
  --ingress=all
```

Not in the official docs: to run the token-streaming executor on [a2a-pass-through.md](./a2a-pass-through.md#configure-an-adk-remote-agent-for-token-streaming-to_a2a) on Cloud Run, change the Dockerfile at the top of this section before you run either deploy command: replace `"google-adk[a2a]==1.32.0"` in the Dockerfile's second `RUN pip install` line with `"google-adk[a2a]==2.15.0"` (see that page for the combination and what was checked). That example only builds the app (`app = to_a2a(...)` returns a Starlette application) and does not start a server, so `python -m app.a2a_rest_server` would exit without listening. If you save it as `app/a2a_rest_server.py`, start it with uvicorn instead: the `to_a2a()` docstring in `google-adk` 2.15.0 says "A Starlette application that can be run with uvicorn" and "Then run with: uvicorn module:app --host localhost --port 8000", and `uvicorn>=0.34,<1` is a core `Requires-Dist` of `google-adk` 2.15.0. `google-adk` 2.15.0 needs Python 3.11 or later (`Requires-Python: >=3.11`), which the Dockerfile's `python:3.11-slim` base image meets. Cloud Run passes the port in `PORT`; the Dockerfile reference says "Using the exec form doesn't automatically invoke a command shell. This means that normal shell processing, such as variable substitution, doesn't happen.", so the command runs `sh -c` to expand it.

Adapted (not in the official docs): the Dockerfile's `CMD` for the streaming example, built from the `to_a2a()` docstring's uvicorn command with `--host 0.0.0.0` (the address the source's examples bind) and `--port "${PORT}"`, run through `sh -c` as the Dockerfile reference describes for variable substitution; `exec` makes uvicorn the main process.

```dockerfile
CMD ["sh", "-c", "exec uvicorn app.a2a_rest_server:app --host 0.0.0.0 --port \"${PORT}\""]
```

Not in the official docs: this Dockerfile pins `a2a-sdk[all]==0.3.26`, so in the agent card set `protocolVersion` to `"0.3"` (`"0.3"` for `a2a-sdk` 0.3.x, and `"1.0"` for `a2a-sdk` 1.0 or later), as in the second agent card on [a2a-protocol.md](./a2a-protocol.md) (the first card, as the source writes it, uses `"1.0"`). Choose `protocolBinding` by the routes your server mounts: that second card uses `"HTTP+JSON"`, for a server that mounts REST routes; for the token-streaming example built with `to_a2a()`, which "mounts JSON-RPC routes by default" (source), use `"protocolBinding": "JSONRPC"` with `"protocolVersion": "0.3"`, as in the create example on [a2a-pass-through.md](./a2a-pass-through.md). The source does not say which routes `app.a2a_rest_server` mounts. With `"0.3"`, the request path or method depends on `protocolBinding`: for `HTTP+JSON` it is `POST BASE_URL/v1/message:send` (`POST BASE_URL/v1/message:stream` with streaming), for `JSONRPC` it is `"method": "message/send"` (`"method": "message/stream"`); see [Transport and endpoint mapping](./a2a-pass-through.md#transport-and-endpoint-mapping) on a2a-pass-through.md.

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

Not in the official docs: the script sends `source_packages` (`app` and `requirements.txt`) to Agent Runtime. In `google-cloud-aiplatform` 1.165.1 (and 2.10.0), `_create_base64_encoded_tarball` (`vertexai/_genai/_agent_engines_utils.py`) adds each entry with `tar.add(file)`, which includes every file under `app`, also hidden ones, and rejects a path outside the current directory. The Cloud Run `.gcloudignore` above does not apply here. Copy the files the agent needs into a new, dedicated directory, list what will be sent, remove anything the agent does not need (for example `.env` files or keys), and run the deploy script from that directory.

Adapted (not in the official docs): creates the dedicated directory `agent-runtime-src` (`mkdir` fails if it already exists, so nothing is copied into an old directory), copies `app` and `requirements.txt` into it, and lists the files under the two `source_packages` entries. Checked with bash 3.2 and zsh 5.9 in a test directory: the list showed `app/.env` next to the other files, so a hidden file in `app` is visible before you run the script. The second `find` lists symbolic links, which the first list does not show: `cp -R` copies a link as a link, and Python's `tarfile` documentation says "If dereference is False, add symbolic and hard links to the archive." The second list must be empty; if it is not, replace each link with the file the agent needs (or remove it) before you run the script. Checked with bash 3.2 and zsh 5.9: a link `app/link.txt` appeared only in the second list.

```bash
mkdir agent-runtime-src &&
cp -R app requirements.txt agent-runtime-src/ &&
cd agent-runtime-src &&
find app requirements.txt -type f | sort &&
find app requirements.txt -type l | sort
```

Deploy the engine using the Vertex AI SDK:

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
    "env_vars": {
        "GOOGLE_CLOUD_LOCATION": "us-central1",
    },
    "min_instances": 1,
    "max_instances": 10,
    "resource_limits": {"cpu": "4", "memory": "8Gi"},
}

engine = client.agent_engines.create(config=agent_config)
print(f"Deployed Engine Resource Name: {engine.api_resource.name}")
```

Then grant the `roles/aiplatform.user` role on the target project to your calling project's CX Agent Studio service agent, and attach the Agent Engine endpoint as described in Configure an A2A Protocol tool.

## Notes

- Adapted from the official docs: the source's `gcloud run deploy` command has no `--allow-unauthenticated`, and leaving that flag out is not documented to remove an existing unauthenticated binding on a redeploy; the page adds `--no-allow-unauthenticated` and `--invoker-iam-check`. Grant `roles/run.invoker` on the service only to the calling project's CX Agent Studio service agent, `service-PROJECT_NUMBER@gcp-sa-ces.iam.gserviceaccount.com` (the outbound identity on the A2A Protocol tools page; `PROJECT_NUMBER` is the calling project's number), and not to `allUsers`, `allAuthenticatedUsers` or other principals. Do not make the service public. `--no-allow-unauthenticated` removes only the `allUsers` binding, so for an existing service the page checks the policy with `gcloud run services get-iam-policy` before the deploy and analyzes `run.routes.invoke` on the service (organization scope); if they show principals that must not call the agent, such as `allAuthenticatedUsers`, `allUsers` or a group, the agent is deployed as a new service instead (commands adapted from the GA help examples; not in the official docs). `--no-cpu-throttling`, `--memory` and `--source` exist in GA `gcloud run deploy` (gcloud 593.0.0).
- Adapted from the official docs: the source's Dockerfile copies the whole build context (`COPY . .`) and deploys with `--source=.`; the page copies only `app` and adds an allowlist `.gcloudignore`, checked with `gcloud meta list-files-for-upload`. With `gcloud run deploy --source`, that `.gcloudignore` decides what is uploaded; for a local `docker build`, the page adds a `.dockerignore` with the same allowlist, checked with a buildx test build. The `.gcloudignore` uploads only the `.py` files under `app/`, so other files there, such as `app/key.json` or `app/.env.local`, are not uploaded or copied; a file in `app/` whose name ends in `.py` still is, so keep secrets out of `app/`. For a local `docker build`, the `.gcloudignore` does not apply; the page adds a `.dockerignore` with the same allowlist for that case.
- Adapted from the official docs: before the deploy, for a new or an existing service, the page checks `run.routes.invoke` grants on the project and above with `gcloud asset analyze-iam-policy` (organization scope, the project's full resource name), because the service inherits them and `gcloud run services get-iam-policy` shows only the service's own policy; the service's own policy is checked only for an existing service.
- Adapted from the official docs: both `gcloud asset analyze-iam-policy` commands pass `--show-response` so the output includes `fullyExplored`; the page says to hold the deploy if the analysis fails or is not fully explored.
- Adapted from the official docs: the page gives two deploy commands. For an existing service that serves traffic, the IAM checks run before the redeploy and the redeploy keeps the ingress setting (no `--ingress`). For a new service, the deploy command adds `--ingress=internal`, so the service is not reachable from outside until the service-level analysis (including inherited grants and `fullyExplored`) and `gcloud run services get-iam-policy` have been checked; the page then opens it with `gcloud run services update --ingress=all`. The page does not remove IAM bindings and then deploy the agent to the same service: the IAM access change propagation page says access changes "are eventually consistent" and gives "Typically 2 minutes, potentially 7 minutes or longer" for an allow policy change, and the page has no way to confirm that a revoked principal can no longer call the service. A service whose checks show unintended principals is not used for the agent.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/run/services/update (`--ingress`; checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Adapted from the official docs: a new service is first created from the placeholder image `us-docker.pkg.dev/cloudrun/container/hello:latest` (the `--image` example in the GA `gcloud run deploy` help) with `--ingress=internal`, and the agent is deployed only after the service-level IAM checks, because callers inside the VPC or perimeter and inherited bindings conditioned on the service can reach or match the service as soon as it exists.
- Adapted from the official docs: the deploy commands pass `--service-account`: `PLACEHOLDER_SA_EMAIL` for the placeholder revision (a dedicated service account with no access to the agent's data) and `AGENT_SA_EMAIL` for the agent (granted only what the agent needs). Which permissions the agent itself needs is not stated in the official docs.
- Source: https://docs.cloud.google.com/iam/docs/access-change-propagation (propagation times; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Not in the official docs: the source's Cloud Run deploy sets no environment variables and no model access for the runtime service account; the page points to the ADK Cloud Run and Google Cloud connection pages for `GOOGLE_CLOUD_PROJECT`, `GOOGLE_CLOUD_LOCATION`, `GOOGLE_GENAI_USE_ENTERPRISE` (formerly `GOOGLE_GENAI_USE_VERTEXAI`) and the `Agent Platform User` role. `google-genai` 2.34.0 (the version pip resolved for `google-adk` 2.15.0) reads `GOOGLE_GENAI_USE_ENTERPRISE`, `GOOGLE_GENAI_USE_VERTEXAI`, `GOOGLE_CLOUD_PROJECT` and `GOOGLE_CLOUD_LOCATION` (`google/genai/_api_client.py`).
- Adapted from the official docs: a new service name is checked with `gcloud run services describe` before the placeholder deploy, and the Agent Runtime staging step also lists symbolic links (`find ... -type l`), which `source_packages` would add as links.
- Source: https://adk.dev/deploy/cloud-run/ ("Deploy using `gcloud`", `--set-env-vars`; retrieved 2026-11-22 JST)
- Source: https://adk.dev/get-started/google-cloud/ (`GOOGLE_GENAI_USE_ENTERPRISE`, `Agent Platform User` role; retrieved 2026-11-22 JST)
- Source: https://docs.python.org/3/library/tarfile.html (`dereference`; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/run/services/describe (checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/policy-intelligence/docs/analyze-iam-policies (gcloud example in "Determine which principals can access a resource"; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/policy-intelligence/docs/policy-analyzer-overview ("Policy inheritance"; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/run/deploy (`--source`, `--image`, `--service-account`, `--[no-]allow-unauthenticated`, `--[no-]invoker-iam-check`, `--ingress`; checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/run/services/get-iam-policy (example; checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/run/services/remove-iam-policy-binding (`allUsers` / `allAuthenticatedUsers` member descriptions; checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://cloudasset.googleapis.com/$discovery/rest?version=v1 (Discovery document `cloudasset.v1`, revision 20261017; `AnalyzeIamPolicyResponse.fullyExplored`, `IamPolicyAnalysis.fullyExplored`)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/asset/analyze-iam-policy (examples, `--organization` / `--project` scope, `--show-response`, `--execution-timeout`; checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/topic/gcloudignore (syntax, `gcloud meta list-files-for-upload`; checked against the gcloud 593.0.0 help; retrieved 2026-11-22 JST)
- Source: https://docs.cloud.google.com/iam/docs/roles-permissions/run (roles that contain `run.routes.invoke`; retrieved 2026-11-14)
- Source: https://docs.cloud.google.com/asset-inventory/docs/asset-names (`cloudresourcemanager.googleapis.com/Project` and `run.googleapis.com/Service` full resource names; retrieved 2026-11-22 JST; CC BY 4.0, code samples Apache 2.0)
- Not in the official docs: the source attaches the Cloud Run service URL as in Configure an A2A Protocol tool, whose agent card example uses `"protocolVersion": "1.0"`; the source's own `to_a2a()` steps say "Set `"protocolVersion": "1.0"` when using `a2a-sdk` version 1.0 or later, or `"0.3"` for `a2a-sdk` 0.3.x", so with this page's `a2a-sdk[all]==0.3.26` the page says to use `"0.3"` and the 0.3 paths of the transport and endpoint mapping table.
- Agent Runtime: the source calls it "Vertex AI Agent Engine"; it was renamed Agent Runtime on Gemini Enterprise Agent Platform. The sample uses the private helper `vertexai.agent_engines._agent_engines._generate_class_methods_spec_or_raise`, which is copied from the source and is not a documented public API. It does not use the deprecated Vertex AI SDK generative AI module.
- Caution (not in the official docs): the deploy script depends on `vertexai.agent_engines._agent_engines._generate_class_methods_spec_or_raise`, a private function (leading underscore) that is not part of the documented API and can change or disappear in another `google-cloud-aiplatform` release. The page pins `google-cloud-aiplatform[agent-engines]==1.165.1`, where the function is defined in `vertexai/agent_engines/_agent_engines.py` (it is also in 2.10.0); the `agent-engines` extra is the one that `google-adk` 1.x requires, and whether the script itself needs it is not stated in the official docs.
- Adapted from the official docs: the Agent Runtime steps add a dedicated `agent-runtime-src` directory and a file list before the deploy script, because `source_packages` sends everything under `app`. Inherited `run.routes.invoke` grants that do not meet the requirement now hold the deploy instead of being removed at the project, folder or organization. The new-service deploy (`--ingress=internal`) comes before the existing-service redeploy, and the existing-service command says not to use it for a service that does not exist.
- Source: https://docs.docker.com/build/concepts/context/ (".dockerignore files", "Syntax", "Matching", "Negating matches"; retrieved 2026-11-22 JST)
- Source: https://docs.docker.com/reference/dockerfile/ ("Variable substitution" under shell and exec form; retrieved 2026-11-22 JST)
- Source: https://pypi.org/project/google-cloud-aiplatform/1.165.1/ (`google-cloud-aiplatform` 1.165.1 wheel; retrieved 2026-11-22 JST)
- Source: https://pypi.org/project/google-cloud-aiplatform/2.10.0/ (`google-cloud-aiplatform` 2.10.0; retrieved 2026-11-22 JST)
- Source: https://pypi.org/pypi/google-adk/json (`requires_dist` of `google-adk` 1.15.0 to 1.39.1; retrieved 2026-11-22 JST)
- Creating an engine deploys a billable service with `min_instances` 1 and `max_instances` 10 and resource limits `cpu` 4 / `memory` 8Gi; try it in a disposable project first. `client.agent_engines.create` waits for the create operation to finish before returning (in the `google-cloud-aiplatform` 1.165.1 and 2.10.0 sources, `vertexai/_genai/agent_engines.py` polls the operation with `_await_operation`). The private helper `_generate_class_methods_spec_or_raise` exists in `vertexai/agent_engines/_agent_engines.py` of both releases, and the `create` config keys the script uses (`entrypoint_module`, `source_packages`, `class_methods`, `agent_framework`, `min_instances`, `resource_limits` and the others) appear in both.
- Pinned versions in the source: `google-adk[a2a]==1.32.0` and `a2a-sdk[all]==0.3.26` in the Dockerfile; `a2a-sdk==0.3.26` and `google-adk[a2a]>=1.15.0,<2.0.0` in `requirements.txt` for Agent Runtime.
- Third-party endpoints (such as ServiceNow or Salesforce) are configured through the A2A tool with the authentication the endpoint requires and credentials stored in Secret Manager; see the A2A Protocol tools page.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/cx-agent-studio/tool/a2a-protocol (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)

## Related

- [a2a-protocol.md](./a2a-protocol.md)
- [a2a-pass-through.md](./a2a-pass-through.md)
