# CI with GitHub Actions

Run Biome in read-only CI mode using the official GitHub Action.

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
        uses: actions/checkout@v5
        with:
          persist-credentials: false
      - name: Setup Biome
        uses: biomejs/setup-biome@v2
      - name: Run Biome
        run: biome ci .
```

To check only changed files (needs `vcs.defaultBranch`; fetch the full history so the default branch exists):

```yaml
      - uses: actions/checkout@v5
        with:
          fetch-depth: 0
          persist-credentials: false
      - uses: biomejs/setup-biome@v2
      - run: biome ci --changed .
```

For projects that require Node.js dependencies:

```yaml
      - uses: actions/setup-node@v4
        with:
          node-version: 22
          cache: npm
      - run: npm ci
      - uses: biomejs/setup-biome@v2
        with:
          version: latest
      - run: biome ci .
```

## Notes

- `biome ci` is read-only — it never writes fixes; exits non-zero on any finding
- GitHub Actions annotations are emitted automatically when running in that environment
- `biomejs/setup-biome@v2` installs the Biome CLI without requiring it in `package.json`
- Without a `version` input the action installs the version found in the lockfile, `package.json`, or the `$schema` of the Biome configuration, and falls back to the latest; set `version` (e.g., `2.6.10`) to pin explicitly
- `biome ci` accepts `--changed` but not `--staged`
