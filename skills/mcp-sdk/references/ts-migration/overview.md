---
source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/migration/index.md
---

# MCP TypeScript SDK — Migration Guides

## Signature / Usage

Pick the guide for your starting point.

### Upgrading from v1.x (`@modelcontextprotocol/sdk`)

→ **[upgrade-to-v2.md](./upgrade-to-v2-1.md)**

You are on the monolithic `@modelcontextprotocol/sdk` package and want to move to the v2 packages (`@modelcontextprotocol/client`, `@modelcontextprotocol/server`, …).

Start by running the codemod:

```bash
npx @modelcontextprotocol/codemod@latest v1-to-v2 .
```

Run it at the package root (`.`) — real projects import the SDK from `test/`, `scripts/`, and fixtures too, and those rewrites are missed when you point it at `./src`.

The codemod handles most mechanical renames. The guide covers what it can't. The codemod handles the v1→v2 SDK surface upgrade only — adopting the 2026-07-28 protocol revision (`createMcpHandler`, multi-round-trip requests, `versionNegotiation`) is architectural and not codemod-automatable; see [support-2026-07-28.md](./support-2026-07-28.md).

### Already on v2, adopting protocol revision 2026-07-28

→ **[support-2026-07-28.md](./support-2026-07-28.md)**

You are already on the v2 packages and want your server or client to speak the 2026-07-28 protocol revision (per-request `_meta` envelope, `createMcpHandler`, `serveStdio`, `versionNegotiation`, multi-round-trip requests, per-era wire codecs).

This guide also covers code written against an earlier **v2 alpha** that read wire-only members (`resultType`, envelope keys) directly.

### See also

- [`@modelcontextprotocol/codemod` README](https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/packages/codemod/README.md)
- [Troubleshooting](../ts-advanced/troubleshooting.md)
- [Examples](https://github.com/modelcontextprotocol/typescript-sdk/tree/v2.6.0/examples)

## Notes

- Omitted: the "Using an LLM agent to migrate" section (installing a separate agent skill).
- Source: https://github.com/modelcontextprotocol/typescript-sdk/blob/v2.6.0/docs/migration/index.md (pinned to v2.6.0, retrieved 2026-12-23)

## Related

- [Upgrade to v2 (1/2)](./upgrade-to-v2-1.md)
- [Upgrade to v2 (2/2)](./upgrade-to-v2-2.md)
- [Support 2026-07-28](./support-2026-07-28.md)
