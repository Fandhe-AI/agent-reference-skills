---
source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent
---

# Deploy an Agent from a Dockerfile or Container Image

Deploy to Agent Runtime from a `Dockerfile` in your source files, or from a container image in Artifact Registry. Both work with any language, and the container must listen for HTTP requests on `0.0.0.0` on port `8080` and adhere to the runtime contract.

## Signature / Usage

### Dockerfile (Python example)

Adapted (not in the official docs): `COPY . .` became `COPY agent.py main.py ./`, the runtime files of the example file structure below, so a local build does not copy other files in the build context (such as `.env` or local credentials) into the image. The comment before `CMD` reads `# Start the custom FastAPI server (main:app) on 0.0.0.0:8080:` instead of the source's `# Start an ADK API server or custom FastAPI server on 0.0.0.0:8080:`, because this `CMD` starts only the custom FastAPI app; the ADK API server is described after the example.

```docker
FROM python:3.13-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY agent.py main.py ./

EXPOSE 8080

# Start the custom FastAPI server (main:app) on 0.0.0.0:8080:
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8080"]
```

This `CMD` starts the custom FastAPI app `main:app` (the server in [runtime-contract.md](./runtime-contract.md)), not an ADK API server, although the source's comment names both: that app serves `/api/reasoning_engine` and `/api/stream_reasoning_engine`, not the ADK routes `/run`, `/run_sse` and `/apps/{app_name}/users/{user_id}/sessions` that [use-an-agent.md](./use-an-agent.md) calls (not in the official docs). For a Python ADK API server, the source shows no Dockerfile; from google-adk 2.15.0: install `google-adk` (its package metadata requires `fastapi` and `uvicorn`, and it installs the console script `adk`), copy the agents directory ("where each subdirectory is a single agent containing `agent.py`, `__init__.py`, or `root_agent.yaml`") instead of `agent.py` and `main.py`, allow it in `.dockerignore`, and start `adk api_server AGENTS_DIR --host=0.0.0.0 --port=8080`, because the defaults are `127.0.0.1` and `8000`. Sessions: the session creation, `/run` and `/run_sse` calls in use-an-agent.md are separate requests, so the sessions must be in a store that every instance shares and that survives a restart. An in-memory session store keeps them only in one process. In google-adk 2.15.0, `--session_service_uri` sets the store ("Use 'agentengine://<agent_engine>' to connect to Agent Engine sessions. <agent_engine> can either be the full qualified resource name 'projects/abc/locations/us-central1/reasoningEngines/123' or the resource id '123'."; also `memory://`, `sqlite://<path_to_sqlite_file>` and SQLAlchemy database URLs such as `postgresql://...`). If it is unset, ADK uses `agentengine://` sessions only when the environment variable `GOOGLE_CLOUD_AGENT_ENGINE_ID` is set, and otherwise local `.adk` storage or in-memory services ("using in-memory services" on Cloud Run or Kubernetes, or when the agents directory is not writable) (`google/adk/cli/utils/service_factory.py`); both are per instance. Whether Agent Runtime sets `GOOGLE_CLOUD_AGENT_ENGINE_ID` in a container, and which permissions `agentengine://` sessions need from the container's identity, are not confirmed in the official docs; to be sure, pass `--session_service_uri` with `agentengine://RESOURCE_ID` of this runtime (known only after it is created, so set it with an update) or a shared database URL. That such a container works on Agent Runtime is not confirmed in the official docs; the source's TypeScript example has the comment `# CMD ["npx", "adk", "api_server", "/app/agents/my_agent", "--host=0.0.0.0", "--port=8080"]`. The `adk api_server` help says "This server's endpoints are unauthenticated"; on Agent Runtime, the examples in use-an-agent.md reach it through `https://LOCATION-aiplatform.googleapis.com/v1/.../api/` with an access token, and the single-user limits described there apply.

Adapted (not in the official docs): a `requirements.txt` for this Dockerfile when `main.py` is the FastAPI server in [runtime-contract.md](./runtime-contract.md) (`pydantic` is installed as a dependency of `fastapi`); add the packages your `agent.py` needs. That example is one file, while this page's file structure, `COPY` and `source_packages` also expect `agent.py`: move `class SimpleAgent` (or your own agent class) into `agent.py`, and replace it in `main.py` with `from agent import SimpleAgent`.

```text
fastapi==0.165.0
uvicorn==0.54.0
```

Narrowing `COPY` keeps other files out of the image, but `docker build` still sends the whole directory (the build context) to the builder, including `.env` files or local credentials. For a local or remote build, put a `.dockerignore` in the context root that excludes everything and then allows only the files the Dockerfile copies. In the `.dockerignore` syntax, a leading `!` makes an exception and the last matching line decides, and the `Dockerfile` and `.dockerignore` are sent to the builder even when they are excluded (Docker build context docs: https://docs.docker.com/build/concepts/context/).

Adapted (not in the official docs): a `.dockerignore` for the example file structure below, so only `Dockerfile`, `requirements.txt`, `agent.py` and `main.py` are sent in the build context.

```text
# .dockerignore
*
!Dockerfile
!requirements.txt
!agent.py
!main.py
```

### Deploy from Dockerfile: Agent Platform SDK

`client` is an `agentplatform.Client` (created as in [manage-deployed-agents.md](./manage-deployed-agents.md)); the official page does not define it here or in the container-image example below.

To call a container through the standard `query` / `streamQuery` requests, register its operations in `class_methods` (REST `spec.classMethods`), each with a `name` and an `api_mode` (runtime-contract.md). The three examples register `query` (`""`) and `stream_query` (`"async_stream"`), the methods of the example server in runtime-contract.md; list your own methods instead, and leave `class_methods` out for an ADK API server that you call through `/api/run`.

Adapted (not in the official docs): the commented-out `# "class_methods": class_methods,` is replaced with a `class_methods` list (google-cloud-agentplatform 2.10.0 accepts it with `source_packages` and `image_spec`). Each method declares `message` as a required string in `parameters`, in the shape of the `class_methods` example in deploy-an-agent.md, because the runtime-contract.md server returns `400` unless `input` is `{"message": <string>}`.

```python
# Example file structure:
# /current_directory
#     ├── agent.py
#     ├── main.py
#     ├── requirements.txt
#     ├── Dockerfile
#
# For other languages, pass your project's source files and Dockerfile in source_packages:
#   Go:         ["main.go", "go.mod", "go.sum", "Dockerfile"]
#   TypeScript: ["src", "package.json", "package-lock.json", "tsconfig.json", "Dockerfile"]
#   Java:       ["src", "pom.xml", "Dockerfile"]

remote_agent = client.runtimes.create(
    config={
        "source_packages": [
            "agent.py",
            "main.py",
            "requirements.txt",
            "Dockerfile",
        ],
        "image_spec": {},  # tells Agent Runtime to use the Dockerfile
        # Optional: declare class_methods if your container implements /api/reasoning_engine or /api/stream_reasoning_engine
        "class_methods": [
            {"name": "query", "api_mode": "", "parameters": {"type": "object", "properties": {"message": {"type": "string"}}, "required": ["message"]}},
            {"name": "stream_query", "api_mode": "async_stream", "parameters": {"type": "object", "properties": {"message": {"type": "string"}}, "required": ["message"]}},
        ],
        # Other optional configs
        "display_name": "Dockerfile agent",
    }
)
```

### Deploy from a container image: Agent Platform SDK

The two container image examples set a keep-alive probe, which the source's keep-alive section says is required for prebuilt container image deployments (Notes). They assume that the image serves `GET /is_busy` on port `8080` as the runtime contract describes: a `2xx` response while background work is running, and a non-`2xx` response (such as `412`) when idle. A probe that always answers `2xx` keeps the instance, and its billed CPU and memory, running for up to `max_seconds` after the last request.

Adapted (not in the official docs): added `"keep_alive_probe"` with the values of the keep-alive example in deploy-an-agent-configuration.md; in google-cloud-agentplatform 2.10.0, `container_spec` creates the runtime spec, and `keep_alive_probe` is sent as `spec.deployment_spec.keep_alive_probe`. Also, the commented-out `class_methods` line is replaced with a `class_methods` list, which the SDK sends as `spec.class_methods` for `container_spec`. Each method declares `message` as a required string in `parameters`, in the shape of the `class_methods` example in deploy-an-agent.md, because the runtime-contract.md server returns `400` unless `input` is `{"message": <string>}`.

```python
remote_agent = client.runtimes.create(
    config={
        "container_spec": {
            "image_uri": "CONTAINER_IMAGE_URI",
        },
        "keep_alive_probe": {
            "http_get": {
                "path": "/is_busy",
                "port": 8080,
            },
            "max_seconds": 3600,
        },
        # Optional: declare class_methods if your container implements /api/reasoning_engine or /api/stream_reasoning_engine
        "class_methods": [
            {"name": "query", "api_mode": "", "parameters": {"type": "object", "properties": {"message": {"type": "string"}}, "required": ["message"]}},
            {"name": "stream_query", "api_mode": "async_stream", "parameters": {"type": "object", "properties": {"message": {"type": "string"}}, "required": ["message"]}},
        ],
        # Other optional configs
        "display_name": "Container image agent",
    },
)
```

### Deploy from a container image: REST

These REST requests send the access token of the gcloud CLI's active account (`gcloud auth print-access-token` without `ACCOUNT`: "If not specified, the current active account will be used."), not the Application Default Credentials (ADC) that the SDK examples use. Run `gcloud auth login` and check the active account with `gcloud auth list` ("shows which account is active"), or use `gcloud auth application-default print-access-token` ("print an access token for your current Application Default Credentials") in its place to send the ADC token (gcloud 593.0.0 help).

Adapted (not in the official docs): added `spec.deploymentSpec.keepAliveProbe` (`httpGet.path`, `httpGet.port`, `maxSeconds`, field names of the `aiplatform.v1` Discovery document) with the same values as the SDK example above, and `spec.classMethods` with the same two operations. Each method declares `message` as a required string in `parameters`, in the shape of the `class_methods` example in deploy-an-agent.md, because the runtime-contract.md server returns `400` unless `input` is `{"message": <string>}`. Also added `--fail-with-body`, so an HTTP error makes `curl` exit non-zero. The access token is read into `TOKEN` first (nothing is sent if `gcloud` fails or prints nothing) and passed with `-H @<(printf ...)`, so it is not in curl's arguments; `-q` comes first so that curl does not read `.curlrc`, and the command runs in a subshell that starts with `set +x` and `set +a`, so shell tracing does not print the token, it is not exported to `curl`, and `TOKEN` does not stay in your shell. Also added `fields=name,done,error` (`$fields`, `fields`: "`FieldMask` used for response filtering. If empty, all fields should be returned unless documented otherwise.", https://cloud.google.com/apis/docs/system-parameters), so the printed operation shows only what the completion check needs (see manage-deployed-agents.md).

```bash
( set +x; set +a; unset TOKEN; TOKEN=$(gcloud auth print-access-token) && [ -n "$TOKEN" ] &&
curl -q --fail-with-body -X POST \
  -H @<(printf 'Authorization: Bearer %s\n' "$TOKEN") \
  -H "Content-Type: application/json" \
  "https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines?fields=name,done,error" \
  -d '{
    "displayName": "Container image agent",
    "spec": {
      "containerSpec": {
        "imageUri": "CONTAINER_IMAGE_URI"
      },
      "classMethods": [
        {"name": "query", "api_mode": "", "parameters": {"type": "object", "properties": {"message": {"type": "string"}}, "required": ["message"]}},
        {"name": "stream_query", "api_mode": "async_stream", "parameters": {"type": "object", "properties": {"message": {"type": "string"}}, "required": ["message"]}}
      ],
      "deploymentSpec": {
        "keepAliveProbe": {
          "httpGet": {
            "path": "/is_busy",
            "port": 8080
          },
          "maxSeconds": 3600
        }
      }
    }
  }' )
```

The response is a long-running operation; the agent is deployed only when that operation is done without `error`. Poll its `name` as in [manage-deployed-agents.md](./manage-deployed-agents.md#wait-for-the-operation) (not in the official docs).

## Options / Props

| Name | Type | Default | Description |
|---|---|---|---|
| `source_packages` | `list[str]` | — | Dockerfile (SDK): source files plus the `Dockerfile`. |
| `image_spec` | — | — | Dockerfile (SDK): `{}` tells Agent Runtime to use the Dockerfile. Replaces `entrypoint_module`, `entrypoint_object` and `requirements_file`. |
| `container_spec.image_uri` | — | — | Container image (SDK): URI of the image in Artifact Registry, such as `us-central1-docker.pkg.dev/my-project/my-repo/my-image:tag`. |
| `spec.sourceCodeSpec.inlineSource.sourceArchive` | — | — | Dockerfile (REST): Base64-encoded `.tar.gz` (maximum 8 MB) with the `Dockerfile` and sources at the archive root. |
| `spec.sourceCodeSpec.imageSpec` | — | — | Dockerfile (REST): `{}` to use the Dockerfile. |
| `spec.containerSpec.imageUri` | — | — | Container image (REST): Image URI in Artifact Registry. |
| `class_methods` / `spec.classMethods` | `list[dict]` | — | Both: Optional; declare supported operations if the container implements `/api/reasoning_engine` or `/api/stream_reasoning_engine`, so that `query` and `streamQuery` work. |

## Notes

- The REST calls return a long-running `Operation` that resolves to the deployed `ReasoningEngine` resource once the container build and deployment complete; poll or wait for it before using the agent.
- Container image deployment with the Agent Platform SDK: the source says to "install a version of `google-cloud-aiplatform` satisfying `>=1.144`", which applies to the `vertexai` SDK. The SDK examples on this page use `agentplatform.Client` (`client.runtimes.create`), which comes from the separate `google-cloud-agentplatform` package; install that package for them (see setup.md, "Install the SDK"). The source states no minimum version of `google-cloud-agentplatform` for container images; first build and push the image to Artifact Registry (see "Bring your own container" in the setup guide).
- If the container runs the ADK API server (such as `npx adk api_server` for TypeScript or `AdkWebServer` for Java), call its `/run` and `/run_sse` endpoints through the underlying API proxy (`/api/run` and `/api/run_sse`). The ADK Go `agentengine` launcher exposes `/api/reasoning_engine` and `/api/stream_reasoning_engine`.
- Dockerfile builds can also be deployed with Terraform (see the Agent Runtime Terraform page).
- The source also shows Go, TypeScript and Java Dockerfiles; they differ only in the build stage and `CMD` (all `EXPOSE 8080`, listening on `0.0.0.0`). Omitted here.
- The source's REST example for a Dockerfile deployment (`tar -czf /tmp/source.tar.gz Dockerfile main.py requirements.txt` followed by a `curl` whose `-d` JSON embeds `$(base64 < /tmp/source.tar.gz | tr -d '\n')`) is omitted: the `curl` runs even when `tar` fails, the whole base64-encoded archive becomes one command-line argument (which can exceed the OS argument-length limit), and the file list leaves out the `agent.py` of the example file structure. The request is `POST https://LOCATION-aiplatform.googleapis.com/v1/projects/PROJECT_ID/locations/LOCATION/reasoningEngines` with `displayName`, `spec.sourceCodeSpec.inlineSource.sourceArchive` and `spec.sourceCodeSpec.imageSpec` (`{}`) as described above; the archive holds the `Dockerfile` and every file the container needs at start-up at its root (for the example file structure: `Dockerfile`, `agent.py`, `main.py`, `requirements.txt`, the same list as `source_packages` in the SDK example). If you script it, stop when `tar` fails and send the JSON body from a file (`curl --data-binary @FILE`) instead of a command-line argument.
- Try deployments in a disposable project first; each deployment builds and runs a container.
- Keep-alive probe: the source's container image examples set no `keep_alive_probe`, while its keep-alive section says `http_get.path` is "Required when specifying `http_get` (and always required for prebuilt container image deployments)"; the official page does not reconcile the two (see the Source inconsistency note in [deploy-an-agent-configuration.md](./deploy-an-agent-configuration.md)). The examples here follow the keep-alive section.
- Adapted from the official docs: the container image examples were `client.runtimes.create(config={"container_spec": {"image_uri": "CONTAINER_IMAGE_URI"}, ...})` and a REST body with only `spec.containerSpec.imageUri`; they now add the probe. SDK: google-cloud-agentplatform 2.10.0 `agentplatform/_genai/runtimes.py` sets `runtime_spec = {}` for `container_spec`, so the check that rejects `keep_alive_probe` without code or a container spec does not apply, and `_generate_deployment_spec_or_raise` puts the probe in `deployment_spec["keep_alive_probe"]` (`KeepAliveProbe` fields `http_get` (`path`, `port`) and `max_seconds`). REST: Discovery `aiplatform.v1` `ReasoningEngineSpec.deploymentSpec` -> `ReasoningEngineSpecDeploymentSpec.keepAliveProbe` -> `KeepAliveProbe` (`httpGet`, `maxSeconds`, "Can be a maximum of 3600 seconds (1 hour)") -> `KeepAliveProbeHttpGet` (`path` "Required.", `port`).
- Adapted from the official docs: the source does not show the contents of `requirements.txt`. The pins above installed from this file into a new Python 3.12 virtual environment (with pydantic 2.14.4 and starlette 1.10.0 as dependencies), and `uvicorn main:app` with the runtime-contract.md server split this way into `agent.py` and `main.py` started and answered `GET /` and a `query` / `stream_query` request with `200`; the image itself (`python:3.13-slim`) was not built.
- Adapted from the official docs: the `.dockerignore` above is not in the source; its syntax follows the Docker build context documentation (https://docs.docker.com/build/concepts/context/).
- Corrected from the official docs: the Dockerfile copied the whole build context with `COPY . .`. With the SDK `source_packages` deployment only the listed files are uploaded, but the same Dockerfile used in a local `docker build` would copy every file in the directory; list the files your server needs (or add a `.dockerignore`).
- Adapted from the official docs: the three examples left `class_methods` commented out (SDK) or absent (REST), while the source says to declare the supported operations "in `class_methods` (or `spec.classMethods` in REST) so you can invoke the agent through standard `query` and `streamQuery` requests". google-cloud-agentplatform 2.10.0 `runtimes.py` converts each `class_methods` dict to a `google.protobuf.Struct` (`_to_proto`), so the keys `name` and `api_mode` are sent as written, for `source_packages` / `image_spec` and for `container_spec`; Discovery `aiplatform.v1` `ReasoningEngineSpec.classMethods` is an array of free-form objects ("Declarations for object class methods in OpenAPI specification format"). The declarations here also add `parameters` with a required string `message`.
- Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/deploy-an-agent (retrieved 2026-11-21; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source's `curl` commands have no `--fail-with-body`.
- Corrected from the official docs: the source's `-H "Authorization: Bearer $(gcloud auth print-access-token)"` puts the token in curl's process arguments; the examples read it into `TOKEN` and pass it as a header file (`man curl` 8.7.1, `-H`: "This option can take an argument in @filename style" ... "Added in 7.55.0."; `printf` is a shell builtin, `<(...)` needs bash or zsh). These examples need curl 7.76.0 or later (`--fail-with-body`; `-H @file` needs 7.55.0); `man curl` 8.7.1 ends the `--fail-with-body` entry with "Added in 7.76.0.". `-q` is the first argument because for `-q, --disable` the manual says "If used as the first parameter on the command line, the curlrc config file is not read or used.", so a `trace` line in `.curlrc` cannot write the headers to a file. The subshell starts with `set +x` (no tracing of the token) and `set +a` (an inherited `set -a` would export `TOKEN` to `curl`), and `unset` at its start also drops an inherited `export TOKEN`; `TOKEN` does not stay in the calling shell.

- Adapted from the official docs: the Dockerfile comment `# Start an ADK API server or custom FastAPI server on 0.0.0.0:8080:` is replaced with `# Start the custom FastAPI server (main:app) on 0.0.0.0:8080:`, because the `CMD` after it, `uvicorn main:app`, starts the runtime-contract.md server, which does not serve the ADK API server routes (`/run`, `/run_sse`, `/apps/{app_name}/users/{user_id}/sessions`).
## Related

- [deploy-an-agent.md](./deploy-an-agent.md)
- [deploy-an-agent-configuration.md](./deploy-an-agent-configuration.md)
- [runtime-contract.md](./runtime-contract.md)
- [use-an-agent.md](./use-an-agent.md)
