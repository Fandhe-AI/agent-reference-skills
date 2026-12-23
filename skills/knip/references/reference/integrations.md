# Integrations

Source: https://knip.dev/reference/integrations

## VS Code Extension

Official extension:
- Inline warnings for unused dependencies, exports, files
- Hover information with import/usage locations
- Tree views for imports/exports
- Contention detection: warnings for circular dependencies, ambiguous, shadowed and diamond-shaped import chains
  - Ambiguous: different bindings compete for the same name, with no winner
  - Shadowed: an explicit export hides bindings from `export *`
  - Converged: the same binding arrives through multiple re-export paths
- Built-in MCP Server

Available on VS Code Marketplace and Open VSX Registry.

### Settings

Search for `knip` in VS Code Settings to configure the extension.

- Adjust diagnostic severity under **Editor**.
- Show or hide the tree views under **Imports** and **Exports**.
- Under **Suppressions**, `knip.suppressions.enabled` is on by default. Turn it off and run `Knip: Restart` to show suppressed issues as diagnostics.

## JetBrains Plugin

Community-maintained. Supports WebStorm, IntelliJ IDEA, etc. Powered by Knip Language Server.

## MCP Server

Enables coding agents to configure Knip automatically.

```sh
npx @knip/mcp
```

VS Code extension includes this by default.

## Language Server

Underlying technology for IDE integrations. Builds the full module graph and provides a graph explorer session.

## Notes

- Source: https://knip.dev/reference/integrations (knip@6.57.0 docs, retrieved 2026-12-23)
