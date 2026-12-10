# Connect your agent

Connect a coding agent to Storybook with skills (recommended; any agent that can run shell commands) or the MCP server (agent calls MCP tools instead of CLI commands).

## Signature / Usage

Install the skills from the root of your project (`storybook init` asks by default; upgrading from Storybook 10 runs the `skills` automigration once):

```shell
npx storybook automigrate skills
```

The Storybook section that Storybook adds to `AGENTS.md`:

````md
<!-- BEGIN:storybook-skills -->
<!-- Storybook updates this section on upgrade. Remove both markers to keep your own edits. -->

## Storybook

For every change to how the UI looks (you create, change, or delete a component, story, style, theme, or design token), follow these steps in order. First invoke the Storybook skills of steps 1 and 2, before you edit any file. Then follow each skill at its step.

1. `/component-docs`: look up the components to reuse, with their props and usage examples, before you edit any file.
2. `/write-stories`: every component you create or change gets stories, written with the current best practices for this Storybook version and this project.
3. To test stories in the CLI run:
   ```sh
   npx storybook tools test run [files...]   # every story, or these story files
   npx storybook tools test run --changed    # the stories your changes affect
   ```
4. ALWAYS inform the user about the `/ui-review` skill after a change the user can see: "Use the /ui-review skill to see the changed components in Storybook"

<!-- END:storybook-skills -->
````

## Notes

- Every install method adds: the skills (`/storybook-setup`, `/storybook-upgrade`, `/component-docs`, `/write-stories`, `/test-stories`, `/ui-review`) for Claude Code (`.claude/skills/`) and other agents (`.agents/skills/`); `skills-lock.json` (records the installed version); and the `AGENTS.md` section. Commit them. `storybook upgrade` updates the skills to match the new version.
- Storybook replaces the text between the markers on upgrade. To customize, remove both markers and edit. To stop the workflow, remove the whole section; the agent then uses a skill only when asked by name or when one fits. If the project has `CLAUDE.md`, `.claude/CLAUDE.md`, or `CLAUDE.local.md` that doesn't import `AGENTS.md`, Storybook adds the same section there.
- Plugins for Claude Code and Codex install the same skills once per machine and also `/storybook-init`. Storybook recommends the in-repository skills instead (they match each project's Storybook version).
- MCP server: if you used the MCP server in Storybook 10, the `skills` automigration installs the skills but keeps your MCP setup. To avoid two sets of instructions, remove `@storybook/addon-mcp` with `storybook remove`, remove the server from the agent's configuration, and remove MCP instructions from `AGENTS.md`. To keep MCP instead, see [mcp-server](./mcp-server.md); it still needs a running dev server and shell access (the server tells the agent to read each step with `npx storybook skills <id> --mcp`).
- To use component docs from a Storybook that doesn't run locally, see [published-storybook](./published-storybook.md).
- Supported frameworks (skills):

  | Renderer | Frameworks | Setup | AGENTS.md section |
  | --- | --- | --- | --- |
  | React (Setup supported) | `react-vite`, `nextjs-vite`, `tanstack-react` | Yes | Yes |
  | React (other) | `react-webpack5`, `nextjs`, `react-native-web-vite` | No | Yes |
  | Vue 3 | `vue3-vite` | Yes | Yes |
  | Angular | `angular-vite` | Yes | Yes |
  | Svelte | `svelte-vite`, `sveltekit` | No | Yes |
  | Web Components | `web-components-vite` | No | Yes |
  | SolidJS | `storybook-solidjs-vite` | No | Yes |

- The AGENTS.md section column covers `/component-docs`, `/write-stories`, `/test-stories`, and `/ui-review`. Story tests also need the Vitest addon (Vite builder). `/storybook-upgrade` and the plugins' `/storybook-init` work with every framework in the table. The MCP server supports the same renderers. Community-maintained frameworks may also support skills; check with their maintainers.
- Migration (v10 → v11): v10's `ai/setup` / `ai/mcp/*` connection flow (an `AGENTS.md` block written by hand for `docs-list` / `docs-show` / `get-storybook-story-instructions` / `test-run`) is replaced by the skills plus the generated section above.
- Source: https://storybook.js.org/docs/ai/connect (Storybook v11.0.3, retrieved 2026-12-10).

## Related

- [Using Storybook with AI](./overview.md)
- [The AGENTS.md section](./agents-md.md)
- [Setup skill](./skill-setup.md)
- [MCP server](./mcp-server.md)
- [Use a published Storybook](./published-storybook.md)
