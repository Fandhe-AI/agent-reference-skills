---
source: https://geminicli.com/docs/contributing
---

# Development setup and workflow

Prerequisites, build, run, test, lint, debug (VS Code, React DevTools) and manual publish for a Gemini CLI source checkout.

## Signature / Usage

Clone, install and build:

```bash
git clone https://github.com/google-gemini/gemini-cli.git # Or your fork's URL
cd gemini-cli
```

```bash
npm install
```

```bash
npm run build
```

Build the CLI and the sandbox container:

```bash
npm run build:all
```

Run from source:

```bash
npm start
```

Tests:

```bash
npm run test
```

```bash
npm run test:e2e
```

Preflight, formatting and linting:

```bash
npm run preflight
```

Adapted (not in the official docs): the outer double quotes of the `echo` were closed early by the inner `"npm build failed. Commit aborted."`; the hook body is now wrapped in single quotes and starts with a `#!/bin/sh` line so the hook is an explicit shell script.

```bash
echo '#!/bin/sh
# Run npm build and check for errors
if ! npm run preflight; then
  echo "npm build failed. Commit aborted."
  exit 1
fi
' > .git/hooks/pre-commit && chmod +x .git/hooks/pre-commit
```

```bash
npm run format
```

```bash
npm run lint
```

Debugging:

```bash
npm run debug
```

```bash
DEBUG=1 gemini
```

```bash
DEV=true npm start
```

```bash
npm install -g react-devtools@6
react-devtools
```

```bash
npx react-devtools@6
```

Manual publish:

```
npm run clean
npm install
npm run auth
npm run prerelease:dev
npm publish --workspaces
```

## Options / Props

| Prerequisite | Requirement |
| --- | --- |
| Node.js (development) | Node.js `~20.19.0`, required due to an upstream development dependency issue; a tool like nvm can manage versions. |
| Node.js (production) | Any version of Node.js `>=20`. |
| Git | Required. |

## Notes

- `npm run build` compiles TypeScript to JavaScript, bundles assets and prepares the packages; see `scripts/build.js` and the `package.json` scripts for details. To skip building the sandbox container use `npm run build` instead of `npm run build:all`.
- Sandboxing is highly recommended and requires, at a minimum, setting `GEMINI_SANDBOX=true` in your `~/.env` and an available sandboxing provider (for example `macOS Seatbelt`, `docker`, or `podman`).
- To run the source build outside the gemini-cli folder, use `npm link path/to/gemini-cli/packages/cli` or `alias gemini="node path/to/gemini-cli/packages/cli"`.
- Unit tests (`npm run test`) run tests in `packages/core` and `packages/cli`. Integration tests are not part of the default `npm run test`; see the Integration Tests documentation (https://geminicli.com/docs/integration-tests).
- `npm run preflight` runs ESLint, Prettier, all tests and other checks defined in the project's `package.json`. The pre-commit hook above is the source's ProTip: create it after cloning so commits are always clean. `npm run format` uses Prettier.
- Coding conventions: follow the existing style, patterns and conventions; consult `GEMINI.md` (https://github.com/google-gemini/gemini-cli/blob/main/GEMINI.md) for AI-assisted development instructions (React, comments, Git usage); pay attention to import paths because ESLint restricts relative imports between packages.
- VS Code: run the CLI to interactively debug with `F5`, or run `npm run debug`, which runs `node --inspect-brk dist/gemini.js` within `packages/cli` and pauses until a debugger attaches (open `chrome://inspect` in Chrome), then use the "Attach" launch configuration in `.vscode/launch.json`; the "Launch Program" configuration launches the currently open file but `F5` is generally recommended. `DEBUG=1 gemini` hits a breakpoint inside the sandbox container. A `DEBUG=true` in a project's `.env` does not affect gemini-cli due to automatic exclusion; use `.gemini/.env` files for gemini-cli specific debug settings.
- React DevTools: start with `DEV=true npm start`, then run React DevTools version 6 (matches the CLI's `react-devtools-core`) globally or with npx; the running CLI then connects to React DevTools.
- Manual publish: an artifact for each commit is published to an internal registry; use the commands above only to cut a local build manually.
- Adapted from the official docs: the pre-commit hook example (CONTRIBUTING.md) nests double quotes inside a double-quoted `echo`; it is rewritten with single quotes and a `#!/bin/sh` line. Running it overwrites any existing `.git/hooks/pre-commit`.
- Source: https://geminicli.com/docs/contributing (v0.72.1, retrieved 2026-12-07)

## Related

- [Contribution guide: process and pull requests](./contributing-guide.md)
- [Sandboxing for development](./contributing-sandboxing.md)
- [Integration tests](./integration-tests.md)
- [Local tracing](./local-tracing.md)
