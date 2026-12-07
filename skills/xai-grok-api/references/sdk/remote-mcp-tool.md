---
source: https://docs.grok.com/developers/sdk/typescript/tools
---

# Remote MCP tool

Connect the model to a remote MCP server that SpaceXSI calls during generation.

## Signature / Usage

```typescript
import { mcp } from '@grok/sdk/tools';

const response = await client.responses.create({
  model: 'grok-4.7',
  input: 'What is the modelcontextprotocol/typescript-sdk repository for?',
  tools: [mcp({ server_url: 'https://mcp.deepwiki.com/mcp', server_label: 'deepwiki' })],
});
```

## Notes

- The server must use Streamable HTTP or SSE transport. Restrict access to specific tools with `allowed_tools`, and pass credentials with `authorization` or `headers`. `require_approval` and `connector_id` are not supported yet.
- The remote server is called by SpaceXSI, not by your process. This is distinct from MCP client configuration in Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage); the protocol itself is covered by the mcp-spec skill.
- Remote MCP guide: https://docs.grok.com/developers/tools/remote-mcp
- Source: https://docs.grok.com/developers/sdk/typescript/tools (retrieved 2026-12-07)

## Related

- [Built-in tools](./built-in-tools.md)
