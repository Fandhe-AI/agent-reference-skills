---
source: https://docs.grok.com/build/agents-window/learn/tool-calling
---

# Tool calling

Tool calling lets models take actions and retrieve information through defined tools, each with a name, description, and parameters.

## Signature / Usage

A tool definition:

```json
{
  "name": "read_file",
  "description": "Read the contents of a file from the codebase",
  "parameters": {
    "filepath": "The path to the file to read"
  }
}
```

The model's tool call:

```json
{
  "tool": "read_file",
  "parameters": {
    "filepath": "src/components/Button.tsx"
  }
}
```

## Notes

- Flow: the model recognizes it needs a capability, emits JSON naming the tool and parameters, the application runs the tool and returns results, and the model continues with them in context.
- For coding, tools read and write files, search code, run shell commands, access docs or the web, and run linters or tests.
- Cost: tool definitions are included in the input context (usually a few hundred tokens per tool) and results are added to the context. Conversations with many tool calls fill context faster and show more cached input token usage.
- MCP (Model Context Protocol) is described as a standard way to connect tools to AI models; the source links it to cursor.com/marketplace.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; the MCP mentioned here is a general protocol note, with Grok Build configuration covered in the MCP pages.
- Source: https://docs.grok.com/build/agents-window/learn/tool-calling (retrieved 2026-12-07)

## Related

- [Context](./context.md)
- [Agents](./agents.md)
