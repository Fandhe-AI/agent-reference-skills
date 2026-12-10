# Local Setup

Validate commit messages locally with Git hooks using Husky.

> **Source**: https://commitlint.js.org/guides/local-setup

Local linting gives immediate feedback, but it is easy to bypass, so pair it with CI Setup for production-grade validation.

## Adding a Hook

### Using Husky v9

Install Husky and configure the `commit-msg` hook.

```bash
# npm
npm install --save-dev husky
npx husky init
echo "npx --no -- commitlint --edit \$1" > .husky/commit-msg
```

```bash
# yarn
yarn add --dev husky
yarn husky init
echo "npx --no -- commitlint --edit \$1" > .husky/commit-msg
```

```bash
# pnpm
pnpm add -D husky
pnpm exec husky init
echo "npx --no -- commitlint --edit \$1" > .husky/commit-msg
```

```bash
# bun
bun add -d husky
bunx husky init
echo "npx --no -- commitlint --edit \$1" > .husky/commit-msg
```

### Notes for Windows

On Windows, make sure all Husky files are encoded as **UTF-8**.

When using PowerShell, escaping differs:

```powershell
echo "npx --no -- commitlint --edit `$1" > .husky/commit-msg
```

### Alternative using an npm script

```bash
npm pkg set scripts.commitlint="commitlint --edit"
echo "npm run commitlint \${1}" > .husky/commit-msg
```

### Using Git hooks directly

You can also set up the Git `commit-msg` hook directly without Husky. See the [Git documentation](https://git-scm.com/docs/githooks). The hook file must be named `commit-msg`.

### Using the pre-commit framework

If your project manages its hooks with [pre-commit](https://pre-commit.com), add commitlint as a local hook to your `.pre-commit-config.yaml`. pre-commit installs commitlint into an environment of its own, so the project does not need a `package.json`.

```yaml
default_install_hook_types: [pre-commit, commit-msg]
default_stages: [pre-commit]
repos:
  - repo: local
    hooks:
      - id: commitlint
        name: commitlint
        entry: commitlint --edit
        language: node
        stages: [commit-msg]
        additional_dependencies:
          - "@commitlint/cli"
          - "@commitlint/config-conventional"
```

Then install the hooks:

```bash
pre-commit install
```

- List every package your configuration needs in `additional_dependencies`: shareable configs from `extends`, plugins and parser presets.
- Pin the versions (for example `"@commitlint/cli@21.3.0"`) for reproducible installs. `pre-commit autoupdate` skips `repo: local` hooks, so bump the versions by hand.
- commitlint runs on the `commit-msg` hook, so that hook type has to be installed. `default_install_hook_types` takes care of it; without it run `pre-commit install --hook-type commit-msg`.
- `default_stages: [pre-commit]` keeps your other hooks, the ones that declare no `stages`, from also running on the commit message.
- The hook needs Node.js 22.12 or later. By default pre-commit uses the `node` on your `PATH` only when it is installed outside your home directory. A Node.js from nvm, mise, volta or fnm is ignored, and pre-commit downloads the latest Node.js on the first run instead (on Windows it always downloads). A system Node.js outside your home directory is used as it is, even if it is older than commitlint needs. Set `language_version` on the hook to choose: `system` uses the `node` on your `PATH`, and a version number such as `22.12.0` makes pre-commit download that version.

## Testing

### Verify commitlint works

```bash
# npm
npx commitlint --from HEAD~1 --to HEAD --verbose
```

```bash
# yarn
yarn commitlint --from HEAD~1 --to HEAD --verbose
```

```bash
# pnpm
pnpm commitlint --from HEAD~1 --to HEAD --verbose
```

```bash
# bun
bun commitlint --from HEAD~1 --to HEAD --verbose
```

### Verify the hook works

#### Example of a failing commit

```bash
git commit -m "foo: this will fail"
```

Output:

```
⧗   --- input ---
foo: this will fail
✖   type must be one of [build, chore, ci, docs, feat, fix, perf, refactor, revert, style, test]
✖   found 1 problems, 0 warnings
husky - commit-msg script failed (code 1)
```

#### Example of a passing commit

```bash
git commit -m "chore: lint on commitmsg"
```

commitlint prints nothing when there are no problems. Use the `--verbose` flag if you want confirmation output.

## Notes

- Source: https://commitlint.js.org/guides/local-setup (docs of v21.3.0, retrieved 2026-12-10; the pre-commit framework section was added in v21.3.0)
- commitlint runs on the `commit-msg` hook, not on git's `pre-commit` hook.
- Since v21.0.0, commitlint prints the commit message after a line break (EOL) instead of after the colon. The `--legacy-output` flag restores the old output format.
