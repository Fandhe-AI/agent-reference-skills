---
source: https://docs.grok.com/build/agents-window/integrations/xcode
---

# Xcode

Xcode 26.3+ exposes a built-in MCP server (via `xcrun mcpbridge`) that gives the Agents Window direct access to Xcode projects: read and edit files, build, run tests, capture SwiftUI previews, search Apple documentation.

## Signature / Usage

Add an entry to `~/.cursor/mcp.json`:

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

Register from the Grok Build TUI:

```bash
grok mcp add xcode-tools -- xcrun mcpbridge
```

Headless run with the TUI:

```bash
grok -p "Add unit tests for the NetworkManager class"
```

Fix a Command Line Tools pointer when `xcrun` cannot find `mcpbridge`:

```bash
sudo xcode-select -s /Applications/Xcode.app/Contents/Developer
sudo xcodebuild -runFirstLaunch
```

Confirm the bridge is available:

```bash
xcrun --find mcpbridge
```

## Options / Props

Xcode exposes 20 MCP tools:

| Category | Tools |
| --- | --- |
| File operations | XcodeRead (up to 600 lines per call, with offset/limit), XcodeWrite, XcodeUpdate, XcodeGrep, XcodeGlob, XcodeLS, XcodeMakeDir, XcodeRM, XcodeMV |
| Build and test | BuildProject, GetBuildLog (filterable by severity, regex, or file glob), RunAllTests, RunSomeTests, GetTestList |
| Diagnostics | XcodeListNavigatorIssues, XcodeRefreshCodeIssuesInFile |
| Intelligence | RenderPreview, DocumentationSearch (Apple documentation and WWDC transcripts), ExecuteSnippet |
| Workspace | XcodeListWindows |

## Notes

- Prerequisites: macOS with Xcode 26.3 or later, a paid Grok Build plan, and a project open in a running Xcode. Enable Xcode > Settings > Intelligence > Model Context Protocol > Xcode Tools.
- Set up in the Agents Window via Customize > MCPs > Add New MCP Server (transport stdio, name `xcode-tools`, command `xcrun mcpbridge`), or via `mcp.json`, or via `grok mcp add` (which writes `~/.grok/config.toml`; the TUI also reads `~/.cursor/mcp.json`).
- Typical workflow: read and grep code, edit with XcodeWrite or XcodeUpdate, BuildProject, GetBuildLog, RunSomeTests, RenderPreview.
- Troubleshooting: Xcode must be running with a project open (tabIdentifier errors mean no workspace context); long builds can time out; the MCP toggle needs Xcode 26.3+; for the `unable to find utility "mcpbridge"` error, switch to the full Xcode with the commands above, then enable Allow external agents under Settings > Intelligence > Model Context Protocol and re-toggle the server in Grok Build Settings.
- Distinct from Claude Code, OpenAI Codex, and OpenCode MCP setups; this page describes the Grok Build Agents Window and TUI.
- Cursor paths (`~/.cursor/mcp.json`) appear verbatim; the relationship to Grok Build is not stated.
- Source: https://docs.grok.com/build/agents-window/integrations/xcode (retrieved 2026-12-07)

## Related

- [iOS & macOS (Swift) guide](../guides/ios-macos-swift.md)
- [Tailscale](./tailscale.md)
