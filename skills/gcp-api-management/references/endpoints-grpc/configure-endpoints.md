---
source: https://docs.cloud.google.com/endpoints/docs/grpc/configure-endpoints
---

# Configuring Endpoints for a gRPC service

The configuration files needed for a gRPC service managed by Endpoints: a service name that is unique on Google Cloud, a compiled protocol buffer descriptor (`api_descriptor.pb`) and a gRPC service configuration YAML file (`api_config.yaml`) that names the service, its APIs and usage restrictions. Endpoints uses the name in the YAML file as the name of your service.

## Signature / Usage

### Service name on the `cloud.goog` domain

Adapted (not in the official docs): removed a stray trailing backtick after `cloud.goog`.

```text
YOUR_API_NAME.endpoints.YOUR_PROJECT_ID.cloud.goog
```

### Compile the descriptor

Adapted (not in the official docs): added the missing `\` line continuation after `protoc`, so the arguments are part of the command.

```bash
protoc \
  --proto_path=. \
  --include_imports \
  --include_source_info \
  --descriptor_set_out=api_descriptor.pb \
  bookstore.proto
```

### Configure `api_config.yaml`

```yaml
name: bookstore.endpoints.example-project-12345.cloud.goog
```

```yaml
title: Bookstore gRPC API
```

```yaml
apis:
  - name: endpoints.examples.bookstore.Bookstore
```

```yaml
#
# API usage restrictions.
#
usage:
  rules:
  # ListShelves methods can be called without an API Key.
  - selector: endpoints.examples.bookstore.Bookstore.ListShelves
    allow_unregistered_calls: true
```

## Options / Props

### Service name requirements

| Rule | Requirement |
|------|-------------|
| Domain name length | maximum 253 characters |
| First character of the domain name | lowercase letter |
| Each dot-delimited section: start | lowercase letter |
| Each dot-delimited section: end | must not end with a dash |
| Each dot-delimited section: other characters | lowercase letters, numbers, or dashes |
| Each dot-delimited section: length | maximum 63 characters |
| `cloud.goog` format | `YOUR_API_NAME.endpoints.YOUR_PROJECT_ID.cloud.goog` (Google-managed domain; the project ID makes the name unique) |

### `api_config.yaml` fields used here

| Field | Meaning |
|-------|---------|
| `name` | service name; a DNS-compatible name, recommended to be your API's domain or subdomain |
| `title` | title displayed on the Endpoints Services page in the Google Cloud console |
| `apis:name` | must exactly match the fully-qualified API name in the `.proto` file |
| `usage.rules` | usage restrictions such as API key requirements |

## Notes

- Use your own custom domain (for example `myapi.mycompany.com`) only if you are authorized to use it; before deploying, follow "Verify ownership of the domain" in the Endpoints docs. To use a `cloud.goog` name as the API's domain, read "Configuring DNS on the `cloud.goog` domain".
- If the `protoc` command fails, make sure that your `protoc` version is up-to-date, that `--proto_path` (short form `-I`) names the root directories of imported `.proto` files, and that `--include_imports` is specified. Change `--proto_path` when your `.proto` input files are in a different directory.
- To let clients call the service with HTTP/JSON, annotate the APIs in the `.proto` file (see transcoding).
- The `usage` rule lets `ListShelves` be called without an API key; the other methods keep the API key requirement.
- Corrected from the official docs: the `protoc` example in the source is `protoc` followed by a new line and `--proto_path=. \`, without a continuation after `protoc`. The cloud.goog format block in the source ends with a stray backtick: `` YOUR_API_NAME.endpoints.YOUR_PROJECT_ID.cloud.goog` ``.
- Prerequisites: a Google Cloud project, basic knowledge of configuring a gRPC API service, and gRPC with the gRPC tools installed. The source also links the Java version of the Bookstore sample and the per-language `getting-started-grpc` samples.
- Source: https://docs.cloud.google.com/endpoints/docs/grpc/configure-endpoints (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [grpc-service-config.md](./grpc-service-config.md)
- [deploy-endpoints-config.md](./deploy-endpoints-config.md)
- [authenticating-users.md](./authenticating-users.md)
