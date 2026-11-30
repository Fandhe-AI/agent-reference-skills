---
source: https://docs.cloud.google.com/api-gateway/docs/grpc-overview
---

# gRPC overview (API Gateway)

gRPC is a high performance, open-source universal RPC framework developed by Google. With API Gateway for gRPC you add monitoring, hosting, tracing, authentication and more to gRPC services on Cloud Run, and API Gateway can translate RESTful JSON over HTTP into gRPC requests (transcoding).

## Signature / Usage

A gRPC service is defined as a service with methods, parameters and return types. By default gRPC uses protocol buffers as the Interface Definition Language (IDL) for the service interface and message payloads:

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

To use gRPC with API Gateway you must provide a service configuration (YAML) along with the service definition. It configures runtime behavior: authentication, the APIs included in the service, mappings from HTTP requests to gRPC methods, and special API Gateway settings.

## Options / Props

### Limitations

| Item | Limitation |
|---|---|
| Payload compression | Not yet supported. |
| IDL | Any IDL other than protocol buffers is not supported. |
| Backends | API Gateway only supports Cloud Run gRPC services at this time. |
| Transcoding size | With gRPC transcoding, request and response bodies larger than one megabyte may result in `500 Internal Server Error`. |

## Notes

- Transcoding lets browser clients talk to gRPC servers without special gRPC client library support; HTTP requests are mapped to gRPC methods through the service configuration.
- When the one megabyte size is exceeded, API Gateway request logs show `grpc_json_transcode_failure{request_buffer_size_limit_reached}` or `grpc_json_transcode_failure{response_buffer_size_limit_reached}` in the `responseDetails` field.
- The `getting-started-grpc` sample is available on GitHub in Java, Python, Ruby, Go and Node.js; the Bookstore sample is available in Python and Java (see the source page for the links).
- Source: https://docs.cloud.google.com/api-gateway/docs/grpc-overview (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [grpc-service-config.md](./grpc-service-config.md)
- [get-started-cloud-run-grpc.md](./get-started-cloud-run-grpc.md)
