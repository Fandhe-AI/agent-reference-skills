# Test stories (/test-stories)

The `/test-stories` skill tells the agent how to run your story tests, with accessibility checks, and what the result means.

## Signature / Usage

```sh
npx storybook tools test run [files...]   # every story, or these story files
npx storybook tools test run --changed    # the stories your changes affect
```

## Notes

- The AGENTS.md section names the test command itself (step 3), so the agent can run the tests without opening the skill. When it runs them and what it does about a failure is up to the agent and its tool; the skill gives the same commands when called by name.
- `--changed` tests the stories the uncommitted changes affect; story files test those files; neither tests every story. The output lists passing and failing stories with each failure's error.
- Accessibility (with the accessibility addon): the agent fixes only the accessibility issues its change caused and reports the rest. For visual issues such as low color contrast it asks before changing your design. It never changes your accessibility test level to make a test pass.
- Requirements: the Vitest addon (needs the Vite builder). Without it in the main config, the AGENTS.md section has no test step. Install the accessibility addon for accessibility checks.
- MCP equivalent: `test-run` ([mcp-server](./mcp-server.md)).
- Source: https://storybook.js.org/docs/ai/skills/test-stories (Storybook v11.0.3, retrieved 2026-12-10).

## Related

- [The AGENTS.md section](./agents-md.md)
- [Write stories skill](./skill-write-stories.md)
- [UI review skill](./skill-ui-review.md)
