---
source: https://docs.grok.com/build/agents-window/guides/ios-macos-swift
---

# iOS & macOS (Swift)

Swift development in Grok Build: Xcode MCP integration, a basic Xcode-alongside workflow, hot reloading with Inject, and Sweetpad for building and debugging inside Grok Build.

## Signature / Usage

Add the Xcode MCP server (Xcode 26.3+) to your MCP config:

```json
{
  "mcpServers": {
    "xcode-tools": {
      "command": "xcrun",
      "args": ["mcpbridge"]
    }
  }
}
```

Tools for the Sweetpad setup:

```bash
# Builds your projects without needing Xcode open
brew install xcode-build-server

# Pretty prints the `xcodebuild` command output into Grok Build's terminal
brew install xcbeautify

# Allows for advanced formatting and language features
brew install swiftformat
```

## Notes

- Enable MCP in Xcode > Settings > Intelligence > Model Context Protocol > Xcode Tools. See the Xcode integration page for options, tools, and troubleshooting.
- Basic workflow: Grok Build as the editor, Xcode for build/run. Select code and press `Cmd L` / `Ctrl L` or `Cmd K` / `Ctrl K` to send it to Agent.
- Hot reloading: Xcode workspaces/projects can ignore external file changes; the source recommends the Inject library (github.com/krzysztofzablocki/Inject).
- Sweetpad: install Swift Language Support and Sweetpad extensions; run `Sweetpad: Generate Build Server Config` to create `buildServer.json`; build once to enable auto-completion; F5 builds and runs with a debugger.
- This section of the source credits Thomas Ricouard's article on iOS development with an editor.
- Extension links use `cursor:extension/...` URIs in the source.
- Distinct from Claude Code, OpenAI Codex, and OpenCode MCP setups; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/guides/ios-macos-swift (retrieved 2026-12-07)

## Related

- [Xcode integration](../integrations/xcode.md)
