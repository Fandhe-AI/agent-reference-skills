---
source: https://antigravity.google/docs/features
---

# Features: Antigravity App

Features specific to the Antigravity App: Knowledge Work layout, conversations outside projects, SSH, search, side panel, MCP Apps, voice mode, automations, built-in browser, PDF viewer, Jupyter notebooks, terminal, and the Git-native Review pane.

## Signature / Usage

Local servers that don't use HTTPS must include the scheme in the built-in browser address bar:

```text
http://localhost:3000
```

Interface layout is switched in **Settings** > **General** > **Interface Layout**.

### Knowledge Work and interface layouts

With a personal Google Account, switch between the **Knowledge Work** layout (focused on conversation, documents, artifacts, and folder outputs) and the **Software Engineering** layout (with Git worktrees, change review, terminals, and subagent cards) in **Settings** > **General** > **Interface Layout** (`v2.30.0+`). Both interface layouts share the same agent, models, permissions, skills, MCP servers, and plugins.

### Left sidebar

The left sidebar groups conversations by status, supports pinning workspaces and conversations, and includes an inline **Plugins** section. Open **Customize Sidebar** to configure **Auto Pin**, sorting, activity filters, and optional badges such as **Pull Requests**. To reorder a focused sidebar row, press Option + Shift + ↑ / ↓ (macOS) or Alt + Shift + ↑ / ↓ (Windows and Linux).

- **Conversation navigator**: in multi-turn conversations, a navigator rail displays turn groups with AI-generated chapter titles so you can jump between sections; after scrolling down, click **Scroll to Top** to return to the start.
- **Conversation-only revert**: when reverting to an earlier turn, you can revert only the conversation history and keep your workspace file edits.
- **Prompt deep links**: open the app with a pre-filled prompt using `antigravity://open?prompt=<text>`.

### Conversations outside of projects

Start quick, one-off conversations outside of any project. These sessions run in a local scratch folder. They have their own settings and permissions in addition to inheriting from global permissions.

### Connect over SSH

Open a remote 64-bit Linux machine in a dedicated `(SSH: <host>)` window over OpenSSH (`v2.33.0+`):

- **Automatic setup**: Click **Create New Project** (**+**) next to **Projects** and select **SSH Host...**, or run **Connect to SSH Host...** from the command palette. Antigravity installs its remote server automatically using your `~/.ssh/config`, keys, and `ProxyJump` hosts.
- **Remote execution**: Projects, Git worktrees, agents, terminals, the terminal sandbox, and `~/.gemini/` customizations run on the host.
- **Persistent agents**: Closing the window disconnects SSH while keeping running agents active until you reconnect or run **Stop SSH Server...**.

### Search and command palette

Press Cmd + K (macOS) or Ctrl + K (Windows and Linux) to search past conversations by title, project, and full text, including your prompts and the agent's responses. The same command palette also finds files in your project, runs app commands, and starts a conversation in another project.

### Side panel and Overview panel

Open artifacts, files, diffs, terminals, subagent conversations, and web pages as tabs in the side panel, next to your conversation. The **Overview** panel at the top right of each conversation lists the changes, artifacts, subagents, and links that the conversation produced, so you can open any of them in one click. To work in two conversations at once, split the window.

### MCP Apps

Plugins and MCP servers can attach interactive HTML views to MCP tools using the open MCP Apps extension (SEP-1865). Views render inline in chat, in the side panel beside your conversation, full-page from the left sidebar, or as custom file viewers and editors for specific file extensions, while running inside an isolated iframe with a strict Content Security Policy.

### Voice mode

Talk with the agent out loud, and hear it answer in real time. With voice mode in Antigravity, enabled by **Gemini Live**, click **Start Voice mode** in an empty message box to start a spoken conversation in which you can give and steer tasks, answer by voice (allow or deny permission prompts and answer the agent's questions without clicking; destructive actions still need a click on screen), and hear progress when you want it (the agent works quietly by default).

### Automations

Automations (previously called scheduled tasks) let you plan ahead with your projects by sending messages to your agents on a schedule, even while you're away. Open them from **Automations** in the left sidebar:

- **Repeatable**: Set up time-based triggers to start conversations periodically.
- **Model tier**: Each automation runs on the model tier you choose: Flash Lite, Flash (the default), or Pro.
- **Approximate timing**: Runs start close to their scheduled time rather than on the exact minute. Antigravity spreads them out by up to 10% of the interval, and by no more than 15 minutes.
- **Run on demand**: Run an automation right away with **Run Now** from its menu, or select **Create with Prompt** to have the agent walk you through setting up a new one.

For a timer or recurring check inside a single conversation, in either the App or the CLI, use the `/schedule` command.

### Built-in browser

Use the built-in browser to check your running app or read documentation in the side panel, next to your conversation, and to point the agent to exactly what you see on a page.

- **Open a page**: Click a web link in an agent response to open it in the built-in browser (`v2.30.0+`: hold Cmd on macOS or Ctrl on Windows and Linux, or middle-click, to open in a background tab, Cmd + Shift or Ctrl + Shift for a new foreground tab, or Shift to open in your default external browser). To open a blank browser tab, press Cmd + T (macOS) or Ctrl + T (Windows and Linux), or click **+** in the side panel, and then choose **Browser**.
- **Go to a URL or search**: Type in the address bar. For local servers that don't use HTTPS, include `http://`, for example `http://localhost:3000`.
- **Navigate and capture**: Use **Back**, **Forward**, **Reload**, **Downloads**, **Add screenshot to conversation**, or **Open in external browser** in the toolbar. Click the connection security icon in the address bar to check certificate details or delete cookies and site data for that site (`v2.30.0+`).
- **Keep sign-ins separate**: The built-in browser keeps its own cookies and sign-ins per Antigravity account, separate from your Chrome profile. Configure link behavior, download folder, browsing history, and actuation rules in **Settings** > **Browser** (`v2.30.0+`).

To point the agent to part of a page (`v2.30.0+`), select text and right-click to choose **Comment** (or press C) to leave anchored feedback, or **Quote** (or press Cmd + L on macOS, Ctrl + L on Windows and Linux) to insert the selected passage and page URL into your message box. On personal Google Accounts, Google Workspace pay-as-you-go, Gemini Team, and Gemini Enterprise plans (with **Browser access** enabled), and connected Google Cloud pay-as-you-go projects, the agent can also drive the built-in browser directly across single or parallel tabs: ask in plain language or run `/browser`. Free-tier or unmanaged Google Workspace accounts (without Workspace pay-as-you-go, Gemini Team, Gemini Enterprise, or a connected Google Cloud project) don't include the built-in browser and connect `/browser` to local Google Chrome instead.

### PDF viewer

PDF files open in the side panel. To open a PDF from your project, click it in an agent response, or click **+** in the side panel, choose **Open File**, and search for the PDF. Links to PDFs on the web open in the built-in browser. Use the toolbar at the bottom to show page thumbnails, change pages, zoom, and fit the page or the width; the **More actions** menu at the top searches the PDF, downloads it, or copies its path. Select text and click **Comment** (C) or **Quote** (Cmd + L on macOS, Ctrl + L on Windows and Linux), the same as on a web page.

### Jupyter notebooks

Open `.ipynb` files in the side panel to view rendered Markdown cells, syntax-highlighted code cells with execution counts, and inline text, image, and error outputs. Use the **Preview** / **Raw** toggle in the header to inspect the underlying JSON, or add inline comments on cells to send feedback to the agent.

### Integrated terminal

Open a terminal in the side panel: click **+** and choose **Terminal**. To show or hide the terminal at any time, press Cmd + J (macOS) or Ctrl + J (Windows and Linux).

### Version control system (VCS) panel

The Antigravity App provides a Git-native **Review** pane for the changes in your project. Open it from any conversation by clicking **Review** in the **Overview** panel, and then perform the following actions:

- **Compare views**: **Uncommitted** (all staged and unstaged working tree changes), **Branch** (all changes made on the current branch), **Agent Edits** (files that the agent modified in the conversation).
- **File actions**: Stage, unstage, or discard unstaged changes per file.
- **Repo actions**: **Commit** (create local commits, with a generated commit message if you leave the message empty), **Amend** (add changes to the latest commit), **Push** (send branch commits to a remote repository).
- **Feedback**: Comment on lines in a diff to send feedback to the agent.

## Notes

- Antigravity App automations, MCP Apps and plugins are Antigravity's own mechanisms; they are separate from Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex) and OpenCode (opencode-usage) features of similar names.
- Source: https://antigravity.google/docs/features#antigravity-app-features (retrieved 2026-12-26)

## Related

- [Features shared by the App and CLI](./features-shared.md)
- [Features: Antigravity CLI](./features-cli.md)
- [Cheat sheet: App](./cheatsheet-app.md)
