---
source: https://antigravity.google/docs/artifact-review
---

# Artifact review

The artifact review policy controls how you interact with and approve the agent's plans before changes are made to your codebase in Planning mode.

## Signature / Usage

Set **Plan Review Policy** in **Settings** > **General**. With **Always Proceed**, the plan's card might not show a **Proceed** button; to approve the plan, reply in the message box, for example with:

```text
proceed
```

## Options / Props

| Mode | Description |
| --- | --- |
| Planning mode | The agent plans thoroughly before executing tasks. It organizes its work in task groups, produces structured implementation plans called artifacts, and thoroughly researches the codebase for optimal quality. |
| Fast mode | The agent executes tasks directly without a dedicated planning phase. Use this for simple, highly localized tasks that can be completed quickly, such as variable renaming, running a specific Bash command, or small refactors. |

| Plan Review Policy | Shown in Settings as | Behavior |
| --- | --- | --- |
| Request review (recommended) | **Always Ask** | The agent always halts and requests your explicit approval before proceeding with proposed changes. When the agent generates an implementation plan or code diff, it pauses execution and notifies you; you can review, add inline comments, verify the plan in your workspace, and approve it to let the agent proceed. |
| Always proceed | **Always Proceed** | Doesn't make the agent continue past a plan. When you ask for a plan with `/plan`, the agent always stops and waits for your approval, whatever your review policy is. |

## Notes

- Available on: Antigravity App, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- When starting a new agent conversation, you choose between Planning mode and Fast mode.
- To have the agent keep going after it writes a plan, say so in your prompt.
- Source: https://antigravity.google/docs/artifact-review (retrieved 2026-12-07)

## Related

- [implementation-plan.md](./implementation-plan.md)
- [plan.md](./plan.md)
- [artifacts.md](./artifacts.md)
- Antigravity docs (plain text, other scopes): Agent side panel (https://antigravity.google/docs/ide/agent-side-panel)
