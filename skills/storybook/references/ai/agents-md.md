# The AGENTS.md section

The Storybook section in `AGENTS.md` gives the agent one workflow for every UI change: reuse your components, write stories, know how to test them, and offer a review.

## Signature / Usage

The test step names this command (run from the package where Storybook is installed in a monorepo):

```sh
npx storybook tools test run [files...]   # every story, or these story files
npx storybook tools test run --changed    # the stories your changes affect
```

## Notes

- Storybook adds the section when it installs the skills (see [connect](./connect.md)). Steps:

  | Step | What the agent does |
  | --- | --- |
  | 1 | Looks up components to reuse, with props and usage examples, with `/component-docs` |
  | 2 | Writes stories for every component it creates or changes, with `/write-stories` |
  | 3 | Can test the stories with `npx storybook tools test run` |
  | 4 | Ends its reply with a line that tells you about `/ui-review`, after a change you can see |

- The agent opens the skills of steps 1 and 2 before it edits any file. Steps 3 and 4 need no skill: step 3 is the command itself; step 4 is the line "Use the /ui-review skill to see the changed components in Storybook". A review is created only when you ask.
- Applies to every change to how the UI looks (create, change, or delete a component, story, style, theme, or design token). `/component-docs` and `/ui-review` also run on their own when you ask about a component's props/API/usage or ask for a review.
- Without the section, an agent connected only through skills doesn't follow the steps automatically; it can still use a skill that fits or one you name (for example "Use the /write-stories skill to add stories for the user list"). An agent connected to the MCP server gets the same steps from the server.
- Example flow ("Build a login form"): list components and read props of `TextField` / `Button` (only documented props); write one story per reachable state with realistic data and play functions, mocking network with MSW if set up (else report which stories need a mock); test with the Vitest addon and accessibility checks if installed (when it runs is up to the agent and tool); end with the review offer.
- To change the steps, remove both markers around the section, then edit (for example create a review after every change). Storybook doesn't change a section without markers on upgrade. A step skips itself when the project can't do it: the test step is left out when the main config doesn't list the Vitest addon.
- Requirements: Storybook 11 and a supported framework. Optional: Vitest addon (needs the Vite builder) for story tests; accessibility addon for accessibility checks. Without an addon the agent skips the step that needs it.
- Tips: in monorepos the agent runs Storybook commands from the package where Storybook is installed (such as `packages/ui`); sandboxed agents need permission to run Storybook commands and start the dev server.
- Source: https://storybook.js.org/docs/ai/agents-md (Storybook v11.0.3, retrieved 2026-12-10).

## Related

- [Connect your agent](./connect.md)
- [Component docs skill](./skill-component-docs.md)
- [Write stories skill](./skill-write-stories.md)
- [Test stories skill](./skill-test-stories.md)
- [UI review skill](./skill-ui-review.md)
