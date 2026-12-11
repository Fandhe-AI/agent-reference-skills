# MCP server API (addon options / toolsets)

Options accepted by `@storybook/addon-mcp` when registered in `main.js|ts`.

## Signature / Usage

```ts
import type { StorybookConfig } from '@storybook/your-framework';

const config: StorybookConfig = {
  framework: '@storybook/your-framework',
  stories: ['../src/**/*.mdx', '../src/**/*.stories.@(js|jsx|mjs|ts|tsx)'],
  addons: [
    {
      name: '@storybook/addon-mcp',
      options: {
        toolsets: {
          dev: false,
        },
      },
    },
  ],
};

export default config;
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `toolsets` | `{ dev?: boolean; docs?: boolean; test?: boolean }` | `{ dev: true, docs: true, test: true }` | Toggles which toolsets are enabled. |
| `toolsets.dev` | `boolean` | `true` | Development toolset: `stories-changed`, `get-storybook-story-instructions`, `stories-preview`, `stories-find-by-component`, `review-create` (when their feature requirements are enabled). |
| `toolsets.docs` | `boolean` | `true` | Docs toolset: `docs-show`, `docs-show-story`, `docs-list` (when a components manifest is generated for your framework). |
| `toolsets.test` | `boolean` | `true` | Testing toolset: `test-run` (when `@storybook/addon-vitest` is installed and enabled). |

## Notes

- Removed from the v11 docs: there is no `ai/mcp/api` page in Storybook 11.0.3 (its `ai/reference/` section has only Manifests and MCP server). The options above are the v10.6 documentation and are kept as-is; the v11 docs neither confirm nor remove them, so verify against the installed `@storybook/addon-mcp` before relying on them.
- The v10 toolset names (`dev` / `docs` / `test`) do not appear in the v11 MCP server page, which lists tools in one table instead. The v10 `dev` toolset listed `get-storybook-story-instructions`, which the v11 tool table no longer lists.
- Migration (v10 → v11): the v10 page was marked preview ("API may change").
- Source: https://storybook.js.org/docs/ai/mcp/api (Storybook v10.6.2; page absent in v11.0.3, checked 2026-12-10).

## Related

- [MCP server](./mcp-server.md)
- [Manifests](./manifests.md)
