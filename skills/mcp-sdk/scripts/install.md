# Install

Versions covered: TypeScript SDK 2.6.0 (Node.js 20 or later, ES modules only) and Python SDK 2.4.1 (Python 3.11 or later).

## TypeScript: server or client

```bash
npm install @modelcontextprotocol/server   # expose tools, resources, prompts
npm install @modelcontextprotocol/client   # connect to servers and call them
```

## TypeScript: stdio server with Zod schemas

```bash
npm install @modelcontextprotocol/server zod tsx
```

## TypeScript: HTTP framework adapters

```bash
# Node.js HTTP (IncomingMessage/ServerResponse) Streamable HTTP transport:
npm install @modelcontextprotocol/node

# Express integration:
npm install @modelcontextprotocol/express express

# Fastify integration:
npm install @modelcontextprotocol/fastify fastify
```

Adapted (not in the official docs): `hono` is limited to major version 4.

```bash
# Hono integration:
npm install @modelcontextprotocol/hono hono@4
```

## TypeScript: wire schemas

```bash
npm install @modelcontextprotocol/core
```

## Python: uv or pip

```bash
uv add "mcp[cli]"
```

```bash
pip install "mcp[cli]"
```

## Python: with the skills extra

```bash
uv add "mcp[cli,skills]"
```

| Extra | Adds | Use |
| --- | --- | --- |
| `cli` | `typer`, `python-dotenv` | The `mcp` command |
| `rich` | `rich` | Nicer server logs |
| `skills` | `pyyaml` | Reading `SKILL.md` files |

## Python: stay on v1

```bash
uv add "mcp<2"
```

```bash
pip install "mcp<2"
```

## Notes

- The official docs install `hono` without a version. `@modelcontextprotocol/hono` 2.0.2 has the peer range `^4.11.4`, and the newest `hono` on npm is already version 5, so an unversioned install breaks the peer range.
- Each adapter also needs `@modelcontextprotocol/server`. The Express and Fastify guides install `@modelcontextprotocol/node` as well.
- A Python package that depends on `mcp` and is not ready for v2 should keep an upper bound such as `mcp>=1.28,<2`.
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/get-started/packages.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/README.md (pinned to v2.6.0, retrieved 2026-12-23)
- Source: https://github.com/modelcontextprotocol/python-sdk/blob/v2.4.1/docs/get-started/installation.md (pinned to v2.4.1, retrieved 2026-12-23)
