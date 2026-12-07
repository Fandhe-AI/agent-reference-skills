---
source: https://geminicli.com/docs/tools/planning
---

# Planning tools (`enter_plan_mode`, `exit_plan_mode`)

Planning tools let Gemini CLI switch into a safe, read-only "Plan Mode" for researching and planning complex changes, and signal the finalization of a plan to the user.

## Signature / Usage

Plan files must be located within the project's temporary plans directory (for example, `~/.gemini/tmp/<project>/plans/`). Snippet taken from https://geminicli.com/docs/cli/plan-mode (the `/plan` command switches to Plan Mode and immediately submits the optional goal to the model; asking to "start a plan for..." makes the agent call `enter_plan_mode`):

```text
/plan implement authentication
```

## Options / Props

### `enter_plan_mode` (EnterPlanMode)

Switches the CLI to Plan Mode. Typically called by the agent when you ask it to "start a plan" using natural language. In this mode, the agent is restricted to read-only tools. Display name: Enter Plan Mode. File: `enter-plan-mode.ts`. Confirmation: Yes, the user is prompted to confirm entering Plan Mode.

| Parameter | Type | Description |
| --- | --- | --- |
| `reason` | string, optional | A short reason explaining why the agent is entering plan mode (for example, "Starting a complex feature implementation"). |

Behavior: switches the CLI's approval mode to `PLAN` and notifies the user. Output (`llmContent`): a message indicating the switch, for example, `Switching to Plan mode.`

### `exit_plan_mode` (ExitPlanMode)

Signals that the planning phase is complete. Presents the finalized plan to the user and requests formal approval to start the implementation. The agent MUST reach an informal agreement with the user in the chat regarding the proposed strategy BEFORE calling this tool. Display name: Exit Plan Mode. File: `exit-plan-mode.ts`. Confirmation: Yes.

| Parameter | Type | Description |
| --- | --- | --- |
| `plan_path` | string, required | The path to the finalized Markdown plan file. This file MUST be located within the project's temporary plans directory (for example, `~/.gemini/tmp/<project>/plans/`). |

Behavior: validates that the `plan_path` is within the allowed directory and that the file exists and has content; presents the plan to the user for formal review. If approved: switches the CLI's approval mode to the user's chosen approval mode (`DEFAULT` or `AUTO_EDIT`) and marks the plan as approved for implementation. If rejected: stays in Plan Mode and returns user feedback to the model to refine the plan.

Output (`llmContent`): on approval, a message indicating the plan was approved and the new approval mode; on rejection, a message containing the user's feedback.

## Notes

- `enter_plan_mode` is not available when the CLI is in YOLO mode.
- The confirmation and approval flow above is for interactive sessions. In non-interactive execution (headless scripts or CI/CD pipelines), the policy engine approves `enter_plan_mode` and `exit_plan_mode` without prompting for confirmation, and exiting Plan Mode switches to YOLO mode instead of Default mode, so the implementation steps run without tool approval prompts (Plan Mode page, "Non-interactive execution"; see [plan-mode.md](../mcp-models-agents/plan-mode.md)).
- Gemini CLI Plan Mode is distinct from Plan modes of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source inconsistency: this page gives the plans directory as `~/.gemini/tmp/<project>/plans/`, while the Plan Mode page (https://geminicli.com/docs/cli/plan-mode) gives the default as `~/.gemini/tmp/<project>/<session-id>/plans/` and allows a custom `general.plan.directory` inside the project root.
- Source: https://geminicli.com/docs/tools/planning (v0.72.1, retrieved 2026-12-07)
- Source: https://geminicli.com/docs/cli/plan-mode (v0.72.1, retrieved 2026-12-07)

## Related

- [tools-reference.md](./tools-reference.md)
- [slash-commands-general.md](./slash-commands-general.md)
- [policy-priority-and-modes.md](./policy-priority-and-modes.md)
