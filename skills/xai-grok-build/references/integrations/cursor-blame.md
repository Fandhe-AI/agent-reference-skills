---
source: https://docs.grok.com/build/agents-window/integrations/cursor-blame
---

# Grok Build Blame

Extends git blame with AI attribution (Tab, Agent with model attribution, Human), available on the Enterprise plan.

## Signature / Usage

Command Palette shortcut keys (search "Grok Build Blame: Toggle editor decorations" or "Grok Build Blame: Open File Blame"):

```text
Cmd+Shift+P
Ctrl+Shift+P
```

## Notes

- Disabled at the team level by default; a team admin enables it in Team settings (https://grok.com/dashboard/workspace-settings?section=blame-and-attribution).
- Line annotations show author, subject, and relative time as ghost text; hover for conversation summary and commit statistics; the commit view shows contribution percentages for Composer, each Agent model, and human edits.
- File blame view: right-click and select Grok Build Blame > Toggle file blame.
- Privacy: attribution data is cached locally; conversation summaries are fetched on demand.
- Requirements: Enterprise plan; a git repository with Grok Build-tracked changes.
- The file and page name keep "cursor-blame" in the source URL; the source states no relationship to Cursor.
- Source: https://docs.grok.com/build/agents-window/integrations/cursor-blame (retrieved 2026-12-07)

## Related

- [GitHub](./github.md)
