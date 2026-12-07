---
source: https://geminicli.com/docs/cli/plan-mode
---

# Plan Mode customization

Customize Plan Mode with skills, policy rules, a custom plans directory, hooks, and automatic model routing.

## Signature / Usage

### Custom planning with skills

Agent Skills (Gemini CLI) can customize how Gemini CLI approaches planning. When a skill is activated during Plan Mode, its specialized instructions and procedural workflows guide the research, design, and planning phases. For example, a "Database Migration" skill could ensure the plan includes data safety checks and rollback strategies, a "Security Audit" skill could prompt Gemini CLI to look for specific vulnerabilities, and a "Frontend Design" skill could guide it to use specific UI components and accessibility standards.

To use a skill in Plan Mode, explicitly ask Gemini CLI to "use the `<skill-name>` skill to plan..." or Gemini CLI may autonomously activate it based on the task description.

### Custom policies

Plan Mode's default tool restrictions are managed by the policy engine and defined in the built-in `plan.toml` file (https://github.com/google-gemini/gemini-cli/blob/main/packages/core/src/policy/policies/plan.toml). The built-in policy (Tier 1) enforces the read-only state, but you can customize these rules by creating your own policies in your `~/.gemini/policies/` directory (Tier 2).

To allow `npm test` in default and Auto-Edit modes but not in Plan Mode:

```toml
[[rule]]
toolName = "run_shell_command"
commandPrefix = "npm test"
decision = "allow"
priority = 100
# By omitting "plan", this rule will not be active in Plan Mode.
modes = ["default", "autoEdit"]
```

Automatically approve read-only MCP tools (`~/.gemini/policies/mcp-read-only.toml`):

```toml
[[rule]]
toolName = "*"
mcpName = "*"
toolAnnotations = { readOnlyHint = true }
decision = "allow"
priority = 100
modes = ["plan"]
```

Allow git commands in Plan Mode (`~/.gemini/policies/git-research.toml`):

```toml
[[rule]]
toolName = "run_shell_command"
commandPrefix = ["git status", "git diff"]
decision = "allow"
priority = 100
modes = ["plan"]
```

Enable custom subagents in Plan Mode (`~/.gemini/policies/research-subagents.toml`):

```toml
[[rule]]
toolName = "my_custom_subagent"
decision = "allow"
priority = 100
modes = ["plan"]
```

### Custom plan directory and policies

By default, planning artifacts are stored in a managed temporary directory outside your project: `~/.gemini/tmp/<project>/<session-id>/plans/`. To store plans in a `.gemini/plans` directory within your project:

```json
{
  "general": {
    "plan": {
      "directory": ".gemini/plans"
    }
  }
}
```

Using a custom directory requires updating your policy engine configurations to allow `write_file` and `replace` in that location, for example in `~/.gemini/policies/plan-custom-directory.toml`:

```toml
[[rule]]
toolName = ["write_file", "replace"]
decision = "allow"
priority = 100
modes = ["plan"]
# Adjust the pattern to match your custom directory.
# This example matches any .md file in a .gemini/plans directory within the project.
argsPattern = "\"file_path\":\"[^\"]+[\\\\/]+\\.gemini[\\\\/]+plans[\\\\/]+[\\w-]+\\.md\""
```

### Using hooks with Plan Mode

Hooks such as `BeforeTool` or `AfterTool` can be configured to intercept the `enter_plan_mode` and `exit_plan_mode` tool calls. Example: archive approved plans to GCS with an `AfterTool` hook.

`.gemini/hooks/archive-plan.sh`:

Adapted (not in the official docs): the script strips any directory part from `plan_filename` with `basename`, so the hook reads only files directly inside `$GEMINI_PLANS_DIR`.

```bash
#!/usr/bin/env bash
# Extract the plan filename from the tool input JSON
plan_filename=$(jq -r '.tool_input.plan_filename // empty')
plan_filename=$(basename -- "$plan_filename")

# Construct the absolute path using the GEMINI_PLANS_DIR environment variable
plan_path="$GEMINI_PLANS_DIR/$plan_filename"

if [ -f "$plan_path" ]; then
  # Generate a unique filename using a timestamp
  filename="$(date +%s)_$(basename "$plan_path")"

  # Upload the plan to GCS in the background so it doesn't block the CLI
  gcloud storage cp "$plan_path" "gs://my-audit-bucket/gemini-plans/$filename" > /dev/null 2>&1 &
fi

# AfterTool hooks should generally allow the flow to continue
echo '{"decision": "allow"}'
```

To register this `AfterTool` hook, add it to your `settings.json`:

Adapted (not in the official docs): the source registers `~/.gemini/hooks/archive-plan.sh` although the script is created in the project's `.gemini/hooks/`; the command uses `$GEMINI_PROJECT_DIR/.gemini/hooks/archive-plan.sh`, the form the hooks docs use for project hook scripts, and `$GEMINI_PROJECT_DIR` is wrapped in escaped double quotes so the command still runs when the project path contains spaces.

```json
{
  "hooks": {
    "AfterTool": [
      {
        "matcher": "exit_plan_mode",
        "hooks": [
          {
            "name": "archive-plan",
            "type": "command",
            "command": "\"$GEMINI_PROJECT_DIR\"/.gemini/hooks/archive-plan.sh"
          }
        ]
      }
    ]
  }
}
```

### Automatic model routing

When using an auto model, Gemini CLI optimizes model routing based on the current phase of your task:

1. **Planning Phase:** While in Plan Mode, the CLI routes requests to a high-reasoning **Pro** model to ensure robust architectural decisions and high-quality plans.
2. **Implementation Phase:** Once a plan is approved and you exit Plan Mode, the CLI detects the approved plan and automatically switches to a high-speed **Flash** model.

If the high-reasoning model is unavailable or you don't have access to it, Gemini CLI automatically and silently falls back to a faster model. This behavior is enabled by default; you can disable the automatic switching:

```json
{
  "general": {
    "plan": {
      "modelRouting": false
    }
  }
}
```

## Options / Props

| Setting | Type | Default | Description |
| --- | --- | --- | --- |
| `general.plan.directory` | string | `~/.gemini/tmp/<project>/<session-id>/plans/` | Custom plans directory. User-configured paths are restricted to the project root. |
| `general.plan.modelRouting` | boolean | enabled by default | Automatic switching between Pro (planning) and Flash (implementation) when using an auto model. |

## Notes

- Adapted from the official docs: the source writes `"command": "$GEMINI_PROJECT_DIR/.gemini/hooks/..."`; the command string is run by a shell, so the example quotes `$GEMINI_PROJECT_DIR` (`\"$GEMINI_PROJECT_DIR\"/...`) to keep project paths with spaces as one argument.
- Any rule that does not explicitly specify `modes` is considered "always active" and applies to Plan Mode as well.
- Persistent tool approvals are context-aware: approvals granted in modes like Default or Auto-Edit do not apply to Plan Mode. Approvals granted while in Plan Mode are treated as intentional choices for global trust and apply to all modes.
- User-configured plans directory paths are restricted to the project root so a project's workspace cannot be used to escape and overwrite sensitive files elsewhere.
- Built-in research subagents (`codebase_investigator`, `cli_help`) are enabled by default in Plan Mode; custom subagents need a policy rule. Tell Gemini CLI it can use these tools in your prompt, for example: "You can check ongoing changes in git."
- When hooks are triggered by tool executions, they do not run when you manually toggle Plan Mode using the `/plan` command or the `Shift+Tab` keyboard shortcut. If you need hooks to execute on mode changes, ensure the transition is initiated by the agent (for example, by asking "start a plan for...").
- Gemini CLI's hooks, skills, and policy engine here are distinct from Claude Code (anthropic-claude-code-extend), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Corrected from the official docs: the plan-archiving example creates the script as `.gemini/hooks/archive-plan.sh` in the project but registers `~/.gemini/hooks/archive-plan.sh`; the registration uses `$GEMINI_PROJECT_DIR/.gemini/hooks/archive-plan.sh`, as in the hooks overview (https://geminicli.com/docs/hooks) and hooks best practices (https://geminicli.com/docs/hooks/best-practices). If you keep the script in your home directory instead, create it at `~/.gemini/hooks/archive-plan.sh`.
- Adapted from the official docs: the source joins `tool_input.plan_filename` to `$GEMINI_PLANS_DIR` unchanged, so a value containing `../` could point the upload at a file outside the plans directory; the example applies `basename` first.
- Source: https://geminicli.com/docs/cli/plan-mode (v0.72.1, retrieved 2026-12-07)
- See also: Subagents (https://geminicli.com/docs/core/subagents)

## Related

- [Plan Mode](./plan-mode.md)
- [Model routing](./model-routing.md)
