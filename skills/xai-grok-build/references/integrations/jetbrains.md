---
source: https://docs.grok.com/build/agents-window/integrations/jetbrains
---

# JetBrains

Use the Grok Build agent in IntelliJ IDEA, PyCharm, WebStorm, and other JetBrains IDEs through the Agent Client Protocol (ACP).

## Signature / Usage

Snippet taken from https://docs.grok.com/build/cli/headless-scripting#acp (the ACP server that the JetBrains page links under Related):

```bash
grok agent stdio
```

Get started in the IDE: open the AI Chat panel (right sidebar or View > Tool Windows > AI Chat), choose Add Agent from Registry, search for Cursor (the name the registry lists the agent under), install it, select Grok Build as the agent provider, then send a prompt.

## Notes

- Prerequisites: a paid Grok Build plan and a JetBrains IDE with the AI Assistant plugin enabled (2025.1+).
- The JetBrains source page itself has no code, and the JetBrains setup is a registry install with no command. The fenced snippet is borrowed from the page it links under Related: `grok agent stdio` runs the Grok Build TUI as an ACP agent over stdin/stdout for any ACP client.
- Over ACP the IDE gets model selection, file editing, and terminal commands (run in the IDE's integrated terminal). The IDE is the ACP client; the Grok Build agent is the server.
- Pricing: ACP usage is billed like any other agent usage on your Grok Build plan.
- The source mentions models from Anthropic, Google, and SpaceXSI.
- Related in the source: ACP in the Grok Build TUI (running `grok agent stdio` as an ACP server for any ACP client).
- Distinct from Claude Code, OpenAI Codex, and OpenCode; ACP support here is Grok Build's own agent exposed to JetBrains IDEs.
- Source: https://docs.grok.com/build/agents-window/integrations/jetbrains (retrieved 2026-12-07)

## Related

- [ACP (Agent Client Protocol)](../terminal-ui/acp.md)
- [Java guide](../guides/java.md)
- [C# guide](../guides/csharp.md)
