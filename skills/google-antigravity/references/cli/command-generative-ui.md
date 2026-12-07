---
source: https://antigravity.google/docs/commands/generative-ui
---

# /generative_ui

Have the agent show an answer as an interactive widget (diagram, chart, step-by-step explainer) built as an HTML artifact that opens in the side panel; compact widgets can also appear inline.

## Signature / Usage

```prompt
/generative_ui Show a simple left-to-right diagram of a request going from the client through requireApiKey and the bookmarks router to the database, with a toggle for a valid or invalid API key. Use icons, short labels, and no code.
```

Inline widget:

```prompt
/generative_ui Show which status code each bookmarks route returns as an inline widget
```

Standalone artifact:

```prompt
/generative_ui Build a multi-tab dashboard of bookmark activity with sample data as a standalone artifact
```

```prompt
/generative_ui Visualize the users and bookmarks tables and how they relate
```

```prompt
/generative_ui Chart how many bookmarks each user has saved, using sample data, as an inline widget
```

```prompt
/generative_ui Build a clickable prototype of a bookmark manager screen as a standalone artifact
```

## Options / Props

| Placement | Where it appears | Best for |
| --- | --- | --- |
| Standalone artifact (default) | In the side panel, up to the panel’s full height | Dashboards, simulations, and app prototypes |
| Inline widget | In the agent’s response, up to 500 pixels tall | Small diagrams, plots, and explainers |

## Notes

- Available on: Antigravity App only. The Antigravity CLI doesn't include `/generative_ui` and can't display widgets.
- Each widget is a single HTML file with its own styles and JavaScript, saved as an artifact of the conversation (inline widgets too); open it from its artifact card, or list artifacts under **Artifacts** in the **Overview** panel. **More actions** > **Export Artifact** saves the HTML; the export doesn't include the App's theme colors. Widgets use the App theme colors. It runs a built-in skill, so the agent can use generative UI without the command; you can also type `/` and select **generative\_ui**.
- Limits: interactive controls run inside the widget and don't message the agent; inline widgets grow to fit up to 500 pixels then scroll; sandboxed in an isolated frame (no access to your files or the rest of the App, can't embed other web pages); no external scripts apart from the Tailwind CSS script (charts and diagrams use HTML, SVG, or canvas); content is a point-in-time snapshot, so ask the agent to update the widget after code or data changes.
- Say "inline widget" or "standalone artifact" in the request to choose placement.
- Source: https://antigravity.google/docs/commands/generative-ui (retrieved 2026-12-07)

## Related

- [command-mcp-app-development.md](./command-mcp-app-development.md)
- [artifacts-review.md](./artifacts-review.md)
