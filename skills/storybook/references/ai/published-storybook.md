# Use a published Storybook

A published Storybook can serve an MCP server with the docs tools, so agents anywhere (such as teams that use your design system) can find your components and their props and usage. Two ways: Chromatic publishing or self-hosting with `@storybook/mcp`.

## Signature / Usage

Minimal self-hosted server using `@storybook/mcp`:

```ts title="server.ts"
import { createStorybookMcpHandler } from '@storybook/mcp';

const storybookMcpHandler = await createStorybookMcpHandler();

export async function handleRequest(request: Request): Promise<Response> {
  if (new URL(request.url).pathname === '/mcp') {
    return storybookMcpHandler(request);
  }

  return new Response('Not found', { status: 404 });
}
```

Chromatic permalink of your default branch's MCP server:

```text
https://<branch>--<app-id>.chromatic.com/mcp
```

## Notes

- Use when teams building apps with your design system want their agents to reuse its components, or the agent's repository lacks the Storybook with the components it needs. Only the component docs are shared; writing stories, running tests, and creating reviews need a local Storybook with skills or the MCP server. If the app's Storybook can compose the published one, composition lets `/component-docs` find components in both.
- Needs a components manifest (not available for frameworks that generate none; see [manifests](./manifests.md#framework-support)). Make sure it is on before publishing.
- Chromatic: publishing your Storybook with Chromatic also publishes its MCP server at the published Storybook's URL followed by `/mcp`. Each build has its own URL; use the default-branch permalink for the latest (for example `https://main--642d765a7e8afcfb104268dc.chromatic.com/mcp`). The server has the same access as your Storybook: private means people sign in to Chromatic on first connect and only project members can use it; public means anyone with the URL. Add it to an agent as in [mcp-server](./mcp-server.md) with the published URL.
- Self-hosting: `@storybook/mcp` is a library that creates a `tmcp`-based MCP server serving components and docs from the Storybook's manifests, so you control hosting, security, and updates. Prerequisites: Node.js 22.12+ and a manifest source with `components.json` (required) and `docs.json` (optional). Full API in the `@storybook/mcp` package README (`code/lib/mcp` in the storybookjs/storybook repository); `serve.ts` there is a Node example.
- Migration (v10 → v11): was `ai/mcp/sharing` ("Sharing your MCP server"). The Node.js prerequisite changed from 20+ to 22.12+. The v11 page no longer frames sharing as the docs toolset of the MCP server and no longer carries the preview notice.
- Source: https://storybook.js.org/docs/ai/published-storybook (Storybook v11.0.3, retrieved 2026-12-10).

## Related

- [Connect your agent](./connect.md)
- [MCP server](./mcp-server.md)
- [Manifests](./manifests.md)
- [Component docs skill](./skill-component-docs.md)
