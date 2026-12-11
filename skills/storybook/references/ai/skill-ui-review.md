# UI review (/ui-review)

The `/ui-review` skill lets an agent show the UI it changed in one place: an agentic review, a summary of its work plus the stories the change affects, grouped from the changed component up to the pages that use it.

## Signature / Usage

The agent publishes the review with the `review create` tool (MCP: `review-create`), which returns the review-page URL. It needs a running dev server (with skills the agent starts it if needed). The CLI form:

```shell
storybook tools review create
```

The line the AGENTS.md section tells the agent to end its reply with after a visible UI change:

```text
Use the /ui-review skill to see the changed components in Storybook
```

## Notes

- Requirements: Storybook 11; an agent connected with skills or the MCP server; a running dev server. The agent uses the dev server already running for the project, never starts a second one, starts it with the project's Storybook script (such as `npm run storybook`) if none runs, and leaves it running.
- When it runs: when you ask (for example by accepting the closing line, or "Show me the Button in all its states", which creates a review of those stories without changing files). It skips the review when nothing visible changed (tests, types) and says so.
- How it builds a review: finds the affected stories and puts them into two to five groups. Every story the agent created is included. A review is a curated selection, not a complete list; the agent writes the summary and chooses the groups, so check them like other agent work.
- Opening a review: click the link at the end of the agent's reply or the review widget in the sidebar. When a review is available, the widget takes the place of change detection in the sidebar (the change detection filters still work).
- The summary page shows the agent's description and each group with a title and why it is relevant. Click a thumbnail for the detail view (inspect, run tests if configured); next/previous buttons in the top-right move through the stories; "Back to review" returns to the summary; the Storybook logo (top-left) returns to Storybook.
- A banner says the review may be out of date when files change after creation; copy its prompt to ask for a new one.
- Migration (v10 → v11): was `ai/agentic-review` ("Agentic review", experimental). v10 required Storybook 10.5+ with the `experimentalReview` feature flag (`features: { experimentalReview: true }`, enabled automatically when a Storybook ADE plugin was used) and the MCP development toolset's `review-create`. The v11 page documents no feature flag: the requirement is Storybook 11 and skills or the MCP server. Whether `experimentalReview` is still read in v11 is not confirmed by the v11 docs.
- Source: https://storybook.js.org/docs/ai/skills/ui-review (Storybook v11.0.3, retrieved 2026-12-10).

## Related

- [The AGENTS.md section](./agents-md.md)
- [MCP server](./mcp-server.md)
- [Test stories skill](./skill-test-stories.md)
