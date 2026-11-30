---
source: https://docs.cloud.google.com/service-infrastructure/docs/manage-config
---

# Managing service configurations

How to submit, validate and retrieve service configurations with the Service Management API: source file formats, `gcloud endpoints services deploy`, the `configs:submit` call, change reports with `services:generateConfigReport`, and configuration version history. A service configuration is a specification that describes different aspects of a managed service.

## Signature / Usage

Before running the API examples, complete the setup in the Service Management getting-started page; `gcurl` is the alias defined there.

### Submit source files

Source files can be OpenAPI v2, a Protocol Buffers descriptor, or `google.api.Service` in JSON or YAML. The Service Management API does not take `.proto` files; generate descriptors first:

Adapted (not in the official docs): removed the `$ ` shell prompt from the command lines so the block can be pasted into a shell as is.

```bash
protoc hello.proto --include_source_info --include_imports --descriptor_set_out=service.descriptors *.proto
```

The recommended way to submit source files is the gcloud CLI.

Adapted (not in the official docs): the bracketed placeholder `[a list of service configuration source files]` is a shell glob pattern, replaced by upper-case placeholders. The `$ ` shell prompt is also removed from the command lines so the block can be pasted into a shell as is.

```bash
gcloud auth login
gcloud endpoints services deploy SERVICE_CONFIG_FILE_1 SERVICE_CONFIG_FILE_2
```

An example OpenAPI definition (`hello.json`) for the direct API call:

```json
{
  "swagger": "2.0",
  "info": {
    "title": "Hello Endpoints API.",
    "description": "Hello Endpoints API.",
    "version": "v1"
  },
  "host": "endpointsapis.appspot.com",
  "schemes": ["https"],
  "paths": {
    "/v1/hello": {
      "get": {
        "tags": ["endpointsapis"],
        "operationId": "GetHello",
        "description": "Returns \"Hello\" with given name in the response.",
        "parameters": [
          {
            "name": "name",
            "description": "Name to be greeted.",
            "in": "query",
            "type": "string"
          }
        ],
        "responses": {
          "default": {
            "description": "Successful operation",
            "schema": {
              "$ref": "#/definitions/GetHelloResponse"
            }
          }
        }
      }
    }
  },
  "definitions": {
    "GetHelloResponse": {
      "description": "Response message for GetHello method.",
      "type": "object",
      "properties": {
        "response": {
          "description": "String of \"Hello \" + `name` provided in the request.",
          "type": "string"
        }
      }
    }
  }
}
```

Adapted (not in the official docs): the request body is valid double-quoted JSON (the source used single-quoted keys and a trailing comma, and a `serviceName` field that is not part of the request body). The `$ ` shell prompt is also removed from the command lines so the block can be pasted into a shell as is.

```bash
gcurl -d "{
  \"configSource\": {
    \"files\": [
      {
        \"fileContents\": \"$(base64 hello.json | sed ':a;N;$!ba;s/\n//g')\",
        \"fileType\": \"OPEN_API_JSON\",
        \"filePath\": \"hello.json\"
      }
    ]
  }
}" https://servicemanagement.googleapis.com/v1/services/endpointsapis.appspot.com/configs:submit
```

### Generate a configuration report

Call `services.generateConfigReport` before submitting a new version. The version compared against is set with the `old_config` field; skip it to compare against the latest version.

Adapted (not in the official docs): valid double-quoted JSON without the trailing comma. The `$ ` shell prompt is also removed from the command lines so the block can be pasted into a shell as is.

```bash
gcurl -d "{
  \"newConfig\": {
    \"@type\": \"type.googleapis.com/google.api.servicemanagement.v1.ConfigSource\",
    \"files\": [
      {
        \"fileContents\": \"$(base64 hello.json | sed ':a;N;$!ba;s/\n//g')\",
        \"fileType\": \"OPEN_API_JSON\",
        \"filePath\": \"hello.json\"
      }
    ]
  }
}" https://servicemanagement.googleapis.com/v1/services:generateConfigReport
```

### List and get configuration versions

Adapted (not in the official docs): removed the `$ ` shell prompt from the command lines so the block can be pasted into a shell as is.

```bash
# List the service configuration history for a managed service.
gcurl https://servicemanagement.googleapis.com/v1/services/endpointsapis.appspot.com/configs
```

Adapted (not in the official docs): removed the `$ ` shell prompt from the command lines so the block can be pasted into a shell as is.

```bash
# Get a specific version of the service configuration for a managed service.
gcurl https://servicemanagement.googleapis.com/v1/services/endpointsapis.appspot.com/configs/2016-07-16r0
```

## Options / Props

### Service Management API methods

| Task | Method |
|---|---|
| Submit configurations | `services.configs.create` or `services.configs.submit` |
| Retrieve configurations | `services.configs.list` and `services.configs.get` |
| Change report between two configurations | `services.generateConfigReport` |

### Source file formats

| Format | `fileType` used in the example |
|---|---|
| OpenAPI v2 | `OPEN_API_JSON` |
| Protocol Buffers descriptor | generated with `protoc` (not `.proto` files) |
| `google.api.Service` in JSON or YAML | |

## Notes

- Corrected from the official docs: the submit and report bodies were written as `-d "{ 'serviceName': ..., 'fileContents': '$(base64 ...)', ... 'filePath': 'hello.json', ... }"` (single-quoted keys and values, trailing commas), which is not valid JSON; `serviceName` is not a property of `SubmitConfigSourceRequest` in the Discovery document (it is the `{serviceName}` path segment). The command substitution is unchanged.
- Adapted from the official docs: `gcloud endpoints services deploy [a list of service configuration source files]` became `SERVICE_CONFIG_FILE_1 SERVICE_CONFIG_FILE_2`.
- `.proto` files: the Discovery document for Service Management API v1 (`ConfigFile.fileType`) lists `PROTO_FILE`: "Uncompiled Proto file. Used for storage and display purposes only, currently server-side compilation is not supported." and "A file of this type can only be included if at least one file of type FILE_DESCRIPTOR_SET_PROTO is included." So `.proto` files can be submitted next to a descriptor set, but the descriptor set is what configures the service.
- Submitted configurations do not take effect until a rollout is created; see the rollout page. The Service Management API keeps a version history of submitted configurations.
- The JSON response examples (they contain `...` elisions) and the second report example (comparing against configuration version `2016-07-29r10` by adding an `oldConfig` member of `@type` `type.googleapis.com/google.api.servicemanagement.v1.ConfigRef` with a `name` such as `services/endpointsapis.appspot.com/configs/2016-07-29r10`) are omitted.
- Boundary: the generated Service Management REST pages are covered by `gcp-foundation`; Cloud Endpoints deployment of OpenAPI documents is in the Endpoints categories of this skill.
- Source: https://docs.cloud.google.com/service-infrastructure/docs/manage-config (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes the shell commands with a leading `$ ` prompt; the prompt is removed so each block can be copied and run as is (no output lines are mixed into these blocks).

## Related

- [manage-services.md](./manage-services.md)
- [rollout.md](./rollout.md)
- [service-management-getting-started.md](./service-management-getting-started.md)
