# Set up Storybook with an agent (/storybook-setup)

The setup skill lets an agent add Storybook to a project, configure it to render your components, and write the first stories.

## Signature / Usage

Copy this prompt into your agent's chat:

```shell
Set up Storybook for me with npm create storybook@latest (or pnpm --allow-build=esbuild create storybook@latest if this project uses pnpm, or yarn create storybook@latest if it uses yarn) and follow its instructions precisely
```

The agent runs `storybook init` (which installs the skills), then follows the instructions from the `/storybook-setup` skill. If Storybook is already installed, ask the agent to "Use the /storybook-setup skill". The CLI form prints the same project-aware prompt to stdout:

```shell
storybook skills setup > storybook-setup.md
```

## Notes

- Available only for projects with the Vite builder and the React (`react-vite`, `nextjs-vite`, `tanstack-react`), Vue 3 (`vue3-vite`), or Angular (`angular-vite`) renderer. For other frameworks, install Storybook yourself. If the project uses a Storybook version older than 11, the agent asks before upgrading.
- What the agent does: studies the app (entry file, providers, global CSS, data fetching, portals); configures the preview (providers as decorators, global styles); adds portal roots; mocks only what stories need (MSW only if a story makes network requests, MockDate only if a story depends on the current date); wires the theme (Themes addon when the app switches themes via class/data attribute on `<html>` or a provider theme object in React; maps background variables to the backgrounds toolbar); writes up to 10 story files, simple to pages, adding to an existing story file rather than writing a second; adds play functions only where they prove something; runs Vitest on all new stories and the type checker; removes debug code and the example stories from `storybook init`.
- The agent only adds to your existing stories, components, and configuration; it doesn't delete or rewrite them.
- Check the result: each story file is tagged `ai-generated` (the agent wrote it) or `needs-work` (the agent couldn't make the stories pass). A `CssCheck` story's play function checks a computed style to prove the preview loads your styles. Run Storybook, review the main and preview config, and remove `ai-generated` from each file after review.
- `storybook skills setup` is experimental; run it from the directory where you start Storybook so the running Storybook can complete the "Set up with AI" checklist item.
- Migration (v10 → v11): was `ai/setup` ("Agentic setup", experimental, React + Vite only, prompt `Set up Storybook for me with npm create storybook@latest and follow its instructions precisely`, stories tagged `ai-generated`). In v11 it is `ai/skills/setup`: the `/storybook-setup` skill, extended to Vue 3 and Angular (Vite), with a `needs-work` tag, theme wiring, and the `storybook skills setup` command.
- Source: https://storybook.js.org/docs/ai/skills/setup and https://storybook.js.org/docs/api/cli-options (Storybook v11.0.3, retrieved 2026-12-10).

## Related

- [Connect your agent](./connect.md)
- [The AGENTS.md section](./agents-md.md)
- [Best practices](./best-practices.md)
