---
source: https://modelcontextprotocol.io/extensions/auth/oauth-client-credentials#sdk-examples
---

# OAuth Client Credentials (TypeScript SDK)

Connect to a Streamable HTTP MCP server with the OAuth client credentials extension using a client secret.

```bash
npm install @modelcontextprotocol/client
```

```typescript
import {
  Client,
  ClientCredentialsProvider,
  StreamableHTTPClientTransport,
} from "@modelcontextprotocol/client";

const provider = new ClientCredentialsProvider({
  clientId: "my-service",
  clientSecret: "s3cr3t",
  expectedIssuer: "https://auth.example.com",
});

const client = new Client(
  { name: "my-service", version: "1.0.0" },
  { capabilities: {} },
);

const transport = new StreamableHTTPClientTransport(
  new URL("https://mcp.example.com/mcp"),
  { authProvider: provider },
);

await client.connect(transport);

// Use the client
const tools = await client.listTools();
console.log(
  "Available tools:",
  tools.tools.map((t) => t.name),
);

await transport.close();
```

## Notes

- Source: https://raw.githubusercontent.com/modelcontextprotocol/modelcontextprotocol/fb2bcf7ed6be7c262d60b4323690b08d08b8c1ad/docs/extensions/auth/oauth-client-credentials.mdx (`main` commit `fb2bcf7`, retrieved 2026-12-23; unversioned site path `/extensions/`). Only the TypeScript client-secret variant is reproduced; the source also has a JWT private key variant (`PrivateKeyJwtProvider`) and Python variants.
- `expectedIssuer` pins the authorization server that provisioned the credentials, so the client refuses to send them to any other authorization server the MCP server might advertise.
- `s3cr3t` is the tutorial's placeholder; load real secrets from the environment, never from source.
- Tutorial code is reproduced as published; SDK protocol-version support is not stated in the source.
- Both official SDK examples state that token acquisition and refresh are handled automatically.
