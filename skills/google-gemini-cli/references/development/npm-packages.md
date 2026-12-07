---
source: https://geminicli.com/docs/npm
---

# Package overview

The monorepo contains `@google/gemini-cli` (bundled UI package) and `@google/gemini-cli-core` (unbundled core logic), managed as NPM workspaces.

## Signature / Usage

Root `package.json` workspaces:

```json
{
  "workspaces": ["packages/*"]
}
```

Run a script in one package from the root:

```text
npm run build --workspace @google/gemini-cli
```

## Options / Props

| Package | Bundled | Description |
| --- | --- | --- |
| `@google/gemini-cli` | Yes, into a single executable including `@google/gemini-cli-core` | User interface, command parsing and all other user-facing functionality. Used the same way via `npm install -g @google/gemini-cli` or `npx @google/gemini-cli`. |
| `@google/gemini-cli-core` | No | Core logic for interacting with the Gemini API: API requests, authentication, local cache. Published as a standard Node.js package with its own dependencies; transpiled js in `dist` is included. |

## Notes

- Workspace benefits: `npm install` at the root installs and links all packages; packages in the workspace are symlinked so changes are immediately available to dependents; scripts run from the root with `--workspace`.
- Source inconsistency: this page says `@google/gemini-cli` is published as a single executable bundle that includes `@google/gemini-cli-core`, while the release process page (https://geminicli.com/docs/releases) says npm publishes "standard, un-bundled Node.js packages" (with `packages/cli/dist` depending on `@google/gemini-cli-core`) and only the GitHub release carries the bundled `gemini.js`. Both statements are kept as written.
- Source: https://geminicli.com/docs/npm (v0.72.1, retrieved 2026-12-07)

## Related

- [Release channels and cadence](./release-channels.md)
- [Release process internals](./release-process-internals.md)
