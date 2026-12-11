# MCP Host Quickstart

Walkthrough of building an MCP host app that lists, connects to, and interacts with MCP servers registered on Windows via `odr.exe`.

## Signature / Usage

```js
// List registered servers
const { stdout } = await execFileAsync('odr.exe', ['list']);
const servers = JSON.parse(stdout);

// Connect via stdio transport using the server's manifest command/args
const transport = new StdioClientTransport({
  command: server.manifest?.server?.mcp_config?.command,
  args: server.manifest?.server?.mcp_config?.args || [],
  stderr: 'ignore'
});
const client = new Client({ name: 'mcp-client', version: '1.0.0' }, { capabilities: {} });
await client.connect(transport);

// List and call tools
const { tools } = await client.listTools();
const result = await client.callTool({ name: tool.name, arguments: parameters });
```

## Notes

- Sample repo: `github.com/microsoft/mcp-on-windows-samples` (`mcp-client-js/`).
- Host apps should have package identity (this is not yet enforced in public preview but will be in the stable release).
- Uses the standard MCP TypeScript SDK client classes (`Client`, `StdioClientTransport`) combined with `odr.exe list` for Windows-side discovery.
- Prerequisite: Windows build 26220.7262 or higher. Some information relates to pre-released product that may be substantially modified before commercial release.
- Before executing a tool, validate its arguments and enforce your application's authorization policy outside the model; tool discovery and a model's choice of tool don't authorize an operation. For consequential actions, show the affected resources and arguments to an authorized user and obtain approval before execution. The official `callTool` excerpt (using the sample's `gatherToolParameters` helper) demonstrates the protocol call, not a complete authorization or approval implementation.
- Review MCP server containment (see [mcp-containment](./mcp-containment.md)) before choosing how to launch a server; directly launching an executable doesn't provide the same protections as contained, Windows-mediated execution. In the described Windows preview, MCP bundles and unpackaged servers can't run contained in an agent session. Don't reduce agent-connector protections to make a production workflow work.
- For servers running in a Windows agent session, file-access consent is granted to the host, not individually to each server; this doesn't describe every launch path (including the direct-launch excerpt) and doesn't replace per-operation authorization or approval for consequential actions. Back-end services must still authenticate callers and authorize access. Test denied or revoked access, canceled approvals, and retry behavior with non-production data (see [test-mcp-server](./test-mcp-server.md)).
- Source: https://learn.microsoft.com/en-us/windows/ai/mcp/quickstart-mcp-host (retrieved 2026-12-10; page updated 2026-12-08)

## Related

- [MCP on Windows overview](./mcp-overview.md)
- [The ODR command-line tool](./odr-tool.md)
- [Register an MCP server on Windows](./mcp-server-overview.md)
