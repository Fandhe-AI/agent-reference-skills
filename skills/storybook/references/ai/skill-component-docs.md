# Component docs (/component-docs)

The `/component-docs` skill lets an agent look up the components in your Storybook, with their props and usage examples, so it reuses existing components, uses only documented props, and answers usage questions.

## Signature / Usage

The CLI tools behind the skill (print the instructions with `storybook skills component-docs`):

```shell
storybook tools docs list
storybook tools docs show --input '{"id":"button"}'
```

## Notes

- Needs a components manifest (see [manifests](./manifests.md)). Not available for frameworks that generate none.
- It is step 1 of the AGENTS.md section (before any file edit for a UI change) and is also used when you ask about a component's props, API, or usage. Example tasks: build a settings page (look for reusable components), `Button` vs `IconButton` for a toolbar close control (compare descriptions, props, examples and recommend), which `Dialog` props improve accessibility (only documented props, say if none do), which props `Card` takes.
- The agent reads from the Storybook, not source files or `node_modules`: a list of every component and docs page with summaries; for each component its description, props with types, and the code of its first stories; any other story's code on demand. It reads source files only when Storybook has no documentation for what it needs.
- Composition: components of each composed Storybook that has a components manifest are included, so an app's Storybook composing a design system's published Storybook lets the agent find components in both and spot duplicates.
- Better results: summaries and descriptions saying when to use a component (and when another); prop descriptions, especially accessibility props such as `aria-label`; stories showing real usage. See [best-practices](./best-practices.md).
- Migration (v10 → v11): replaces the MCP `docs` toolset (`docs-list`, `docs-show`, `docs-show-story`) as the recommended path; the MCP tools still exist ([mcp-server](./mcp-server.md)).
- Source: https://storybook.js.org/docs/ai/skills/component-docs and https://storybook.js.org/docs/api/cli-options (Storybook v11.0.3, retrieved 2026-12-10).

## Related

- [Manifests](./manifests.md)
- [The AGENTS.md section](./agents-md.md)
- [Write stories skill](./skill-write-stories.md)
- [Use a published Storybook](./published-storybook.md)
