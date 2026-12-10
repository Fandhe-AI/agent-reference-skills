# CI/CD

## biome check vs biome ci

Both run all checks, but `biome ci` is meant for CI environments. Compared with `biome check`, `ci`:

- has no `--write` / `--fix` option (read-only)
- integrates better with specific runners (on GitHub it outputs diagnostics as GitHub annotations)
- can control the number of threads with `--threads`
- supports `--changed` but not `--staged` (a remote repository has no staged files)

See `reference/cli.md` for all options.

## GitHub Actions

### 公式 Action

Biome provides a first-party GitHub Action (`biomejs/setup-biome`). A workflow that runs on push and pull request:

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

The Action looks for the `@biomejs/biome` version in the lockfile, `package.json`, and the `$schema` field of the Biome configuration and installs it, so CI runs with the same version as the project. If no version is found, the latest is used. Specify a particular version with the Action's `version` input.

### Installing dependencies

If the Biome configuration depends on packages (for example, it extends a configuration in `node_modules/`), set up Node.js and install dependencies before `Run Biome`:

Adapted (not in the official docs): third-party actions are pinned to commit SHAs (tag in a trailing comment) instead of the mutable tags in the official example.

```yaml
- name: Setup Node.js
  uses: actions/setup-node@49933ea5288caeca8642d1e84afbd3f7d6820020 # v4
  with:
    node-version: 22 # or your preferred version
    cache: "npm" # or 'yarn', 'pnpm'
- name: Install dependencies
  run: npm ci # or yarn install --frozen-lockfile, pnpm install --frozen-lockfile
```

### Checking only changed files

With VCS integration enabled (`guides/integrate-in-vcs.md`), `--changed` targets only files with committed changes compared with the default branch (staged / unstaged changes are not included). `actions/checkout` fetches only the latest commit by default, so the default branch to compare against is missing. Fetch the full history with `fetch-depth: 0`:

Adapted (not in the official docs): third-party actions are pinned to commit SHAs (tag in a trailing comment) instead of the mutable tags in the official example.

```yaml
- name: Checkout
  uses: actions/checkout@fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09 # v5
  with:
    fetch-depth: 0
    persist-credentials: false
- name: Setup Biome
  uses: biomejs/setup-biome@77af1e9ce0cc32955e83b0c3e30c28ae3b81cab7 # v2
- name: Run Biome
  run: biome ci --changed .
```

### Review with reviewdog

The community-maintained `reviewdog-action-biome` ("Run Biome with reviewdog" on GitHub Marketplace) adds diagnostics as pull request review comments (with commit suggestions for fixes). The official page's example references a third-party Action by a mutable tag (`mongolyy/reviewdog-action-biome@v1`), so pin it to a commit SHA if you use it (this page does not include a workflow example).

## GitLab CI

Run the job with the official Docker image (`guides/manual-installation.md`). Example that runs on all branches and merge requests:

```yaml
stages:
  - quality

biome:
  stage: quality
  image:
    name: ghcr.io/biomejs/biome:latest
    entrypoint: [""]
  script:
    - biome ci --reporter=default --reporter=gitlab --reporter-file=code-quality.json
  artifacts:
    reports:
      codequality:
        - code-quality.json
  rules:
    - if: $CI_COMMIT_BRANCH
    - if: $CI_MERGE_REQUEST_ID
```

To match the project's Biome version, replace `latest` with a version tag such as `2.4.0`. The `gitlab` reporter creates a GitLab Code Quality report, and diagnostics appear on the merge request.

## Notes

- The official `/recipes/continuous-integration` moved to `/configuration/continuous-integration` (page title "Add to your CI pipeline"). The old GitLab example redirected `--reporter=gitlab --colors=off > code-quality.json`, but the 2.6 official example uses `--reporter=default --reporter=gitlab --reporter-file=code-quality.json`
- Adapted from the official docs: the official examples use mutable tags (`actions/checkout@v5`, `biomejs/setup-biome@v2`, `actions/setup-node@v4`); the examples here pin each action to the commit SHA the tag pointed to on 2026-12-10, with the tag in a trailing comment
- Source: https://biomejs.dev/configuration/continuous-integration/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
