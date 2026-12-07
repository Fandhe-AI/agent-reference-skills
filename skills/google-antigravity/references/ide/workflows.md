---
source: https://antigravity.google/docs/ide/workflows
---

# Workflows

Workflows define a series of steps to guide the agent through a repetitive set of tasks, such as deploying a service or responding to PR comments. Available on: Antigravity IDE. Workflows are deprecated; see Notes.

## Signature / Usage

Workflows are saved as Markdown files. Once saved, invoke a workflow in the agent using a slash command with this format:

```text
/workflow-name
```

To create a workflow:

1. Open the **Customizations** panel using the **…** menu at the top of the editor's Agent panel.
2. Navigate to the **Workflows** panel.
3. Click **\+ Global** to create a new global workflow that you can access across all your workspaces, or click **\+ Workspace** to create a workflow specific to your current workspace.

You can also call other workflows from within a workflow. For example, `/workflow-1` can include instructions such as "Call `/workflow-2`" and "Call `/workflow-3`". Upon invocation, the agent sequentially processes each step defined in the workflow, performing actions or generating responses as specified.

Workflows contain a title, a description, and a series of steps with specific instructions for the agent to follow. Workflow files are limited to 12,000 characters each.

### Agent-generated workflows

You can also ask the agent to generate workflows for you. This works particularly well after you manually work with the agent through a series of steps, because it can use the conversation history to create the workflow.

## Notes

- Workflows are deprecated, and a new workflows system is on the way. Your current workflows keep working for now. To move them to Agent skills, follow the manual steps in the Workflows to skills migration guide (https://antigravity.google/docs/migration/workflows-to-skills#manual-migration-guide). The `/migrate-workflows` command, which automates the migration, is available only in the Antigravity App 2.12.0 and later.
- While rules provide models with persistent, reusable context at the prompt level, workflows provide a structured sequence of steps or prompts at the trajectory level, guiding the model through a series of interconnected tasks or actions.
- Antigravity workflows are distinct from Claude Code slash commands / Agent Skills (anthropic-claude-code-extend skill), OpenAI Codex skills (openai-codex skill), and OpenCode commands (opencode-usage skill).
- Source: https://antigravity.google/docs/ide/workflows (retrieved 2026-12-07)

## Related

- [agent-side-panel](./agent-side-panel.md)
