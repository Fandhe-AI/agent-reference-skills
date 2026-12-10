# MCP server (@storybook/addon-mcp)

The Storybook MCP server gives an agent the same capabilities as the skills through the Model Context Protocol. It runs as part of the dev server, so Storybook must be running. For most setups Storybook recommends skills.

## Signature / Usage

Install and register the addon, then add the server to your agent (replace the port in the URL if different; give the server a unique name such as `my-project-storybook` when prompted):

```shell
npx storybook add @storybook/addon-mcp
npx mcp-add --type http --url "http://localhost:6006/mcp" --scope project
```

Check the connection: start Storybook and ask the agent to "List all documented components"; it should call `docs-list`.

## Tools

| Tool | What it does | Requires |
| --- | --- | --- |
| `stories-preview` | Gives direct links to stories | |
| `stories-changed` | Lists the stories that your uncommitted changes affect | A builder that supports the module graph, such as Vite |
| `stories-find-by-component` | Finds the stories that use a component | A builder that supports the module graph, such as Vite |
| `review-create` | Publishes an agentic review | |
| `docs-list`, `docs-show`, `docs-show-story` | Look up components and their documentation, including those of composed Storybooks that have manifests | A components manifest |
| `test-run` | Runs story tests, with accessibility checks if they're set up | The Vitest addon |

## Notes

- The server tells the agent when to use its tools, so no `AGENTS.md` instructions are needed. The agent still needs shell access: the server tells it to read each step of the workflow with `npx storybook skills <id> --mcp`.
- With the dev server running, the server is at `http://localhost:6006/mcp` (port may differ). Opening that URL in a browser lists the available tools (those your project supports) and links to the manifest debugger.
- The docs tools read the components manifest; without one they are unavailable and the other tools still work. Most frameworks that generate a manifest turn it on by default; see [manifests](./manifests.md#framework-support). Installing `@storybook/addon-mcp` turns `componentsManifest` on.
- Host validation applies: if the agent reaches Storybook through another hostname (for example a reverse proxy), add it to `core.allowedHosts`.
- `mcp-add` adds MCP servers to many agents; you can also follow your agent's documentation (Claude Code, Gemini CLI, Codex, VS Code Copilot).
- Migration (v10 → v11): v10 `ai/mcp/overview` grouped tools into Development / Docs / Testing toolsets with suggested `AGENTS.md` instructions (use `docs-list` / `docs-show`, `get-storybook-story-instructions`, `test-run`). The v11 reference page lists the tools above in one table and no longer lists `get-storybook-story-instructions`, and `stories-changed` no longer mentions the change detection requirement. The v10 "Framework support" table moved to [manifests](./manifests.md#framework-support). The v10 hand-written `AGENTS.md` block is obsolete in v11; to move to skills, see [connect](./connect.md).
- Source: https://storybook.js.org/docs/ai/reference/mcp-server (Storybook v11.0.3, retrieved 2026-12-10).

## Related

- [Connect your agent](./connect.md)
- [MCP server addon options (v10)](./mcp-server-api.md)
- [Use a published Storybook](./published-storybook.md)
- [Manifests](./manifests.md)
