---
source: https://antigravity.google/docs/artifacts
---

# Artifacts

An artifact is a structured deliverable created by the agent to accomplish its task and communicate its progress and thinking to you. Artifacts include rich Markdown plans (implementation plans), code diffs, architecture diagrams, images, and browser recordings.

## Signature / Usage

Interactive HTML widgets that the agent builds can be opened in the side panel, for example with:

```text
/generative_ui
```

Artifacts are primarily generated during the agent's Planning mode and are accessible across the Antigravity App, Antigravity Mobile, and Antigravity CLI.

## Notes

- Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web, IDE extensions (VS Code, Visual Studio, Eclipse), Antigravity IDE.
- As agents become more autonomous and execute complex tasks over longer periods, artifacts enable asynchronous collaboration. You don't need to carefully monitor every individual tool call or step synchronously; instead, you review high-level deliverables at key milestones.

### Reviewing artifacts across surfaces

- Antigravity App: the desktop app features a visual sidebar and review pane optimized for displaying, organizing, and managing rich artifacts. You can inspect interactive plans, review visual code diffs, read PDFs in the built-in viewer, and play back audio, video, and browser recordings (up to 200 MB per streamed file) directly in the side panel. On rendered Markdown artifacts, **Export as PDF** is in the artifact header's overflow menu, and **Refresh** in the header reloads the latest contents after external edits. You can open interactive widgets that the agent builds, for example with `/generative_ui`, and use them in the side panel.
- Antigravity Mobile (Android, iOS, iPadOS): renders Markdown plans, code, LaTeX math, carousels, interactive HTML embeds, inline PDFs, inline video, zoomable images, and **Review Changes** unified diffs natively, with export via native **Save** or **Share**. Unfolded Android foldables, Android tablets, unfolded iPhone Duo, and iPad show artifacts and diffs in a persistent right-hand inspector. You can add inline **Comments** on Markdown artifacts or tap **Quote** on agent responses; for inline diff line comments, open the synced conversation in the desktop App.
- Antigravity CLI: you manage artifacts using a fast, keyboard-driven review panel. When the agent generates or modifies files that require your approval, a notification appears in your terminal status bar.

### Interactive steering and feedback

Depending on your configuration, the agent pauses at intermediate milestones and requests review on its plans or code edits before executing them:

- Steering the agent: if an artifact (such as an implementation plan) doesn't align with your goal, you can provide inline text feedback to steer the agent's thinking in the proper direction before it modifies any local files.
- Granular control: this approval loop ensures that you remain in the driver's seat, allowing the agent to operate with high autonomy while maintaining strict human-in-the-loop validation.

- Source: https://antigravity.google/docs/artifacts (retrieved 2026-12-26)

## Related

- [artifact-review.md](./artifact-review.md)
- [implementation-plan.md](./implementation-plan.md)
- [walkthrough.md](./walkthrough.md)
- [side-panel.md](./side-panel.md)
- Antigravity docs (plain text, other scopes): /generative_ui command (https://antigravity.google/docs/commands/generative-ui)
