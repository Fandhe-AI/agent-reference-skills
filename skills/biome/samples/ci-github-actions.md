# CI with GitHub Actions

Run Biome in read-only CI mode using the official GitHub Action.

Adapted (not in the official docs): third-party actions are pinned to commit SHAs (tag in a trailing comment) instead of the mutable tags in the official example.

```yaml
name: Code quality
on:
  push:
  pull_request:

jobs:
  quality:
    runs-on: ubuntu-latest
    permissions:
      contents: read
    steps:
      - name: Checkout
        uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5
        with:
          persist-credentials: false
      - name: Setup Biome
        uses: biomejs/setup-biome@77af1e9ce0cc32955e83b0c3e30c28ae3b81cab7 # v2
      - name: Run Biome
        run: biome ci .
```

To check only changed files (needs `vcs.defaultBranch`; fetch the full history so the default branch exists):

Adapted (not in the official docs): third-party actions are pinned to commit SHAs (tag in a trailing comment) instead of the mutable tags in the official example.

```yaml
      - uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5
        with:
          fetch-depth: 0
          persist-credentials: false
      - uses: biomejs/setup-biome@77af1e9ce0cc32955e83b0c3e30c28ae3b81cab7 # v2
      - run: biome ci --changed .
```

For projects that require Node.js dependencies:

Adapted (not in the official docs): third-party actions are pinned to commit SHAs (tag in a trailing comment) instead of the mutable tags in the official example.

```yaml
      - uses: actions/setup-node@49933ea5288caeca8642d1e84afbd3f7d6820020 # v4
        with:
          node-version: 22
          cache: npm
      - run: npm ci
      - uses: biomejs/setup-biome@77af1e9ce0cc32955e83b0c3e30c28ae3b81cab7 # v2
        with:
          version: latest
      - run: biome ci .
```

## Notes

- `biome ci` is read-only — it never writes fixes; exits non-zero on any finding
- GitHub Actions annotations are emitted automatically when running in that environment
- Actions are pinned to commit SHAs (resolved 2026-12-10 from the `v5` / `v2` / `v4` tags); `biomejs/setup-biome` (`v2`) installs the Biome CLI without requiring it in `package.json`
- Without a `version` input the action installs the version found in the lockfile, `package.json`, or the `$schema` of the Biome configuration, and falls back to the latest; set `version` (e.g., `2.6.10`) to pin explicitly
- `biome ci` accepts `--changed` but not `--staged`
