# py-get-started

Python SDK v2 (`mcp`). This is not the TypeScript SDK (`@modelcontextprotocol/*`), and the MCP specification itself is covered by a separate skill.

| Name | Description | Path |
| --- | --- | --- |
| MCP Python SDK | What the SDK is, features, a one-file server | [overview.md](./overview.md) |
| Installation | `mcp[cli]`, Python 3.11+, dependencies, optional extras | [installation.md](./installation.md) |
| First steps | Host, client, server; tools, resources, prompts; capabilities | [first-steps.md](./first-steps.md) |
| Connect to a real host | `mcp install`, Claude Desktop, Claude Code, Cursor, VS Code, publish to PyPI | [real-host.md](./real-host.md) |
| Testing | In-memory `Client(mcp)`, pytest, `raise_exceptions=True` | [testing.md](./testing.md) |
| What's new in v2 | `MCPServer`, `Resolve`, `Client`, low-level `Server`, protocol 2026-07-28 | [whats-new.md](./whats-new.md) |
| Protocol versions | `mode=` `auto` / `legacy` / pinned version, `prior_discover` | [protocol-versions.md](./protocol-versions.md) |
| Deprecated features | Roots, sampling, logging, `ping`, `MCPDeprecationWarning` | [deprecated.md](./deprecated.md) |
| MCPServer and FastMCP | Which class and package an import belongs to | [fastmcp.md](./fastmcp.md) |
| Troubleshooting | Entries keyed by exact error text | [troubleshooting.md](./troubleshooting.md) |
| Migration Guide (1/3) | v1 to v2: packaging, types and wire format, `MCPServer` | [migration-1.md](./migration-1.md) |
| Migration Guide (2/3) | v1 to v2: low-level `Server`, clients, transports | [migration-2.md](./migration-2.md) |
| Migration Guide (3/3) | v1 to v2: OAuth and server auth, validation, testing, deprecations, 2026-era notes | [migration-3.md](./migration-3.md) |
