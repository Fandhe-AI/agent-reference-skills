---
source: https://github.com/google-gemini/gemini-cli/blob/v0.72.1/CONTRIBUTING.md
---

# Development (npm scripts)

Commands for building, running, testing, linting, and debugging Gemini CLI from source.

## Signature / Usage

### Clone, install, and build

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

```bash
npm run build:all
```

### Run from source

```bash
npm run start
```

```bash
npm run start:prod
```

```bash
# Link the local cli package to your global node_modules
npm link packages/cli

# Now you can run your local version using the `gemini` command
gemini
```

### Unit and integration tests

```bash
npm run test
```

```bash
npm run bundle
```

```bash
npm run test:e2e
```

```bash
npm run test:e2e list_directory write_file
```

```bash
npm run test:e2e -- --test-name-pattern "reads a file"
```

```bash
npm run test:integration:all
```

```bash
npm run test:integration:sandbox:none
```

```bash
npm run test:integration:sandbox:docker
```

```bash
npm run test:integration:sandbox:podman
```

```bash
REGENERATE_MODEL_GOLDENS="true" npm run test:e2e
```

```bash
npm run deflake -- --runs=5 --command="npm run test:e2e -- -- --test-name-pattern '<your-new-test-name>'"
```

```bash
npm run test:memory
```

```bash
npm run test:perf
```

### Lint, format, and preflight

```bash
npm run preflight
```

```bash
npm run format
```

```bash
npm run lint
```

```bash
npm run lint:fix
```

### Behavioral evals

```bash
npm run eval:inventory
```

```bash
npm run eval:validate
```

```bash
npm run eval:report
```

### Debug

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
npx react-devtools@6
```

### Manual publish of a local build

> **Warning**: `npm publish --workspaces` publishes packages to a registry. Run it only if you intend to cut a local build and your npm registry target is correct.

```bash
npm run clean
npm install
npm run auth
npm run prerelease:dev
npm publish --workspaces
```

## Notes

- Development requires Node.js `~20.19.0` and Git; production runs on Node.js `>=20`.
- `REGENERATE_MODEL_GOLDENS` rewrites golden files; review them for personal or system information before committing.
- Integration tests are not part of `npm run test`; run `npm run bundle` first.
- Source: https://github.com/google-gemini/gemini-cli/blob/v0.72.1/CONTRIBUTING.md (v0.72.1); https://geminicli.com/docs/integration-tests/ (v0.72.1); https://geminicli.com/docs/behavioral-evals/ (v0.72.1); https://geminicli.com/docs/get-started/installation/ (v0.72.1)

## Related

- [install.md](./install.md)
- [telemetry-enterprise.md](./telemetry-enterprise.md)
