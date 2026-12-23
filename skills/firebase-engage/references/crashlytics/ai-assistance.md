---
source: https://firebase.google.com/docs/crashlytics/ai-assistance
---

# AI assistance for Crashlytics

Two options: AI insights in the Firebase console, or MCP tools in an AI development tool.

## Signature / Usage

Connect an MCP-capable tool, here Claude Code. Snippet taken from https://firebase.google.com/docs/crashlytics/ai-assistance-mcp

```bash
claude mcp add firebase -- npx -y firebase-tools@latest mcp
```

## Options / Props

| | Console (Gemini in Firebase) | MCP |
| --- | --- | --- |
| Interface | Insights on the event page and chat | Conversation in your own AI tool |
| Access to your code | No | Yes, through the AI tool |
| Issue management | No | Change state, add and delete notes |
| Events | Crashes and ANRs; not non-fatal events | Issues, events, and reports |

| Console insight | Content |
| --- | --- |
| Summary/Cause | What happened and why |
| Debugging options | Ways to reproduce or narrow down the error |
| Actionable next steps | Possible fixes |
| Best practices | How to avoid the problem in future |

## Notes

- Console: enable Gemini in Firebase (Owner or Editor), then select a crash in the Crashlytics dashboard. Project viewers can use the insights but cannot enable the feature. It is available at no cost.
- Generated output can be plausible but wrong. Validate it, and do not run untested code in production.
- The official overview and dashboard pages are merged here.
- Source: https://firebase.google.com/docs/crashlytics/ai-assistance-in-dashboard (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/crashlytics/ai-assistance (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [AI assistance via MCP](./ai-assistance-mcp.md)
- [Troubleshooting](./troubleshooting.md)
