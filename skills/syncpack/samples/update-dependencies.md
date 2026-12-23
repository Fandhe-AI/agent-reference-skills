# Update Dependencies

Fetch newer versions from your configured registries (npm, private or scoped) and apply them across the monorepo.

```bash
# Check what updates are available without modifying files
syncpack update --check

# Apply only patch-level updates for devDependencies
syncpack update --dependency-types dev --target patch

# Apply minor updates for a specific package
syncpack update --dependencies react --target minor

# Interactively approve each update
syncpack update --interactive

# Check for updates in a specific scope
syncpack update --check --dependencies '@aws-sdk/**'

# Update only the pnpm default catalog in pnpm-workspace.yaml
syncpack update --dependency-types pnpmCatalog

# After updating, refresh lockfiles
pnpm install
```

## Notes

- `--check` exits with code 1 when outdated dependencies are found, suitable for CI
- `--target patch` updates only within the current minor (1.2.x); `--target minor` updates within the major (1.x.x); `--target latest` accepts any update
- `--interactive` allows keyboard selection of which updates to apply
- Use `updateGroups` in `.syncpackrc` for per-dependency update policies
- `pnpmCatalog` targets the default catalog; a named catalog is `'pnpmCatalog:<name>'` (e.g. `'pnpmCatalog:react18'`)
- `yarnCatalog` and `'yarnCatalog:<name>'` target Yarn catalog entries in the root `.yarnrc.yml` (syncpack 15.6.0)
- A scoped override is offered updates only when `--dependencies` or an update group matches its key, such as `'**>zoo'`
