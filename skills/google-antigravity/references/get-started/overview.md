---
source: https://antigravity.google/docs/overview
---

# Antigravity Overview

Antigravity delivers native agentic assistance across four product surfaces (App, CLI, IDE extensions, SDK) that run on a shared agent harness co-trained with Gemini models.

## Signature / Usage

Evolved from the Agent Manager into a standalone desktop command center (Antigravity App) alongside native terminal, editor, and programmatic SDK interfaces, Antigravity supports both synchronous interactive pair-programming and asynchronous background agent workflows independent of a single IDE.

SDK surface example from the overview page (Python 3.10+):

Adapted (not in the official docs): the `allow` / `deny` import is changed from `google.antigravity.hooks.policy` to `google.antigravity.policy`, where the SDK policy pages export these builders.

```python
from google.antigravity import Agent, LocalAgentConfig
from google.antigravity.policy import allow, deny

# Configure stateful agent harness and safety policies
config = LocalAgentConfig(
    policies=[allow("view_file"), deny("run_command")],
    system_instructions="You are a senior software architect.",
)

# Execute multi-turn conversation in async context
async with Agent(config) as agent:
    response = await agent.chat("Audit the repository architecture.")
    print(await response.text())
```

### Surfaces

| Surface | Version / marker | Description |
| --- | --- | --- |
| Antigravity App | v2.5+ | A standalone desktop application for launching, orchestrating, and inspecting autonomous agent teams with visual diff and plan inspection. |
| Antigravity CLI | `agy` · v1.2+ | A keyboard-first terminal client that runs Antigravity workflows in local shells, remote cloud environments, and SSH sessions. |
| For IDEs | 6 IDEs | Editor extensions that embed agentic capabilities, inline completions, and side-panel interactions directly in your IDE. |
| Antigravity SDK | Python | A programmatic Python SDK for building, customizing, and deploying autonomous AI agents and harnesses in your own applications and CI/CD pipelines. |

### Core agent capabilities

Every Antigravity surface runs on a shared, highly optimized agent harness co-trained with Gemini models, combining synchronous turn-by-turn code editing and tool execution with asynchronous background subagents, scheduled cron sidecars, and automated verification loops.

- **Frontier Gemini models (Gemini 4 & 3.8)**: Co-trained with Google DeepMind. Powering all local agents with frontier speed, configurable reasoning levels, and large context capacity across Gemini 4 Neon, Gemini 4 Carbon, Gemini 4 Argon, Gemini 4 Hydrogen, Gemini 3.8 Flash, and Gemini 3.1 Pro.
- **Asynchronous subagents**: Delegate complex background tasks to concurrent subagents working across isolated Git worktrees without blocking your active terminal or editor session.
- **Visual artifacts**: Track and verify agent output with structured visual reports, including interactive implementation plans, unified multi-file diffs, and browser session recordings.
- **Security by design**: Enforce local execution safeguards with granular tool approval gates, workspace directory scoping, local proxying, and corporate VPC Service Controls.
- **Google platform integrations**: Curated bundles of skills, MCP servers, and extensions engineered with product teams across Google, including Firebase, Android, Modern Web, Chrome DevTools, Flutter, Google Cloud Data, Maps, Science, and the Antigravity SDK.

### Frontier models and dynamic reasoning

Antigravity leverages Google DeepMind's frontier Gemini models with dynamic reasoning controls. Adjust reasoning effort per conversation turn or delegate long-running tasks to autonomous agent swarms. Greyed-out models in the selector are shown for reference and require a paid Google AI Pro or Google AI Ultra plan.

### Product comparison (capability names)

The page compares these capabilities across App, CLI, IDE Ext., and SDK. The per-surface check marks are not present in the Markdown twin, so they are not reproduced here.

- Desktop application
- Terminal user interface (TUI)
- Editor extensions (VS Code, JetBrains, VS, Zed, Xcode, Eclipse)
- Programmatic Python SDK
- Remote control & headless execution
- Workspace & Git worktree isolation
- Multi-agent swarms (/teamwork)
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

Capabilities are tailored to each surface's execution target. Enterprise features under IDE Ext. apply to Antigravity IDE extensions (GA in VS Code, Visual Studio, JetBrains, Zed, Xcode, and Eclipse).

### User and enterprise tiers

- **Individual developers**: Free tier, Pro & Ultra plans; Desktop & terminal clients (Antigravity App and the `agy` command-line interface); all IDE extensions (VS Code, JetBrains IDEs, Xcode, Zed, and Visual Studio); flexible individual plans and AI credits (start at $0/month on the Free plan, or upgrade to Google AI Plus, Pro, or Ultra for higher rate limits and optional AI credit overages); skills, MCP & rules (project-level custom skills (`SKILL.md`), stdio/SSE MCP servers, and behavior rule sets).
- **Enterprise engineering organizations** (Google Cloud ToS, VPC-SC): Corporate SSO & BYOID (Google Cloud SSO, BYOID via Workforce Identity Federation such as Okta, or Application Default Credentials); regional data residency (global, US multi-region, EU multi-region); VPC Service Controls and IAM role governance; request & telemetry logging within your Google Cloud project; flexible billing (Gemini Enterprise Agent Platform API consumption or Gemini Enterprise licenses); zero model training guarantee (prompts, code, and transcripts are never stored outside your private environments or used to train models, governed by the Google Cloud Terms of Service).

### Documentation pillars

| Pillar | Name | Description |
| --- | --- | --- |
| Start here | Get started | Install the Antigravity App, set up the CLI, integrate the SDK, and configure IDE extensions. |
| Concepts and guides | Learn | Build AI engineering fundamentals (prompting, context, and agents), then follow step-by-step build guides. |
| Extensibility | Extend | Author custom skills (`SKILL.md`), connect MCP servers, and define lifecycle hooks. |
| Security | Enterprise | Corporate SSO and BYOID, regional data residency, VPC Service Controls, and Cloud Logging. |
| Ecosystem | Build with Google | Firebase, Chrome DevTools, Android CLI, Dart and Flutter, Science, and Data Agent Kit skills. |
| Specs | Reference | CLI command manuals, models specifications, settings schemas, and API references. |

## Notes

- Antigravity is a separate product from Claude Code (anthropic-claude-code* skills), OpenAI Codex (openai-codex), OpenCode (opencode-usage) and Gemini CLI (google-gemini-cli). Its skills, MCP, hooks and subagents are Antigravity's own mechanisms.
- The page's interactive UI mock-ups and the interactive model selector are not reproduced; only descriptive text and the SDK code are kept.
- Adapted from the official docs (corrected): the overview example imports `allow` / `deny` from `google.antigravity.hooks.policy`; the SDK policies page (https://antigravity.google/docs/sdk/policies) lists them under `google.antigravity.policy` and `hooks.policy` only for `enforce` / `flatten_policies` / `Predicate` / `AskUserHandler`.
- Source: https://antigravity.google/docs/overview (retrieved 2026-12-07)

## Related

- [Quickstart: install the surfaces](./install-app.md)
- [Models](./models.md)
- [Plans](./plans.md)
- [Features in the app and CLI](./features-shared.md)
