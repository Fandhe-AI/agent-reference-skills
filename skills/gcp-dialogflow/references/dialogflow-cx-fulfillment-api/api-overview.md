---
source: https://docs.cloud.google.com/dialogflow/cx/docs/reference/api-overview
---

# Dialogflow CX API Overview

Overview of the ways to call the Dialogflow CX API (client libraries, REST, gRPC), how type, method and field names differ between them, the protocol buffer basics, and the available API versions. If your language is supported, the client libraries are the recommended option.

## Signature / Usage

### REST request form

REST is arranged by resource hierarchies and their methods. For example, the long-running-operation guide polls an operation with this request line (regional host and the same region in the path):

Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/how/long-running-operation

```text
GET https://REGION_ID-dialogflow.googleapis.com/v3/projects/PROJECT_ID/locations/REGION_ID/operations/OPERATION_ID
```

### Naming

- REST: Arranged by resource hierarchies and their methods; field names use camel case, though the service accepts either camel case or snake case.
- Client libraries and gRPC: Arranged by services and their methods.
- gRPC: Field names use snake case.
- Client libraries: Field names use title case, camel case or snake case, depending on what is idiomatic for the language.

### API versions

- V3: Stable, generally available.
- V3Beta1: Used to share the latest, upcoming beta features.

## Options / Props

### Client libraries

| Pros | Cons |
|---|---|
| Maintained by Google. Built-in authentication. Built-in retries. Idiomatic for each language. Efficient protocol buffer HTTP request body. | Not available for all programming languages. |

### REST

| Pros | Cons |
|---|---|
| Simple JSON interface. Well supported by many Google and third-party tools and libraries. | You must build your own client. You must implement authentication. You must implement retries. Less efficient JSON HTTP request body.   REST streaming is not supported by this API. |

### gRPC

| Pros | Cons |
|---|---|
| Supports many programming languages. Efficient protocol buffer HTTP request body. | You must generate your own client from Google-supplied protocol buffers. You must implement authentication. You must implement retries. |

## Notes

- The service is defined with protocol buffers (proto3). Some request or response fields need a basic understanding of protocol buffer well-known types. With REST, proto3 default value behavior may omit fields from a JSON response; they are simply set to the default value.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/how/long-running-operation (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/dialogflow/cx/docs/how/long-running-operation
- Service-level IAM and ADC are covered by `gcp-foundation`, client library patterns by `gcp-client-libraries`.
- Reference documentation: REST at https://docs.cloud.google.com/dialogflow/cx/docs/reference/rest, RPC at https://docs.cloud.google.com/dialogflow/cx/docs/reference/rpc, client libraries at https://docs.cloud.google.com/dialogflow/cx/docs/reference/library/overview.
- Source: https://docs.cloud.google.com/dialogflow/cx/docs/reference/api-overview (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [long-running-operation.md](./long-running-operation.md)
- [intent-manage-api.md](./intent-manage-api.md)
