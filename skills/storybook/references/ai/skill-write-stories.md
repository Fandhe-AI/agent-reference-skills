# Write stories (/write-stories)

The `/write-stories` skill gives the agent the rules for your project's stories: which states get a story and how to write imports, play functions, and mocks.

## Signature / Usage

Ask for it by name, or let step 2 of the AGENTS.md section invoke it (print its instructions with `storybook skills write-stories`):

```text
Use the /write-stories skill to add stories for the user list
```

## Notes

- Step 2 of the AGENTS.md section: used for every component the agent creates or changes.
- What it writes: one story per reachable state (variants, loading, empty, error, disabled) with realistic props; a play function for interactive components; module mocks for other dependencies.
- Network: a story never calls a real service. With MSW set up for Storybook, the agent mocks network requests; without it, no dependency is added, the agent writes the stories that send no request, and says which stories would need a mock. A component that fetches when it renders gets no story until MSW is set up, also not for its loading state.
- It follows the project's conventions and story format (CSF) and doesn't rewrite existing stories to match its own rules.
- Requirements: Storybook 11 and a supported framework.
- Source: https://storybook.js.org/docs/ai/skills/write-stories and https://storybook.js.org/docs/api/cli-options (Storybook v11.0.3, retrieved 2026-12-10).

## Related

- [Component docs skill](./skill-component-docs.md)
- [Test stories skill](./skill-test-stories.md)
- [The AGENTS.md section](./agents-md.md)
- [Best practices](./best-practices.md)
