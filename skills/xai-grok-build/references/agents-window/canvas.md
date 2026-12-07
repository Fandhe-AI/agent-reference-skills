---
source: https://docs.grok.com/build/agents-window/agent/tools/canvas
---

# Canvases

Canvases let Grok Build create interactive artifacts that render next to the chat, as a standalone view laid out with sections, stats, and tables that you can reopen, edit, and iterate on.

## Signature / Usage

Snippet taken from https://docs.grok.com/build/agents-window/skills

```text
/canvas
```

## Options / Props

### Ways to open a canvas

| Way | Description |
| --- | --- |
| From Grok Build | When Grok Build creates a canvas, a card appears at the end of the response. Click it to open. |
| Command Palette | Run **Open Canvas** from the palette, listed under View. |
| Agents Window | Open a canvas tab directly from the new tab menu. |

### What a canvas skill typically includes

| Part | Description |
| --- | --- |
| Trigger description | So Grok Build knows when to reach for it, like "quarterly revenue report" or "dependency audit". |
| Layout instructions | Define the sections, stats, and tables the canvas should contain. |
| Data sources and queries | What Grok Build should run to populate the view, such as a SQL query, API call, or shell command. |
| Formatting rules | Units, date ranges, or sort order. |

## Notes

- Flow: Grok Build decides the task benefits from a visual view (or you ask), builds the canvas and inserts a reference in chat, you review, edit the source or ask for changes, and Grok Build saves it so you can reopen and rerun it with fresh data. Each canvas appears in the workspace's canvas list. Cloud agents can also build canvases.
- Sharing: use **Publish** from the canvas toolbar to publish or refresh a share, then copy the link; anyone on your team can open it in the browser read-only. The **Shared Canvases** page on the dashboard lists canvases you published yourself (not teammates'). Available on paid plans (Premium and higher, Teams, Enterprise, and legacy Pro, Pro+, and Ultra); free accounts cannot create shares; you need to be on a team; requires a privacy mode that allows data storage (Legacy Privacy Mode blocks it). Team admins can turn shared canvases off under **Shared Canvases** in team settings.
- Iterating: tell Grok Build what to change instead of editing by hand, ask it to rerun the query or show its work, revert and re-prompt for larger reworks, or manually edit the source for small tweaks.
- Packaging in skills: a short prompt can regenerate the canvas with fresh data and every teammate gets the same output shape.
- Distinct from Claude Code, OpenAI Codex, and OpenCode artifacts and canvases; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/agent/tools/canvas (retrieved 2026-12-07)
- See also: Skills (https://docs.grok.com/build/agents-window/skills)
- See also: Prompting (https://docs.grok.com/build/agents-window/agent/prompting)

## Related

- [Agents Window](./agents-window.md)
- [Design mode](./design-mode.md)
