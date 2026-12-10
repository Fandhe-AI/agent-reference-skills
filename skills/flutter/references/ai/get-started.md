---
source: https://docs.flutter.dev/ai/get-started
---

# Get started developing with AI

Set up and use AI agent plugins for Flutter and Dart with your preferred coding assistant. An agent plugin bundles the tools and knowledge an AI assistant needs to understand and modify a Flutter codebase.

## Signature / Usage

An official Flutter agent plugin connects the assistant to four core capabilities:

- Agent skills: on-demand procedural guides from the official Flutter and Dart repositories (for example creating responsive layouts, managing state, writing widget tests).
- Agent rules: persistent instructions that guide the assistant's responses (for example proactively triggering stateful hot reload when editing Flutter widgets).
- Dart and Flutter MCP server: a Model Context Protocol (MCP) server that connects the assistant to the Dart SDK (analyzer diagnostics, symbol resolution, test runners, runtime inspection).
- Specialized agents: focused assistant personas for dedicated workflows, such as the Flutter Accessibility (`a11y`) agent.

Configure the Dart and Flutter MCP server (standard JSON form used by most MCP-compatible clients):

```json
{
  "mcpServers": {
    "dart": {
      "command": "dart",
      "args": ["mcp-server"]
    }
  }
}
```

Install official skills into the workspace with the `skills` CLI:

```bash
# Install Flutter skills
npx skills add flutter/agent-plugins --skill '*' --agent universal --yes

# Install Dart skills
npx skills add dart-lang/skills --skill '*' --agent universal --yes
```

## Options / Props

Per-assistant setup (all use the `flutter/agent-plugins` repository; rules come from its `rules` directory):

| Assistant | Plugin / MCP setup | Rules location |
| --- | --- | --- |
| Antigravity App | Plugin Marketplace: left sidebar > Plugins > search "Dart and Flutter" > **+** (or **Add** on the card). The plugin bundles Flutter and Dart skills, hot reload rules, the Flutter Accessibility agent, and the Dart and Flutter MCP server, and syncs across the desktop app, CLI, and IDE extensions | n/a in source (bundled in the plugin) |
| Antigravity CLI (`agy`) | `agy plugin install flutter@antigravity-plugins-official`, check with `agy plugin list` (run `agy` once first to sign in) | n/a in source (bundled in the plugin) |
| Antigravity extensions (VS Code, Visual Studio, Eclipse, JetBrains IDEs, Android Studio, Zed, Xcode) | Automatically pick up plugins installed through the App or CLI; in the VS Code, Visual Studio, and Eclipse extensions you can also install from the Antigravity panel > Plugins | n/a in source (bundled in the plugin) |
| Claude Code | `claude plugin install dart-and-flutter@anthropic-plugin-directory` (Dart and Flutter plugin from the Claude Marketplace; source in `flutter/agent-plugins`) | Add the rules you want to the project's `CLAUDE.md` (plugin rules are not loaded automatically) |
| Cursor | Cursor Marketplace "Dart and Flutter" plugin, Customize > search "Dart and Flutter", or `/add-plugin dart-flutter` in chat | Download `.mdc` files into `.cursor/rules/` |
| Codex | `codex plugin marketplace add flutter/agent-plugins`, then `codex plugin add dart-flutter@dart-flutter` | Download `.md` rule files into `.agent/rules/`, or append to `CODEX.md` |
| GitHub Copilot (VS Code) | `.vscode/mcp.json` with a `servers.dart` entry (`command: dart`, `args: ["mcp-server"]`); skills via `npx skills add` | Add rules to `.github/copilot-instructions.md` |
| Other (Windsurf, Zed, Cline, ...) | Manual MCP config; skills via `npx skills add` into `.agents/skills` | Copy into the assistant's own rules file (for example `.windsurfrules`, `.clinerules`) |

Verification commands from the source:

```bash
claude plugin list
codex plugin list
agy plugin list
```

For Antigravity (App or extensions), start a new conversation and ask: `Summarize the Dart and Flutter tools and skills available in this project.`

If you previously installed the Claude Code plugin from the `flutter/agent-plugins` marketplace, remove that version to avoid two copies of the plugin:

```bash
claude plugin uninstall dart-flutter@dart-flutter
claude plugin marketplace remove dart-flutter
```

## Notes

- Claude Code plugins discover skills and MCP servers but do not automatically load plugin rules; Codex plugins install skills and MCP servers but do not automatically bundle rules.
- The source tells Codex users to put rules in `.agent/rules/` or `CODEX.md`, but Codex's default instruction discovery reads only `AGENTS.override.md`, `AGENTS.md`, and file names listed in `project_doc_fallback_filenames` (see the openai-codex skill). Append the Flutter rules to `AGENTS.md`, or add `CODEX.md` to `project_doc_fallback_filenames` in `config.toml`, so they are actually loaded.
- Antigravity: the 2026-12 docs replaced the Antigravity IDE / `.agents/mcp_config.json` / `npx skills add` instructions with the Dart and Flutter plugin (Marketplace, `agy plugin install`); the Claude Code instructions replaced the `flutter/agent-plugins` marketplace (`dart-flutter@dart-flutter`) with `dart-and-flutter@anthropic-plugin-directory`. Plugin install commands are quoted from the page and were not executed. For Firebase services (Cloud Firestore, Authentication, Firebase AI Logic), the page suggests also installing skills from the `firebase/agent-skills` repository (https://firebase.google.com/docs/ai-assistance/agent-skills).
- Source: https://docs.flutter.dev/ai/get-started (flutter/website `0a81940`, fetched 2026-12-10).
- Third-party `pub.dev` packages can ship their own skills (package skills); see https://dart.dev/ai/package-skills.
- Next steps listed in the source: Package skills, Ship skills with packages (https://dart.dev/tools/pub/package-skills), the Developer Knowledge MCP server (https://developers.google.com/knowledge/mcp), and the https://github.com/flutter/agent-plugins repository.
- Distinction: these are Flutter and Dart agent plugins (skills, rules, MCP server, specialized agents) for working on Flutter code. They are not the Claude Code Agent Skills (SKILL.md authoring) documented by the anthropic-claude-code-extend skill, nor MCP concepts of anthropic-api-tools-mcp, openai-agents, openai-apps-sdk or hermes-agent.

## Related

- [How Flutter AI tools work](./ai-tools.md)
