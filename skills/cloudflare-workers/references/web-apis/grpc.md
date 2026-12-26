---
source: https://developers.cloudflare.com/workers/runtime-apis/grpc/
---

# gRPC

Serve gRPC requests, or call a gRPC service, from a Worker with `fetch()`. Existing gRPC clients and servers keep using native gRPC over HTTP/2; no Container, TCP listener, or Spectrum application is needed to implement a service in a Worker.

## Signature / Usage

Cloudflare translates between native gRPC and gRPC-Web, because the Fetch API does not expose HTTP/2 trailers. As a server, the Worker receives a gRPC-Web request in `fetch()` and Cloudflare converts the response back to native gRPC (no compatibility flag). As a client, the Worker sends a gRPC-Web request; with outbound conversion enabled, Cloudflare sends native gRPC to the server.

Service definition (`hello.proto`):

```protobuf
syntax = "proto3";

package hello;

service Greeter {
  rpc SayHello(HelloRequest) returns (HelloReply);
  rpc Chat(stream HelloRequest) returns (stream HelloReply);
}

message HelloRequest {
  string name = 1;
}

message HelloReply {
  string message = 1;
}
```

Code generation (`buf.gen.yaml`, with `@connectrpc/connect`, `@bufbuild/protobuf`, `@bufbuild/buf` and `@bufbuild/protoc-gen-es`; then run `buf generate hello.proto`):

```yaml
version: v2
plugins:
  - local: protoc-gen-es
    out: src/gen
    opt: target=js+dts
```

Server Worker (accepts only gRPC-Web because Cloudflare converts incoming native gRPC; set `connect: true` to also accept direct Connect requests):

```ts
import { createConnectRouter } from "@connectrpc/connect";
import { createFetchHandler } from "@connectrpc/connect/protocol";
import { Greeter } from "./gen/hello_pb.js";

const router = createConnectRouter({
  grpcWeb: true,
  grpc: false,
  connect: false,
});

router.service(Greeter, {
  sayHello({ name }) {
    return { message: `Hello, ${name}!` };
  },
  async *chat(requests) {
    for await (const { name } of requests) {
      yield { message: `Hello, ${name}!` };
    }
  },
});

const handlers = new Map(
  router.handlers.map((handler) => [
    handler.requestPath,
    createFetchHandler(handler),
  ]),
);

export default {
  async fetch(request) {
    const handler = handlers.get(new URL(request.url).pathname);
    if (!handler) {
      return new Response("Not found", { status: 404 });
    }
    return handler(request);
  },
} satisfies ExportedHandler;
```

Client Worker (streams requests and responses with `createFetchClient`; `cf.grpcWeb: "convert"` turns on outbound conversion):

```ts
import { createClient } from "@connectrpc/connect";
import { createFetchClient } from "@connectrpc/connect/protocol";
import { createTransport } from "@connectrpc/connect/protocol-grpc-web";
import { Greeter } from "./gen/hello_pb.js";

const transport = createTransport({
  baseUrl: "https://grpc.example.com",
  httpClient: createFetchClient((input, init) =>
    fetch(input, {
      ...init,
      redirect: "manual",
      cf: { grpcWeb: "convert" },
    }),
  ),
  useBinaryFormat: true,
  interceptors: [],
  acceptCompression: [],
  sendCompression: null,
  compressMinBytes: 0,
  readMaxBytes: 65536,
  writeMaxBytes: 65536,
  defaultTimeoutMs: 10000,
});

const client = createClient(Greeter, transport);

export default {
  async fetch(request) {
    if (new URL(request.url).pathname !== "/chat") {
      const reply = await client.sayHello({ name: "Workers" });
      return Response.json({ message: reply.message });
    }

    const firstReply = Promise.withResolvers<void>();
    async function* names() {
      yield { name: "Ana" };
      await firstReply.promise;
      yield { name: "Sam" };
    }

    const greetings: string[] = [];
    for await (const reply of client.chat(names())) {
      greetings.push(reply.message);
      firstReply.resolve();
    }
    return Response.json(greetings);
  },
} satisfies ExportedHandler;
```

## Options / Props

| Connection or transport | Unary | Server streaming | Client streaming | Bidirectional streaming |
| --- | --- | --- | --- | --- |
| Native gRPC client to Worker | Yes | Yes | Yes | Full duplex |
| Worker to native gRPC server with outbound conversion | Yes | Yes | Yes | Full duplex |
| Direct gRPC-Web or Connect over HTTP to Worker | Yes | Yes | Yes | Half duplex only |
| `createGrpcWebTransport()` from `@connectrpc/connect-web` | Yes | Yes | No | No |

| `cf.grpcWeb` | Behavior |
| --- | --- |
| `"passthrough"` | Send the request as gRPC-Web, unless the Worker is handling an incoming native gRPC request. Default for a Worker handling an ordinary HTTP request. |
| `"convert"` | Convert to native gRPC over HTTP/2 and convert the response back to gRPC-Web. The `auto_grpc_convert` compatibility flag makes this the default. |

## Notes

- Inbound: enable gRPC on the zone and use TLS on port `443`; if gRPC is off, Cloudflare returns `403 Forbidden` before the request reaches the Worker. Cloudflare Access does not protect proxied gRPC traffic, so authenticate requests in your service when it handles sensitive data.
- The server example above has no authentication; add it before exposing sensitive methods.
- Return the handler's streaming `Response` directly, even for unary calls: buffering with `arrayBuffer()` and returning a fixed `Content-Length` can make the native client report `invalid envelope flags 128`.
- Disable message compression on native gRPC clients that call the Worker, and leave gRPC-Web trailer frames uncompressed.
- When the incoming request uses native gRPC, Cloudflare always converts outgoing gRPC-Web requests, even with `"passthrough"`. The option does not encode JSON or Protocol Buffers messages.
- If Cloudflare proxies the upstream service, the destination zone needs gRPC enabled. The example limits each message to 64 KiB and each call to 10 seconds. If the upstream returns `404` for a valid method, check the `Content-Type` it accepts: Cloudflare converts `application/grpc-web+proto` to `application/grpc+proto`; for a server that only accepts `application/grpc`, set `application/grpc-web` before `fetch()`.
- Local development runs the `fetch()` handler but does not perform native gRPC conversion: test with gRPC-Web (for example `buf curl --protocol grpcweb` against the URL the dev server prints) and deploy to test native gRPC (`--protocol grpc`).
- To call JavaScript methods on another Worker or Durable Object through a binding, use Workers RPC instead. To run an existing gRPC server binary, see the Containers example (https://developers.cloudflare.com/containers/examples/bidirectional-grpc/).
- Source: https://developers.cloudflare.com/workers/runtime-apis/grpc/ (cloudflare-docs production f49b5fc50, fetched 2026-12-26)

## Related

- [request.md](./request.md)
- [tcp-sockets.md](./tcp-sockets.md)
- [../handlers-context/connect.md](../handlers-context/connect.md)
