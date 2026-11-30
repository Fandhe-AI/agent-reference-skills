---
source: https://docs.cloud.google.com/api-gateway/docs/grpc-service-config
---

# Configure a gRPC service

A gRPC service is defined in one or more `.proto` files compiled with `protoc`. To have API Gateway manage it, you also supply a service configuration in one or more YAML files that define authentication, quotas, HTTP mappings and more. The schema is the `google.api.Service` proto message.

## Signature / Usage

### Service configuration overview

The top of the YAML file gives basic information such as `name` and `title`; subsections configure which APIs are served, how callers are authenticated, API key restrictions and HTTP REST access.

```yaml
type: google.api.Service
config_version: 3
name: calendar.googleapis.com
title: Google Calendar API
apis:
- name: google.calendar.v3.Calendar
authentication:
  providers:
  - id: google_calendar_auth
    jwks_uri: https://www.googleapis.com/oauth2/v1/certs
    issuer: https://securetoken.google.com
  rules:
  - selector: "*"
    requirements:
      provider_id: google_calendar_auth
backend:
  rules:
    - selector: "*"
      address: grpcs://my-service-98sdf8sd0-uc.a.run.app
```

### Basic configuration (Bookstore sample)

The Bookstore interface definition, `bookstore.proto`:

```protobuf
syntax = "proto3";

package endpoints.examples.bookstore;

option java_multiple_files = true;
option java_outer_classname = "BookstoreProto";
option java_package = "com.google.endpoints.examples.bookstore";

import "google/protobuf/empty.proto";

service Bookstore {
  rpc ListShelves(google.protobuf.Empty) returns (ListShelvesResponse) {}
  rpc CreateShelf(CreateShelfRequest) returns (Shelf) {}
  rpc GetShelf(GetShelfRequest) returns (Shelf) {}
  rpc DeleteShelf(DeleteShelfRequest) returns (google.protobuf.Empty) {}
  rpc ListBooks(ListBooksRequest) returns (ListBooksResponse) {}
  rpc CreateBook(CreateBookRequest) returns (Book) {}
  rpc GetBook(GetBookRequest) returns (Book) {}
  rpc DeleteBook(DeleteBookRequest) returns (google.protobuf.Empty) {}
}

message Shelf {
  int64 id = 1;
  string theme = 2;
}

message Book {
  int64 id = 1;
  string author = 2;
  string title = 3;
}
```

The Bookstore service configuration, `api_config.yaml`, is the simplest service configuration: it defines a service named `*.apigateway.PROJECT_ID.cloud.goog` (`PROJECT_ID` is your Google Cloud project ID) and exposes the API `endpoints.examples.bookstore.Bookstore` defined in `bookstore.proto`.

Adapted (not in the official docs): quoted the `name` value, because an unquoted YAML scalar starting with `*` is read as an alias; the Get started with API Gateway and Cloud Run for gRPC page writes it quoted.

```yaml
type: google.api.Service
config_version: 3

name: "*.apigateway.PROJECT_ID.cloud.goog"

title: Bookstore gRPC API
apis:
- name: endpoints.examples.bookstore.Bookstore
```

### Rules and selectors

Example 1 (affecting the entire service):

```yaml
usage:
  rules:
  # Allow unregistered calls for all methods.
  - selector: "*"
    allow_unregistered_calls: true
```

Example 2 (affecting a single method): require API key validation for all methods except `ListShelves`.

Adapted (not in the official docs): the selector is written `endpoints.examples.bookstore.Bookstore.ListShelves`; the source writes `BookStore`, which does not match the `service Bookstore` defined in `bookstore.proto`.

```yaml
usage:
  rules: # IMPORTANT: ONLY LAST MATCHING RULE IS APPLIED
  # Disable API key validation on just the ListShelves method
  # while requiring an API key for the rest of the API.
  - selector: "*"
    allow_unregistered_calls: false
  - selector: "endpoints.examples.bookstore.Bookstore.ListShelves"
    allow_unregistered_calls: true
```

### Quotas

Define metrics in the top-level `metrics` section, limits in `quota.limits`, and the cost per method in `quota.metric_rules`:

```yaml
metrics:
  - name: "read-requests"
    display_name: "Read requests"
    value_type: INT64
    metric_kind: DELTA
quota:
  limits:
    - name: "read-limit"
      metric: "read-requests"
      unit: "1/min/{project}"
      values:
        STANDARD: 1000
  metric_rules:
    - selector: "endpoints.examples.bookstore.Bookstore.ListShelves"
      metric_costs:
        "read-requests": 1
```

### Annotations (HTTP rules only)

HTTP options can be set in the `proto` file with the options mechanism (annotations are defined in `annotations.proto`) instead of YAML. The block is shown in a `text` fence because the source mixes a proto annotation and its YAML equivalent in one block:

Adapted (not in the official docs): the selector is written `endpoints.examples.bookstore.Bookstore.ListShelves`; the source writes `BookStore`, which does not match the `service Bookstore` defined in `bookstore.proto`.

```text
rpc ListShelves(google.protobuf.Empty) returns (ListShelvesResponse) {
    option (google.api.http) = { get: "/v1/shelves" };
}


# The preceding annotation is equivalent to the following service configuration:

http:
  rules:
  - selector: endpoints.examples.bookstore.Bookstore.ListShelves
    get: '/v1/shelves'
```

## Options / Props

### Service configuration subsections

| Subsection | Purpose |
|---|---|
| `authentication` | Specifies how callers are authenticated. |
| `backend` | Controls remote backend routing. |
| `http` | Defines the rules for mapping an RPC method to one or more HTTP REST API methods. |
| `usage` | Lets you selectively enable and disable API key validation. |

### Selector syntax

| Rule | Detail |
|---|---|
| Form | A comma-separated list of qualified names defined in the service: method, message, field, enum or enum values. |
| Wildcard | The last segment can be `*`, matching any suffix; only at the end of a name and only for a whole segment. `foo.*` is allowed; `foo.b*` and `foo.*.bar` are not. |
| Default | `*` by itself configures a default for all applicable elements. |
| Evaluation | Rules are evaluated sequentially; the last matching rule in declaration order is applied. |

## Notes

- Multiple YAML files: when deployed, each file is converted to a `google.api.Service` proto message and the messages are merged with proto merging semantics. Singular scalar fields in the latter replace the former, singular embedded messages are merged, and repeated fields are concatenated. Merging is order sensitive: the second service configuration overrides the first. For example, the Bookstore sample keeps basic configuration in `api_config.yaml` and HTTP rules in `api_config_http.yaml`.
- If an option is given both as a proto annotation and in the service configuration YAML, the service configuration overrides the annotation. Use annotations when the option is invariant over all usages of the interface definition.
- Corrected from the official docs: `name: *.apigateway.PROJECT_ID.cloud.goog` was quoted.
- `allow_unregistered_calls: true` (Example 1 and the `ListShelves` rule in Example 2) means calls matching that selector need no API key.
- Corrected from the official docs: Example 2 and the annotation example used the selector `endpoints.examples.bookstore.BookStore.ListShelves` (capital S in `BookStore`), while the proto on the same page defines `service Bookstore` in `package endpoints.examples.bookstore` and the quota example uses `endpoints.examples.bookstore.Bookstore.ListShelves`. A selector is a qualified name defined in the service, so the `BookStore` form would not match `ListShelves`.
- Quota caution (source): API Gateway applies `metrics` and `quota` to the entire API rather than to one API config. Any metric or limit that a new API config declares replaces the definition for the whole API; renaming or removing a metric makes any gateway still serving an earlier API config reject calls to its quota-enforced methods with the gRPC status code `Internal`. Quotas are described further in the Cloud Endpoints "Configuring quotas" page.
- Source: https://docs.cloud.google.com/api-gateway/docs/grpc-service-config (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [grpc-overview.md](./grpc-overview.md)
- [get-started-cloud-run-grpc.md](./get-started-cloud-run-grpc.md)
