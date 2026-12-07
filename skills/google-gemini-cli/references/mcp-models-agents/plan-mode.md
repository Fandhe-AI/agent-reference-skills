---
source: https://geminicli.com/docs/cli/plan-mode
---

# Plan Mode

Plan Mode is a read-only environment for researching, designing, and planning a solution before Gemini CLI modifies any code.

## Signature / Usage

Plan Mode is enabled by default. You can manage this setting using the `/settings` command.

### Enter Plan Mode

To start Gemini CLI directly in Plan Mode by default, use `/settings` and set **Default Approval Mode** to `Plan`. To launch Gemini CLI in Plan Mode once, use `gemini --approval-mode=plan` when launching Gemini CLI.

To start Plan Mode while using Gemini CLI:

- **Keyboard shortcut:** Press `Shift+Tab` to cycle through approval modes (`Default` -> `Auto-Edit` -> `Plan`). Plan Mode is automatically removed from the rotation when Gemini CLI is actively processing or showing confirmation dialogs.
- **Command:** Type `/plan [goal]` in the input box. The `[goal]` is optional; for example, `/plan implement authentication` will switch to Plan Mode and immediately submit the prompt to the model.
- **Natural Language:** Ask Gemini CLI to "start a plan for...". Gemini CLI calls the `enter_plan_mode` tool to switch modes. This tool is not available when Gemini CLI is in YOLO mode.

### Workflow

1. **Provide a goal:** Describe what you want to achieve. Gemini CLI will enter Plan Mode (if it's not already) to research the task.
2. **Discuss and agree on strategy:** Gemini CLI discusses its findings and proposed strategy with you. It may ask you questions or present different implementation options using `ask_user`. Gemini CLI will stop and wait for your confirmation before drafting the formal plan.
3. **Review the plan:** Gemini CLI creates a detailed implementation plan as a Markdown file in your plans directory. You can open and read this file, or press `Ctrl+X` to open the plan directly in your configured external editor.
4. **Approve or iterate:** Approve the plan to start implementation immediately (**Yes, automatically accept edits** or **Yes, manually accept edits**), provide feedback in the input box or edit the plan file directly, or cancel with `Esc`.

### Collaborative plan editing

1. **Open the plan:** Press `Ctrl+X` when Gemini CLI presents a plan for review.
2. **Edit or comment:** The plan opens in your configured external editor (for example, VS Code or Vim). You can modify steps (reorder, delete, or rewrite) or leave comments (for example, "Wait, shouldn't we use the existing `Logger` class here?").
3. **Save and close:** Save your changes and close the editor.
4. **Review and refine:** Gemini CLI automatically detects the changes, reviews your comments, and adjusts the implementation strategy, then presents the refined plan for final approval.

### Exit Plan Mode

- **Approve a plan:** When Gemini CLI presents a finalized plan, approving it automatically exits Plan Mode and starts the implementation.
- **Keyboard shortcut:** Press `Shift+Tab` to cycle to the desired mode.
- **Natural language:** Ask Gemini CLI to "exit plan mode" or "stop planning."

### Non-interactive execution

When running Gemini CLI in non-interactive environments (such as headless scripts or CI/CD pipelines), the policy engine automatically approves the `enter_plan_mode` and `exit_plan_mode` tools without prompting for user confirmation. When exiting Plan Mode to execute the plan, Gemini CLI automatically switches to YOLO mode instead of the standard Default mode, so implementation steps run without hanging on interactive tool approvals.

```bash
gemini --approval-mode plan -p "Analyze telemetry and suggest improvements"
```

### Commands

- **`/plan copy`**: Copy the currently approved plan to your clipboard.

## Options / Props

### Tool restrictions (allowed tools)

| Category | Tools |
| --- | --- |
| FileSystem (Read) | `read_file`, `list_directory`, `glob` |
| Search | `grep_search`, `google_web_search`, `web_fetch` (requires explicit confirmation), `get_internal_docs` |
| Research subagents | `codebase_investigator`, `cli_help` |
| Interaction | `ask_user` |
| MCP tools (Read) | Read-only MCP tools (for example, `github_read_issue`, `postgres_read_schema`) and core MCP resource tools (`list_mcp_resources`, `read_mcp_resource`) |
| Planning (Write) | `write_file` and `replace`, only allowed for `.md` files in the `~/.gemini/tmp/<project>/<session-id>/plans/` directory or your custom plans directory |
| Skills | `activate_skill` (allows loading specialized instructions and resources in a read-only manner) |

## Notes

- Plan Mode enforces strict safety policies to prevent accidental changes; the tools above are the only allowed tools.
- Cleanup: by default, Gemini CLI automatically cleans up old session data, including all associated plan files and task trackers. Sessions (and their plans) are retained for 30 days. Customize via `/settings` (search for **Enable Session Cleanup** or **Keep chat history**) or in `settings.json`. Manual deletion also removes all associated artifacts: use `gemini --delete-session <index|id>`, or press `/resume`, navigate to a session, and press `x`. Files in a custom plans directory are not automatically deleted and must be managed manually.
- Planning workflows: Plan Mode provides building blocks (`enter_plan_mode`, `exit_plan_mode`, `ask_user`) for structured research and design, implemented as extensions. The built-in planner uses an adaptive workflow to analyze your project, consult you on trade-offs via `ask_user`, and draft a plan for your approval. Conductor (https://github.com/gemini-cli-extensions/conductor) is a spec-driven development extension that organizes work into "tracks" and stores persistent artifacts in your project's `conductor/` directory.
- Automatic model routing and customization (policies, skills, hooks, custom plan directory) are covered in the Plan Mode customization page.
- Gemini CLI's Plan Mode is distinct from plan mode in Claude Code (anthropic-claude-code-*), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/cli/plan-mode (v0.72.1, retrieved 2026-12-07)
- See also: Subagents (https://geminicli.com/docs/core/subagents)

## Related

- [Plan Mode customization](./plan-mode-customization.md)
- [Model steering](./model-steering.md)
- [MCP resource tools](./mcp-resources.md)
