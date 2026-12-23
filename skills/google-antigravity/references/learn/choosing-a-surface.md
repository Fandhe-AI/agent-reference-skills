---
source: https://antigravity.google/docs/learn/choosing-a-surface
---

# Choosing a surface

The Antigravity App, Antigravity Mobile, Antigravity Web, Antigravity CLI, and IDE extensions share the same assistant and sign-in, so you can mix them on one project. The Python SDK flips that around: your own program calls the assistant.

## Signature / Usage

Try the CLI's one-shot mode:

```bash
agy -p "Summarize this project"
```

Call the assistant from Python (`pip install google-antigravity`, then set `GEMINI_API_KEY`):

```python
import asyncio
from google.antigravity import Agent, LocalAgentConfig

async def main() -> None:
    # Uses your GEMINI_API_KEY by default; see Local models for offline use
    async with Agent(LocalAgentConfig()) as agent:
        response = await agent.chat("Summarize README.md in three bullets.")
        print(await response.text())

asyncio.run(main())
```

## Options / Props

### Which one to pick

| If you want to… | Start with | Why it fits |
| --- | --- | --- |
| Build code, review drafts, PDFs, or web pages visually, multitask, or schedule jobs | **Antigravity App** | Desktop workspace, no command line needed, plus a **Knowledge Work** layout on personal Google Accounts. |
| Start, monitor, review, and approve runs away from your desk | **Antigravity Mobile** (or **Antigravity Web**) | Native Android, iOS, and iPadOS apps (plus browser access) for [cloud agents](../app-agent/remote-agents.md) and [paired computers](./working-remotely.md). |
| Work in a terminal, use remote servers, or automate steps in scripts | **Antigravity CLI** (`agy`) | Keyboard-friendly and easy to run as a single command. |
| Stay inside your current code editor while editing and debugging | **IDE extensions** | Adds a chat panel and inline edit previews beside your files. |
| Let your software call Antigravity, or run offline on local models | **Python SDK** (`google-antigravity`) | Runs the assistant from code with custom functions or offline models. |

### What each surface adds

| Surface | Details | Best when |
| --- | --- | --- |
| **Antigravity App** | Several chats at once, with files, web pages, PDFs, notebooks, and change previews in a side panel. App-only extras include scheduled **Automations**, [MCP Apps](../customize/mcp-apps.md), and [remote Linux folders over SSH](../app-agent/ssh.md). See [App features](../get-started/features-app.md). | You want a visual workspace for writing, research, coding, or running parallel tasks. |
| **Antigravity CLI** | The same assistant in your terminal. [Headless mode](../cli/headless.md) (`agy -p`) answers one prompt without opening a chat window. See [settings and tips](../cli/settings-and-tips.md). | You live in the terminal, work over SSH, or want single-command runs in scripts. |
| **IDE extensions** | Chat and inline edit previews in Visual Studio Code, Visual Studio, JetBrains IDEs, Zed, Xcode, Eclipse, and Android Studio. Other editors can connect through the Agent Client Protocol ([ACP](../ide/acp.md)). See [IDE extensions](../ide/extensions.md). | You're actively editing or debugging and want help right beside your code. |
| **Python SDK** | Custom functions, code-based approval rules, external tools, or offline [local models](../sdk/local-models-litert.md) such as LiteRT and Ollama with no API key. See [SDK overview](../sdk/overview.md). | Your own software calls the assistant, enforces approval rules in code, or runs offline. |

### What carries over when you switch

| Scope | What it covers |
| --- | --- |
| **Shared** by the App, CLI, and IDE extensions | Your sign-in, project instructions, and customization folders (`.agents/` and `~/.gemini/config/`), including skills and App-installed plugins. |
| **CLI-only** | Terminal preferences, keyboard shortcuts, and extra CLI skill folders. |
| **Python SDK** | Your code sets its own instructions, tools, permissions, and API key (or local model), with optional reuse of shared skills. |

## Notes

- For coding, use the App to delegate multi-file builds and review plans or change previews across parallel chats; use an IDE extension when you're editing hands-on beside your cursor.
- Interface layouts (**Settings** > **General** > **Interface Layout**, personal Google Accounts): **Software Engineering** shows code previews, terminals, and developer tools; **Knowledge Work** hides coding controls to focus on chats, documents, and folders. Both use the same assistant, models, skills, and permissions. Business and Gemini Enterprise accounts always use **Software Engineering**. See [Getting started with Knowledge Work](./knowledge-work.md).
- Surfaces only set where you type and view work. To run on another machine or in the cloud, see [Working remotely](./working-remotely.md); for multi-agent work, see [Choosing an agent pattern](./choosing-an-agent-pattern.md).
- The page lists scheduled **Automations** as an App-only extra. The `/automation` command page also lists Antigravity Web, where cloud automations run on Remote Agents; see [/automation](../cli/command-automation.md).
- For a managed cloud API instead of the SDK, see the Gemini API Antigravity Agent docs (https://ai.google.dev/gemini-api/docs/antigravity-agent).
- For folder paths see [Customization discovery](../customize/customization-discovery.md). For enterprise SSO or API key setup see [App sign-in](../get-started/authenticate-app.md) and [CLI sign-in](../get-started/authenticate-cli.md).
- Antigravity surfaces are separate from Claude Code, OpenAI Codex, and OpenCode; see the anthropic-claude-code-surfaces, openai-codex, and opencode-usage skills for those.
- Source: https://antigravity.google/docs/learn/choosing-a-surface (retrieved 2026-12-23)

## Related

- [Extending Antigravity](./extending-antigravity.md)
- [Antigravity overview](../get-started/overview.md)
- [Permissions and unattended runs](./permissions-and-unattended-runs.md)
- [Learn overview](./overview.md)
