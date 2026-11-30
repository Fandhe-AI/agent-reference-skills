---
source: https://docs.cloud.google.com/endpoints/docs/grpc/grpc-service-config
---

# Endpoints for gRPC: overview and service configuration

gRPC is an open-source RPC framework in which a client calls methods on a remote server as if it were a local object. Cloud Endpoints works with the Extensible Service Proxy (ESP) or ESPv2 to add an API console, monitoring, hosting, tracing, authentication and more to gRPC services, and ESP / ESPv2 translate RESTful JSON over HTTP into gRPC requests once mapping rules exist. To have Endpoints manage a gRPC service you provide the compiled `.proto` descriptor plus a service configuration in one or more YAML files (a `google.api.Service` message) that defines authentication, quotas, HTTP mappings and more. This page merges the "About Endpoints for gRPC" overview with the service configuration guide.

## Signature / Usage

### Service definition (protocol buffers)

```protobuf
// The greeting service definition.
service Greeter {
  // Sends a greeting
  rpc SayHello (HelloRequest) returns (HelloReply) {}
}

// The request message containing the user's name.
message HelloRequest {
  string name = 1;
}

// The response message containing the greetings
message HelloReply {
  string message = 1;
}
```

### Basic configuration (Bookstore sample)

```yaml
type: google.api.Service
config_version: 3

name: bookstore.endpoints.MY_PROJECT_ID.cloud.goog

title: Bookstore gRPC API
apis:
- name: endpoints.examples.bookstore.Bookstore
```

### Rules and selectors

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

### HTTP annotation in the proto file and the equivalent service configuration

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

### Suppressing linter warnings

```protobuf
service Bookstore {
  // Returns an object.
  // (== suppress_warning versioning-http-version-prefix ==)
  rpc ListShelves(google.protobuf.Empty) returns (ListShelvesResponse) {
      option (google.api.http) = { get: "/v1/shelves" };
  }
}
```

Adapted (not in the official docs): the API name is written `endpoints.examples.bookstore.Bookstore`; the source writes `BookStore`, which does not match the `service Bookstore` defined in the Bookstore proto.

```yaml
type: google.api.Service
name: your_api.endpoints.<producer-project-id>.cloud.goog
title: Bookstore gRPC API
apis:
- name: endpoints.examples.bookstore.Bookstore
documentation:
    overview: |
      A simple Bookstore gRPC API.
      (== suppress_warning documentation-presence ==)
```

## Options / Props

### Service configuration sections

| Section | Purpose |
|---------|---------|
| `authentication` | Specifies how callers are authenticated. |
| `backend` | Controls remote backend routing. |
| `http` | Defines the rules for mapping an RPC method to one or more HTTP REST API methods. |
| `usage` | Lets you selectively enable and disable API key validation. |

### Selector syntax

| Form | Meaning |
|------|---------|
| comma-separated qualified names | method, message, field, enum, or enum values defined in the service |
| `foo.*` | allowed: the wildcard `*` matches any suffix, only at the end of a name and only for a whole segment |
| `foo.b*`, `foo.*.bar` | not allowed |
| `*` by itself | default for all applicable elements |

### Supported compute platforms

| Proxy | Runs on |
|-------|---------|
| ESP | Compute Engine with Docker; Kubernetes, including GKE; a Linux or macOS computer or another cloud provider |
| ESPv2 | Cloud Run; Knative serving; GKE; Compute Engine; Kubernetes |

### Limitations

| Not supported | Detail |
|---------------|--------|
| Payload compression | not yet supported |
| IDL other than protocol buffers | not yet supported |
| App Engine environments | Endpoints supports gRPC services only for GKE, Compute Engine, and Cloud Run (Beta) |

## Notes

- Applies to Cloud Endpoints for gRPC (ESP / ESPv2); the OpenAPI flavour of Endpoints and API Gateway are separate. ESP and ESPv2 are open source and are available as containers in Artifact Registry and as source on GitHub.
- Rules are evaluated sequentially and the last matching rule in declaration order is applied. With multiple YAML files, each is converted to a `google.api.Service` message and merged with proto merging semantics: singular scalar fields in the later file replace earlier ones, singular embedded messages are merged and repeated fields are concatenated. The second file overrides the first.
- HTTP options can instead be annotated in the `proto` file (`annotations.proto`); if both are given, the service configuration overrides the annotation. Use annotations when the option is invariant over all usages of the interface definition.
- `gcloud endpoints services deploy` validates the configuration and prints warnings; linter warnings use the form `<group>-<rule>` (for example `versioning-http-version-prefix`). A wildcard (`versioning-*`) suppresses a whole group, and a directive on a parent element applies to its children.
- `suppress_warning` directives must appear on their own line; YAML block literal markers such as `>` remove newlines, so `overview: >` breaks the suppression.
- Corrected from the official docs: the rules, annotation and suppression examples wrote the selector or API name as `endpoints.examples.bookstore.BookStore` (capital S), while the Bookstore proto declares `service Bookstore` and the basic configuration uses `apis: name: endpoints.examples.bookstore.Bookstore`; selectors and API names are qualified names of elements defined in the service, so the `BookStore` form would not match.
- The `usage` example sets `allow_unregistered_calls: true` for `ListShelves`, which lets that method be called without an API key.
- Not shown: the Google Calendar overview example (a `google.api.Service` with `authentication` and `backend` sections), the full `bookstore.proto`, the "Example 1" wildcard `usage` rule, the links to tutorials, the per-language `getting-started-grpc` / Bookstore sample list, and the lint warning output example.
- Distance: Cloud Run hosting of the backend is in `gcp-run`; the machine-generated `endpoints` gcloud pages are in this skill.
- Source: https://docs.cloud.google.com/endpoints/docs/grpc/grpc-service-config (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/endpoints/docs/grpc/about-grpc (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [transcoding.md](./transcoding.md)
- [configure-endpoints.md](./configure-endpoints.md)
- [deploy-endpoints-config.md](./deploy-endpoints-config.md)
- [authenticating-users.md](./authenticating-users.md)
