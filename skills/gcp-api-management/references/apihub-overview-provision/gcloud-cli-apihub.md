---
source: https://docs.cloud.google.com/apigee/docs/apihub/gcloud-cli-apihub
---

# Use the gcloud CLI for API hub

The `gcloud apihub` command group manages API hub resources from the command line: registering APIs, creating versions and specifications, managing deployments, configuring attributes and plugins, and deploying an API hub MCP server on an attached Apigee runtime. Applies to **Apigee** and **Apigee hybrid**.

## Signature / Usage

### Register, list and version APIs

Adapted (not in the official docs): `gcloud CLI apihub` is written `gcloud apihub`, the command name in the gcloud 593.0.0 help. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud apihub apis create --api="my-api" --display-name="My New API" --project="${PROJECT}" --location="${LOCATION}"
```

Adapted (not in the official docs): `gcloud CLI apihub` is written `gcloud apihub`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud apihub apis list --project="${PROJECT}" --location="${LOCATION}"
```

Adapted (not in the official docs): `gcloud CLI apihub` is written `gcloud apihub`. Also, shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
gcloud apihub apis versions create "v1" --api="my-api" --display-name="Version 1.0" --project="${PROJECT}" --location="${LOCATION}"
```

### Deploy an MCP server with a single tool

Adapted (not in the official docs): `gcloud CLI apihub` is written `gcloud apihub`.

```bash
gcloud apihub locations configure-and-deploy-server LOCATION \
    --project=PROJECT_ID \
    --mcp-tools='tool-id=TOOL_ID,description=TOOL_DESCRIPTION,operation=OPERATION_RESOURCE_NAME' \
    --apigee-x-environment=APIGEE_ENVIRONMENT \
    --apigee-x-proxy=PROXY_NAME \
    --apigee-x-target-project=TARGET_PROJECT_ID
```

### Deploy an MCP server from a tools specification file

Adapted (not in the official docs): `gcloud CLI apihub` is written `gcloud apihub`.

```bash
gcloud apihub locations configure-and-deploy-server LOCATION \
    --project=PROJECT_ID \
    --mcp-tools-from-file=FILE_PATH \
    --apigee-x-environment=APIGEE_ENVIRONMENT \
    --apigee-x-proxy=PROXY_NAME \
    --apigee-x-target-project=TARGET_PROJECT_ID
```

`tools.yaml` entries (`operation` or `http_operation`):

```yaml
- tool_id: TOOL_ID_1
  description: TOOL_DESCRIPTION_1
  operation: OPERATION_RESOURCE_NAME_1
```

```yaml
- tool_id: TOOL_ID_2
  description: TOOL_DESCRIPTION_2
  http_operation:
    spec: SPEC_RESOURCE_NAME
    path: API_PATH
    method: HTTP_METHOD
```

### Deploy asynchronously and poll

Adapted (not in the official docs): `gcloud CLI apihub` is written `gcloud apihub`.

```bash
gcloud apihub locations configure-and-deploy-server LOCATION \
    --project=PROJECT_ID \
    --mcp-tools='tool-id=TOOL_ID,description=TOOL_DESCRIPTION,operation=OPERATION_RESOURCE_NAME' \
    --apigee-x-environment=APIGEE_ENVIRONMENT \
    --apigee-x-proxy=PROXY_NAME \
    --apigee-x-target-project=TARGET_PROJECT_ID \
    --async
```

Adapted (not in the official docs): `gcloud CLI apihub` is written `gcloud apihub`.

```bash
gcloud apihub operations describe OPERATION_ID \
    --location=LOCATION --project=PROJECT_ID
```

## Options / Props

### Environment variables used in the source's examples

| Variable | Description |
|---|---|
| `$PROJECT` | Your Google Cloud project ID. |
| `$LOCATION` | Location of your API hub resources (for example, `us-central1`). |
| `$API` | ID of your API resource. |
| `$VERSION` | ID of a specific API version. |
| `$SPEC` | ID of an API specification. |
| `$DEPLOYMENT` | ID of an API deployment. |

### Common command groups

| Command group | Description |
|---|---|
| `apis` | Manage top-level API resources. |
| `apis versions` | Manage versions associated with an API. |
| `apis versions specs` | Manage API specifications. |
| `deployments` | Manage API deployments. |
| `attributes` | Manage user-defined and system attributes. |
| `runtime-project-attachments` | Manage attachments for runtime projects. |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Corrected from the official docs: the source writes every command as `gcloud CLI apihub ...` (for example `gcloud CLI apihub apis create`); the gcloud 593.0.0 help names the commands `gcloud apihub ...`.
- Creating a new API requires a display name and an ID passed with `--api`. Creating resources without specifying an ID is not supported in the CLI. For `apis create` and `update` the `--api` flag must specify the resource ID; positional arguments for IDs are not supported for the top-level API resource.
- The `--filter` flag performs client-side filtering: gcloud fetches all resources from the backend and filters them locally, which may affect performance for large collections.
- `configure-and-deploy-server` (MCP servers on Apigee X only, per the gcloud help): if a proxy with the specified `--apigee-x-proxy` name already exists in the target Apigee environment, the command creates a new revision and completely replaces the previous revision's tool set, so include the complete set of tools. Use the `^DELIM^` alternate-delimiter syntax (for example `--mcp-tools='^|^tool-id=...|description=...|operation=...'`) when a value contains a comma. `--apigee-x-proxy-display-name` and `--apigee-x-proxy-description` set the proxy display name and description. Try it in a disposable environment first.
- Source inconsistency: the source says the version of `apis versions create` can be given positionally or with a `--version` flag; the gcloud 593.0.0 help synopsis lists `VERSION` as a positional argument with `--api`.
- Omitted blocks: the source's `specs create` example (`--contents='{"openapi": "3.0.0", ...}'` contains `...` and omits the required spec-type flag group of `apihub apis versions specs create`), the alternate-delimiter and display-name MCP examples, and `gcloud init` / `gcloud auth login` (written `gcloud CLI init` / `gcloud CLI auth login` in the source; see `gcp-cli` for gcloud authentication).
- The group list and flags are in https://docs.cloud.google.com/sdk/gcloud/reference/apihub.
- Source: https://docs.cloud.google.com/apigee/docs/apihub/gcloud-cli-apihub (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [register-api.md](./register-api.md)
- [api-hub-resource-concepts.md](./api-hub-resource-concepts.md)
- [provision-cli.md](./provision-cli.md)
