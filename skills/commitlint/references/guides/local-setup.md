# Local Setup

Validate commit messages locally with Git hooks using Husky.

> **Source**: https://commitlint.js.org/guides/local-setup

Local linting gives immediate feedback, but it is easy to bypass, so pair it with CI Setup for production-grade validation.

## Adding a Hook

### Using a git hooks manager

Install Husky and configure the `commit-msg` hook.

Adapted (not in the official docs): the hook argument (`$1` / `${1}`) is wrapped in double quotes in every generated hook (written as `\x22` in the `node -e` commands), and `deno add` names the package as `npm:husky`.

#### npm

```sh
npm install --save-dev husky

# husky@v9
npx husky init
# husky@v8 or lower
npx husky install

# Add commit message linting to commit-msg hook
echo "npx --no -- commitlint --edit \"\$1\"" > .husky/commit-msg
```

As an alternative you can create a script inside `package.json`

```sh
npm pkg set scripts.commitlint="commitlint --edit"
echo "npm run commitlint \"\${1}\"" > .husky/commit-msg
```

#### yarn

```sh
yarn add --dev husky

# husky@v9
yarn husky init
# husky@v8 or lower
yarn husky install

# Add commit message linting to commit-msg hook
echo "yarn commitlint --edit \"\$1\"" > .husky/commit-msg
```

As an alternative you can create a script inside `package.json`

```sh
npm pkg set scripts.commitlint="commitlint --edit"
echo "yarn commitlint \"\${1}\"" > .husky/commit-msg
```

Please note that currently `@commitlint/cli` doesn't support yarn v2 Plug'n'Play (using yarn > v2 with `nodeLinker: node-modules` in your `.yarnrc.yml` file may work sometimes).

#### pnpm

```sh
pnpm add --save-dev husky

# husky@v9
pnpm husky init
# husky@v8 or lower
pnpm husky install

# Add commit message linting to commit-msg hook
echo "pnpm dlx commitlint --edit \"\$1\"" > .husky/commit-msg
```

As an alternative you can create a script inside `package.json`

```sh
npm pkg set scripts.commitlint="commitlint --edit"
echo "pnpm commitlint \"\${1}\"" > .husky/commit-msg
```

#### bun

```sh
bun add --dev husky

# husky@v9
bunx husky init
# husky@v8 or lower
bunx husky install

# Add commit message linting to commit-msg hook
echo "bunx commitlint --edit \"\$1\"" > .husky/commit-msg
```

#### deno

```sh
deno add --dev npm:husky

# husky@v9
deno task --eval husky init
# husky@v8 or lower
deno task --eval husky install

# Add commit message linting to commit-msg hook
echo "deno task --eval commitlint --edit \"\$1\"" > .husky/commit-msg
```

### Notes for Windows

On Windows, the hook file is written with Node instead of `echo`.

Adapted (not in the official docs): every `node -e` command below writes double quotes around the hook argument as `\x22`, and the deno block uses `npm:husky`.

#### npm

```sh
npm install --save-dev husky

# husky@v9
npx husky init
# husky@v8 or lower
npx husky install

# Add commit message linting to commit-msg hook
node -e "fs.writeFileSync('.husky/commit-msg', 'npx --no -- commitlint --edit \x22$'+'1\x22\n')"
```

As an alternative you can create a script inside `package.json`

```sh
npm pkg set scripts.commitlint="commitlint --edit"
node -e "fs.writeFileSync('.husky/commit-msg', 'npm run commitlint \x22$'+'{1}\x22\n')"
```

#### yarn

```sh
yarn add --dev husky

# husky@v9
yarn husky init
# husky@v8 or lower
yarn husky install

# Add commit message linting to commit-msg hook
node -e "fs.writeFileSync('.husky/commit-msg', 'yarn commitlint --edit \x22$'+'1\x22\n')"
```

As an alternative you can create a script inside `package.json`

```sh
npm pkg set scripts.commitlint="commitlint --edit"
node -e "fs.writeFileSync('.husky/commit-msg', 'yarn commitlint \x22$'+'{1}\x22\n')"
```

Please note that currently `@commitlint/cli` doesn't support yarn v2 Plug'n'Play (using yarn > v2 with `nodeLinker: node-modules` in your `.yarnrc.yml` file may work sometimes).

#### pnpm

```sh
pnpm add --save-dev husky

# husky@v9
pnpm husky init
# husky@v8 or lower
pnpm husky install

# Add commit message linting to commit-msg hook
node -e "fs.writeFileSync('.husky/commit-msg', 'pnpm dlx commitlint --edit \x22$'+'1\x22\n')"
```

As an alternative you can create a script inside `package.json`

```sh
npm pkg set scripts.commitlint="commitlint --edit"
node -e "fs.writeFileSync('.husky/commit-msg', 'pnpm commitlint \x22$'+'{1}\x22\n')"
```

#### bun

```sh
bun add --dev husky

# husky@v9
bunx husky init
# husky@v8 or lower
bunx husky install

# Add commit message linting to commit-msg hook
node -e "fs.writeFileSync('.husky/commit-msg', 'bunx commitlint --edit \x22$'+'1\x22\n')"
```

#### deno

```sh
deno add --dev npm:husky

# husky@v9
deno task --eval husky init
# husky@v8 or lower
deno task --eval husky install

# Add commit message linting to commit-msg hook
node -e "fs.writeFileSync('.husky/commit-msg', 'deno task --eval commitlint --edit \x22$'+'1\x22\n')"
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

```bash
# deno
deno task --eval commitlint --from HEAD~1 --to HEAD --verbose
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
✖   type must be one of [build, chore, ci, docs, feat, fix, perf, refactor, revert, style, test] [type-enum]

✖   found 1 problems, 0 warnings
ⓘ   Get help: https://github.com/conventional-changelog/commitlint/#what-is-commitlint

husky - commit-msg script failed (code 1)
```

#### Example of a passing commit

```bash
git commit -m "chore: lint on commitmsg"
```

commitlint prints nothing when there are no problems. Use the `--verbose` flag if you want confirmation output.

## Notes

- Source: https://commitlint.js.org/guides/local-setup (docs of v21.3.0, retrieved 2026-12-24; the pre-commit framework section was added in v21.3.0)
- commitlint runs on the `commit-msg` hook, not on git's `pre-commit` hook.
- Adapted in the hook commands: docs/guides/local-setup.md leaves `$1` / `${1}` unquoted in the generated `commit-msg` file, so the shell splits a commit message file path that contains spaces. The `echo` commands write `\"` around the argument; the `node -e` commands use the JavaScript escape `\x22` so that no literal double quote appears inside the `-e` string.
- Adapted in the deno commands: `deno add` in current Deno treats an unprefixed name as an npm package (https://docs.deno.com/runtime/reference/cli/add/); the `npm:` prefix makes that explicit. `deno task --eval` is kept as in the official docs (the option is defined in Deno v2.9.10).
- Since v21.0.0, commitlint prints the commit message after a line break (EOL) instead of after the colon. The `--legacy-output` flag restores the old output format.
