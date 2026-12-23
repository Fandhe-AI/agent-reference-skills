---
source: https://antigravity.google/docs/overview
---

# Antigravity Overview

Antigravity delivers native agentic assistance across its product surfaces (App, Mobile, Web, CLI, IDE extensions, SDK) that run on a shared agent harness co-trained with Gemini models.

## Signature / Usage

Evolved from the Agent Manager into a standalone desktop command center (Antigravity App), native Android, iOS, and iPadOS apps (Antigravity Mobile), and a web app (Antigravity Web, antigravity.google.com) alongside terminal, editor, and programmatic SDK interfaces, Antigravity supports both synchronous interactive pair-programming and asynchronous cloud or background agent workflows independent of a single IDE.

SDK surface example from the overview page (`hello_agent.py`, least-privilege policy):

```python
import asyncio
from google.antigravity import Agent, LocalAgentConfig, policy

async def main():
    config = LocalAgentConfig(
        policies=[policy.deny_all(), policy.allow("view_file")],
    )
    async with Agent(config) as agent:
        response = await agent.chat(
            "Summarize README.md and highlight the main entry points."
        )
        print(await response.text())

if __name__ == "__main__":
    asyncio.run(main())
```

### Surfaces

| Surface | Description |
| --- | --- |
| Antigravity App | A standalone desktop application for launching, orchestrating, and inspecting autonomous agent teams with visual diff and plan inspection. |
| Antigravity Mobile | Native Android, iOS, and iPadOS apps for launching and steering cloud Remote Agents and connected Remote Control machines with live approvals, diffs, and interactive previews. |
| Antigravity Web | Runs cloud Remote Agents at antigravity.google.com with no local installation, or connects to your desktop App and CLI sessions with Remote Control. |
| Antigravity CLI | A keyboard-first terminal client that runs Antigravity workflows in local shells, remote cloud environments, and SSH sessions. |
| For IDEs | Editor extensions that embed agentic capabilities, inline completions, and side-panel interactions directly in your IDE. |
| Antigravity SDK | A programmatic Python SDK for building, customizing, and deploying autonomous AI agents and harnesses in your own applications and CI/CD pipelines. |

### Core agent capabilities

Every Antigravity surface runs on a shared, highly optimized agent harness co-trained with Gemini models, combining synchronous turn-by-turn code editing and tool execution with asynchronous background subagents, scheduled cron sidecars, and automated verification loops.

- **Frontier Gemini models (Gemini 4)**: Co-trained with Google DeepMind. Powering all local agents with frontier speed, configurable reasoning levels, and large context capacity across Gemini 4 Neon, Gemini 4 Carbon, Gemini 4 Argon, and Gemini 4 Hydrogen.
- **Asynchronous subagents**: Delegate complex background tasks to concurrent subagents working across isolated Git worktrees without blocking your active terminal or editor session.
- **Visual artifacts**: Track and verify agent output with structured visual reports, including interactive implementation plans, unified multi-file diffs, and browser session recordings.
- **Security by design**: Enforce local execution safeguards with granular tool approval gates, workspace directory scoping, local proxying, and corporate VPC Service Controls.
- **Google platform integrations**: Curated bundles of skills, MCP servers, and extensions engineered with product teams across Google, including Firebase, Android, Modern Web, Chrome DevTools, Flutter, Google Cloud Data, Maps, Science, and the Antigravity SDK.

### Frontier models and dynamic reasoning

Antigravity leverages Google DeepMind's frontier Gemini models with dynamic reasoning controls. Adjust reasoning effort per conversation turn or delegate long-running tasks to autonomous agent swarms. Greyed-out models in the selector are shown for reference and require a paid Google AI Pro or Google AI Ultra plan.

### Product comparison (capability names)

The page compares these capabilities across App, Mobile, Web, CLI, IDE Ext., and SDK. The per-surface check marks are not present in the Markdown twin, so they are not reproduced here.

- Desktop application
- Native mobile apps (Android, iOS, iPadOS)
- Web application (antigravity.google.com)
- Remote Agents (cloud environment)
- Terminal user interface (TUI)
- Editor extensions (VS Code, JetBrains, Android Studio, VS, Zed, Xcode, Eclipse)
- Programmatic Python SDK
- Remote control & headless execution
- Workspace & Git worktree isolation
- Agent swarms (/swarm)
- Teamwork orchestration (/teamwork)
- Deep reasoning mode (/boost)
- Interactive visual artifacts & diffs
- Sandboxed Chromium browser automation
- Custom skills (SKILL.md) & rule files
- Model Context Protocol (MCP) clients
- Scheduled tasks & cron sidecars
- Corporate SSO & BYOID (Workforce Identity)
- Regional data residency (US & EU)
- VPC Service Controls (VPC-SC)
- Request, response & telemetry logging

Capabilities are tailored to each surface's execution target. Local MCP client configs, local cron sidecars, and `/teamwork` apply to local surfaces. Gemini Enterprise is not supported on Web or Mobile. Enterprise features under IDE Ext. apply to Antigravity IDE extensions (VS Code, Visual Studio, JetBrains, Android Studio, Zed, Xcode, and Eclipse).

### Documentation pillars

| Pillar | Name | Description |
| --- | --- | --- |
| Start here | Get started | Install the Antigravity App or mobile apps, launch Antigravity Web, set up the CLI and SDK, and configure IDE extensions. |
| Concepts and guides | Learn | Build AI engineering fundamentals (prompting, context, and agents), then follow step-by-step build guides. |
| Extensibility | Extend | Author custom skills (`SKILL.md`), connect MCP servers, and define lifecycle hooks. |
| Security | Enterprise | Corporate SSO and BYOID, regional data residency, VPC Service Controls, and Cloud Logging. |
| Ecosystem | Build with Google | Firebase, Chrome DevTools, Android CLI, Dart and Flutter, Science, and Data Agent Kit skills. |
| Specs | Reference | CLI command manuals, models specifications, settings schemas, and API references. |

## Notes

- Antigravity is a separate product from Claude Code (anthropic-claude-code* skills), OpenAI Codex (openai-codex), OpenCode (opencode-usage) and Gemini CLI (google-gemini-cli). Its skills, MCP, hooks and subagents are Antigravity's own mechanisms.
- The page's interactive UI mock-ups and the interactive model selector are not reproduced; only descriptive text and the SDK code are kept.
- Source: https://antigravity.google/docs/overview (retrieved 2026-12-23; the comparison check marks are missing from the Markdown source and were not checked)

## Related

- [Quickstart: install the surfaces](./install-app.md)
- [Models](./models.md)
- [Plans](./plans.md)
- [Features in the app and CLI](./features-shared.md)
