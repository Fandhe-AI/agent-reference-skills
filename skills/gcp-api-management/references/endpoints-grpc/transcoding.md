---
source: https://docs.cloud.google.com/endpoints/docs/grpc/transcoding
---

# Transcoding HTTP/JSON to gRPC

Cloud Endpoints supports protocol transcoding so that clients can access a gRPC API over HTTP/JSON; ESP transcodes HTTP/JSON to gRPC. Transcoding is enabled by default, but explicit mappings through `google.api.http` annotations in the `.proto` file (recommended) or `http.rules` in the service configuration YAML are strongly preferable. The examples use the Bookstore sample (`http_bookstore.proto`).

## Signature / Usage

### Default call without configuration

```bash
curl -XPOST http://mydomain/endpoints.examples.bookstore.Bookstore/ListShelves
```

### Map a `Get` method

```text
// Returns a specific bookstore shelf.
rpc GetShelf(GetShelfRequest) returns (Shelf) {
  // Client example - returns the first shelf:
  //   curl http://DOMAIN_NAME/v1/shelves/1
  option (google.api.http) = { get: "/v1/shelves/{shelf}" };
}

...
// Request message for GetShelf method.
message GetShelfRequest {
  // The ID of the shelf resource to retrieve.
  int64 shelf = 1;
}
```

### Configure transcoding in YAML (ESP only)

```text
http:
  rules:
  ...
  #
  # 'GetShelf' is available via the GET HTTP verb and '/shelves/{shelf}' URL
  # path, where {shelf} is the value of the 'shelf' field of 'GetShelfRequest'
  # protobuf message.
  #
  # Client example - returns the first shelf:
  #   curl http://DOMAIN_NAME/v1/shelves/1
  #
  - selector: endpoints.examples.bookstore.Bookstore.GetShelf
    get: /v1/shelves/{shelf}
  ...
```

### Deploy HTTP rules

Adapted (not in the official docs): replaced the `<your-local-googleapis-folder>` angle-bracket placeholder with an upper-case placeholder, because a pasted `<...>` is read by the shell as a redirection.

```bash
git clone https://github.com/googleapis/googleapis

GOOGLEAPIS_DIR=YOUR_LOCAL_GOOGLEAPIS_FOLDER
```

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
protoc \
    --include_imports \
    --include_source_info \
    "--proto_path=${GOOGLEAPIS_DIR}" \
    --proto_path=. \
    --descriptor_set_out=api_descriptor.pb \
    http_bookstore.proto
```

```bash
gcloud endpoints services deploy api_descriptor.pb api_config.yaml api_config_http.yaml
```

### ESP ports for `HTTP1.1` (ESPv1 only)

```yaml
args: [
  "--http_port", "8080",
  "--ssl_port", "443",  # enable SSL port at 443 to serve https requests
  "--backend",  "grpc://127.0.0.1:8081",  # gRPC backend.
  "--service", "SERVICE_NAME",
  "--rollout_strategy", "managed",
]
```

### Call the service over HTTP

Adapted (not in the official docs): quoted the URL that contains `?`, because zsh treats an unquoted `?` as a glob pattern, and `http://` is changed to `https://` because the request sends the API key; this needs ESP with SSL (`--ssl_port` above).

```bash
curl -d '{"theme":"Music"}' "https://${ESP_IP}/v1/shelves?key=${KEY}"
```

## Options / Props

### `google.api.http` annotation parts

| Part | Meaning |
|------|---------|
| `option (google.api.http)` | marks the method as a gRPC HTTP mapping annotation |
| `get` / `post` | the HTTP verb the method maps to |
| `"/v1/shelves/{shelf}"` | URL path template; `{shelf}` supplies the `shelf` field of the request message (shortcut for `{shelf=*}`) |
| `body: "shelf"` | the JSON request body is used as the `shelf` field |
| `body: "*"` | every field not bound by the path template is mapped to the request body |

### Ports and protocols

| Setting | Detail |
|---------|--------|
| Default POST mapping | `POST` to `GRPC_SERVICE_FULL_NAME/METHOD_NAME` with the request message as JSON is supported by default |
| ESPv1 with SSL | `--ssl_port` serves both gRPC and `HTTP1.1` on one port |
| ESPv1 without SSL | `--http_port` for `HTTP1.1` and `--http2_port` for gRPC; the two cannot share a port without SSL |
| ESPv2 | `--listener_port` works for both HTTP and gRPC |

## Notes

- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- The source says "ESP transcodes HTTP/JSON to gRPC"; the YAML-based approach is not supported by ESPv2, and the `--ssl_port` / `--http_port` / `--http2_port` sections apply only to ESPv1.
- Do not add a mapping for `POST` on `GRPC_SERVICE_FULL_NAME/METHOD_NAME` in `google.api.http` or in `http.rules`; this results in a "duplicate http pattern" error.
- `gcloud endpoints services deploy` supports only one proto descriptor file, and it must be the first file in the arguments. For multiple gRPC services in different proto files, combine them into one descriptor with `protoc`.
- Every field provided in a request message must contain a valid value: `mygateway.dev?book_id=0` is valid, `mygateway.dev?book_id=` is not and must be removed or given an integer. If the output is binary, you might be hitting the HTTP2 port.
- Adapted from the official docs: the `create` example sends the API key as a query parameter; the source writes it with `http://` and says to use the same URL with `https://` if you're using SSL. The example uses `https://` so the key is not sent unencrypted, which needs SSL on ESP (the source links "Enabling SSL", https://docs.cloud.google.com/endpoints/docs/grpc/enabling-ssl). `CreateShelf` requires an API key.
- Corrected from the official docs: the placeholder `GOOGLEAPIS_DIR=<your-local-googleapis-folder>`.
- Recommended design: resource-oriented APIs with standard methods `List`, `Get`, `Create`, `Update`, `Delete`; custom methods are not as straightforward to map. The fragments with `...` are verbatim from the source.
- Not shown: the `List` mapping block, the `Create` mapping blocks (`post` with `body: "shelf"` and the wildcard `body: "*"` variant), the `GetBook` multi-capture block, the `--http_port` / `--http2_port` args block and the GET response sample.
- Source: https://docs.cloud.google.com/endpoints/docs/grpc/transcoding (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the URLs that contain `?` are quoted; the source leaves them unquoted, and zsh (the macOS default shell) treats an unquoted `?` as a glob pattern and stops with `no matches found`.

## Related

- [grpc-service-config.md](./grpc-service-config.md)
- [deploy-endpoints-config.md](./deploy-endpoints-config.md)
