---
source: https://antigravity.google/docs/getting-started
---

# Start a Project

Start your first task in the App (Projects), the CLI (TUI session), or an IDE extension.

## Signature / Usage

### Antigravity CLI

Navigate to any codebase directory in your terminal and start a session:

```bash
mkdir agy-demo && cd agy-demo
agy
```

Enter your first task prompt and press Enter:

```prompt
Write a simple python script to fetch web page text
```

The agent indexes the workspace and creates `main.py` in your workspace. Press Y when prompted to approve the file creation (in `auto` mode, workspace edits and sandboxed commands run automatically).

Inspect diffs or review artifacts at any time:

- Run `/diff` to open the interactive diff viewer and inspect the changes made in each turn, or press Ctrl + R when notified to review generated artifacts such as implementation plans (press Esc to return to the prompt).
- Press Shift + Tab inside the prompt box if you want to switch between `auto`, `plan`, `default`, and `accept-edits` execution modes.

Execute a test command with the agent to verify the output:

```text
Run the python script and show me the output
```

Press Y to confirm and run `python3 main.py` (in `auto` mode, the agent runs it inside the terminal sandbox automatically). Once finished, press Ctrl + D (or type `/exit`) to close the TUI session.

### Antigravity App

Agents operate within **Projects**, which define the repository boundaries, file scopes, and security permissions for your workspaces.

1. Click the **New Project** icon (folder with a plus sign) in the left sidebar.
2. Click **Add Folder** to select one or more local Git repositories or working directories.
3. Click **Create**.
4. Type your instruction in the prompt input (for example: `Add unit tests for the authentication handlers`) and press Enter.
5. Choose a **Mode** in the setup modal to boot up your agent (in the **Software Engineering** interface layout):
   - **Local mode**: The agent operates directly in your active folders.
   - **New worktree mode**: The agent operates in an isolated Git worktree.

In the **Knowledge Work** interface layout, conversations run directly in your project's folders without prompting for a Git worktree, or you can start chatting directly from **Home** without creating a project first.

### IDE extensions

1. Open your workspace folder, repository, or solution in your preferred editor.
2. Open the Antigravity panel or agent view in your IDE.
3. Enter a task prompt in the conversation panel to start an agent session that shares context and customizations with the rest of the Antigravity ecosystem.
4. Inspect interactive implementation plans, review granular inline diffs, and execute multi-step engineering tasks directly inside your editor.

## Notes

- Antigravity projects and `.agents/skills` customizations are Antigravity's own; the `.agents/skills/` path coincides with the install location used by Codex and OpenCode for skills installed via `npx skills`, but the contents are separate products' mechanisms.
- Source: https://antigravity.google/docs/getting-started (retrieved 2026-12-07)

## Related

- [Install the CLI](./install-cli.md)
- [Install the App](./install-app.md)
- [Shortcuts and commands](./shortcuts-and-commands.md)
