---
source: https://antigravity.google/docs/commands/grill-me
---

# /grill-me

Have the agent interview you about a task before it starts work: one question at a time, with a recommended answer each, exploring the codebase instead of asking what the code can answer.

## Signature / Usage

```prompt
/grill-me Add per-user rate limiting to the bookmarks API
```

Combine with `/plan` to get a reviewable implementation plan:

```prompt
/plan /grill-me Add per-user rate limiting to the bookmarks API
```

## Notes

- Available on: Antigravity App, Antigravity CLI, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- The interview changes only how requirements are gathered; tool permissions still apply (you may be asked to approve commands the agent runs while exploring).
- App: each question shows in a card above the message box with the recommended answer first. Select an answer or type one in **Other (write your answer)** and click **Submit**; **Skip** skips; the close button (**X**) cancels the questionnaire and stops the agent. The message box stays available so you can queue a follow-up. Before 2.26.0 each question replaces the message box and **Cancel** is a button at the bottom of the card.
- CLI: numbered list with the recommended answer first (marked **(Recommended)**). Press ↑/↓ then Enter, or press the answer's number; select **Write-in…** to type your own then Enter; Esc skips. With no task the agent usually asks what you want to work on.
- Flow: explore code, one question at a time, each answer shapes the next, ends when no open questions remain and the agent continues with your answers. With `/plan` the agent writes an implementation plan and waits for approval before changing code regardless of artifact review policy (App: click **Proceed**).
- Useful for underspecified features, design trade-offs, risky refactors, and testing your own design.
- Source: https://antigravity.google/docs/commands/grill-me (retrieved 2026-12-07)

## Related

- [command-goal.md](./command-goal.md)
- [modes.md](./modes.md)
