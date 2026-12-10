# Using Storybook with AI

Storybook gives your coding agent skills (instruction files in your repository), an `AGENTS.md` section, and an optional MCP server, so it reuses your components, writes and tests stories, and shows a review of its work.

## Signature / Usage

Install the skills at any time from the root of your project (`storybook init` also offers them; the `skills` automigration offers them when upgrading from Storybook 10):

```shell
npx storybook automigrate skills
```

Set up Storybook with an agent (copy this prompt into the agent's chat):

```shell
Set up Storybook for me with npm create storybook@latest (or pnpm --allow-build=esbuild create storybook@latest if this project uses pnpm, or yarn create storybook@latest if it uses yarn) and follow its instructions precisely
```

## Notes

- Supported renderers: React, Vue, Angular, Svelte, Web Components, SolidJS (some skills are narrower; see [Connect your agent](./connect.md)). Other frameworks get no AI features yet.
- What the agent can do: set up Storybook ([skill-setup](./skill-setup.md)), change UI following the [AGENTS.md section](./agents-md.md), answer component questions ([skill-component-docs](./skill-component-docs.md)), show its work as a review ([skill-ui-review](./skill-ui-review.md)).
- Skills are short instruction files in your repository; each gets its full instructions from your installed Storybook (`storybook skills <id>`), so they match your framework, renderer, and Storybook version.
- The skill list (as described on the official Skills page):
  - `/storybook-init`: add Storybook to a project that doesn't have it. Not installed with the project skills; it comes with the Claude Code and Codex plugins.
  - `/storybook-setup` ([skill-setup](./skill-setup.md)), `/storybook-upgrade` (follows the upgrade guide).
  - `/component-docs`, `/write-stories`, `/test-stories`, `/ui-review`: see their pages.
- `/component-docs` and `/write-stories` are steps of the AGENTS.md section; its test step is the test command itself, and it ends with a line that offers `/ui-review`.
- Projects that prefer MCP tools instead of skills use the [MCP server](./mcp-server.md).
- Migration (v10 → v11): the v10 "preview" pages `ai/setup`, `ai/agentic-review`, `ai/mcp/*`, and `ai/manifests` were reorganized. `ai/setup` → [skill-setup](./skill-setup.md); `ai/agentic-review` → [skill-ui-review](./skill-ui-review.md); `ai/mcp/overview` → [mcp-server](./mcp-server.md); `ai/mcp/sharing` → [published-storybook](./published-storybook.md); `ai/mcp/api` has no v11 counterpart (see [mcp-server-api](./mcp-server-api.md)); `ai/manifests` → `ai/reference/manifests` ([manifests](./manifests.md)). The v10 "AI capabilities are in preview" callouts are gone from the v11 AI pages.
- The `storybook skills` and `storybook tools` CLI commands are experimental; see the CLI options reference (`api/cli-options`).
- Source: https://storybook.js.org/docs/ai and https://storybook.js.org/docs/ai/skills (Storybook v11.0.3, retrieved 2026-12-10).

## Related

- [Connect your agent](./connect.md)
- [The AGENTS.md section](./agents-md.md)
- [Manifests](./manifests.md)
- [MCP server](./mcp-server.md)
- [Use a published Storybook](./published-storybook.md)
- [Best practices](./best-practices.md)
