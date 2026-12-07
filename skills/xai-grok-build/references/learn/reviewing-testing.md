---
source: https://docs.grok.com/build/agents-window/learn/reviewing-testing
---

# Reviewing and testing code

Self-review, preparing for peer review with clean commits, Agent Review, Bugbot, verifiable goals, agent-written tests, Cloud Agents, and faster feedback loops.

## Signature / Usage

Give the agent the full branch diff by tagging:

```text
@Branch
```

Reusable skill for reworking commit history:

```text
/rework-commits
```

## Notes

- Watch the diff as the agent works; click Stop or press `Cmd Shift Backspace` / `Ctrl Shift Backspace` to cancel and redirect.
- Peer review: ask the agent to rework a large change into small, semantic commits (reset to `main`, plan a sequence, validate the final diff matches the original). The source says to turn that prompt into a skill so a team can run `/rework-commits`.
- Agent Review: after a task click Review then Find Issues; for all local changes use the Source Control tab.
- Bugbot reviews pull requests on push and can propose fixes with autofix.
- Verifiable goals: tests, type checking, linting. Passing tests do not guarantee correctness.
- Cloud agents run in remote sandboxes: describe the task, the agent clones the repo and creates a branch, opens a PR, notifies via Slack, email, or the web interface.
- Faster tests, smaller dependency trees, and quicker CI compound when many agents run them.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; skills here are Grok Build skills.
- Source: https://docs.grok.com/build/agents-window/learn/reviewing-testing (retrieved 2026-12-07)

## Related

- [Customizing agents](./customizing-agents.md)
- [Reviewing code guide](../guides/code-review.md)
