# Vercel CLI Overview

Command-line interface for managing Vercel Projects, deployments, domains, environment variables, and more from a terminal.

## Signature / Usage

Adapted (not in the official docs): the official `curl -fsSL https://vercel.com/setup.sh | bash` is split into download, inspect, and run.

```bash
curl -fsSL https://vercel.com/setup.sh -o vercel-setup.sh
less vercel-setup.sh
bash vercel-setup.sh
```

```bash
vercel --version
vercel upgrade --dry-run --json
```

```bash
# Install
npm i -g vercel
pnpm i -g vercel
yarn global add vercel
bun add -g vercel

# Update
pnpm i -g vercel@latest

# Check version
vercel --version

# CI/CD authentication
export VERCEL_TOKEN=<token>
vercel deploy
```

## Notes

- Default command (no subcommand) is `vercel deploy`
- On macOS and Linux (x64 or arm64) the official page recommends the standalone installer (needs Bash, curl, and tar; it can update the shell startup file or the `vercel` / `vc` links in `~/.local/bin`). It installs independently of the package manager's minimum release age; `vercel upgrade --dry-run --json` then reports `"installationType": "installer"`. On Windows, or with a package manager, install the `vercel` package, which requires Node.js 22 or later
- Adapted from the official docs: the standalone installer example splits `curl -fsSL https://vercel.com/setup.sh | bash` into download, inspect, and run.
- CI/CD: set `VERCEL_TOKEN` env var or pass `--token`
- Native binaries ship in the standard `vercel` package as optional dependencies (still needs Node.js for the launcher). `vercel upgrade --enable-binary` / `--disable-binary` were removed in vercel@65.4.0, so there is no opt-in step; the CLI banner shows `(native)` when running the native binary
- macOS uses the installed native binary by default unless you opt out. Linux packages target glibc; on musl hosts (e.g. Alpine) the launcher looks for a musl package and falls back to Node.js if missing. A missing native package falls back to Node.js; a failure after native execution starts does not retry with Node.js
- If native package is missing because optional dependencies were omitted, reinstall with optional dependencies (e.g. `npm install --global vercel@latest --include=optional`)
- Migrating from legacy `@vercel/vc-native`: remove it (e.g. `pnpm remove -g @vercel/vc-native`) and install `vercel@latest`. Package-manager upgrades now update `vercel`, not the legacy `@vercel/vc-native` wrapper
- Commands listed in the CLI overview (docs last_updated 2026-10-07) include newer ones: `comments` (beta), `pricing`, `security`, `setup`, `signup`; also `crons` (beta), `deploy-hooks`, `global-config` (`vercel edge-config` still works as alias), `tokens`, `skills`
- If you don't have an account, `vercel signup` creates one; `vercel login` for existing accounts
- `vc` is an alias for `vercel`

- Release notes (vercel@66.0.0, Major): `vercel` no longer falls back to the JS CLI on macOS, Linux and Windows x64/arm64. When the native binary can't be installed, downloaded or started, it reports why and how to fix it instead. If none of those fixes work, the error suggests installing `vercel@65.16.0`, the last release that still falls back to the JS CLI, and then running `vercel feedback` to tell Vercel what machine it's on. `vercel` now has no dependencies: `@vercel/cli-support` is an optional dependency whose `os` field lists only the operating systems without a native binary, so it's installed only there, and the launcher bundles the config paths it used to load from `@vercel/cli-config`. CPUs without a native binary on macOS, Linux and Windows, such as linux-ia32, linux-arm and win32-ia32, are reported as unsupported. Installs without a `node_modules` folder, such as Deno's, now run the native binary too: the launcher resolves it from the install or downloads it
- As a result of the 66.0.0 change, the "falls back to Node.js" statements above (missing native package, musl hosts) describe vercel@65.x and earlier; the current docs pages fetched 2026-12-10 no longer mention them
- Release notes (vercel@66.0.0): `vercel help search <query>` finds commands by task. It reads the command metadata that help uses, so it works offline and without a login, and prints up to 10 commands with their summaries, best match first. `--json` returns `{ "commands": [{ "path", "summary" }] }`. `--with-help` also prints the help page of the first command (with `--json`, the page is the text field `help` of the first command). In the list, a beta command has `[beta]` after its summary. The query is never recorded. The search also adds up to 5 endpoints of the Vercel API, shown as the `vercel api` command that calls them, with a placeholder for each required input; the endpoint list is part of the CLI, so the search makes no request. `vercel help search` used to show the help of a `vercel-search` extension, or deploy help for a directory named `search`; it is now this command, and `vercel search --help` still shows the extension's help
- Release notes (vercel@68.5.0): every command's help page ships as `vercel/help.json`
- Release notes (vercel@66.5.0): the CLI no longer prints the `Vercel CLI <version>` line on stderr when you pass `--non-interactive`, or when an AI agent runs the command with no terminal on stdin. The beta notice at the end of that line goes with it. Other runs still get the line, in a terminal and in CI. `--non-interactive=false` restores it. `vercel --version` always prints the line
- Release notes (vercel@68.7.0): bare `vercel` asks once before it first uploads a directory. When a person at a terminal runs `vercel` with no command in a directory that isn't linked to a project, the CLI shows the directory and asks `Upload and deploy this directory? All future vercel invocations will cause a deployment. (y/N)` before logging in or uploading anything. The answer is saved as `deployWithoutCommand` in the global config: yes deploys from then on without asking, and no shows help from then on when a person runs `vercel` at a terminal. CI, agents, non-interactive runs, and linked directories deploy as before and never see the question, and CI, agents, and non-interactive runs deploy even after a saved no. To change the answer, run `vercel version deploy-without-command enable` or `disable`; `status` shows it. `vercel deploy` always deploys. This qualifies the "Default command is `vercel deploy`" note above
- Release notes (vercel@66.5.0): `vercel setup plugin` expands to additional coding agents: Grok Build, Kimi Code, GitHub Copilot CLI, and VS Code
- Release notes (vercel@69.0.0, Major): the Vercel CLI minimum is Node.js 22.
- Release notes (vercel@69.0.0): a successful command with `--json` or `--format json` no longer writes spinner text, the `Inspect` and URL rows of `vercel deploy` / `vercel deploy init`, or the Claude Code plugin hint line to stderr. stdout and exit codes are unchanged.
- Release notes (vercel@69.1.0): `vercel logout` no longer runs with `--token` or `VERCEL_TOKEN` (before, it revoked the passed token and left the saved login in place); `vercel login` and `vercel signup` also refuse `VERCEL_TOKEN`.
- Release notes (vercel@69.5.0): `vercel httpstat` shows curl timings when `httpstat` is unavailable and no options are forwarded.
- Release notes (vercel@69.6.0): `vercel billing overview` shows a scheduled Pro cancellation date and a dashboard billing settings link.
- Release notes (vercel@69.9.0): a request that fails because no trusted CA signed the server's certificate, as when a proxy re-signs HTTPS traffic, prints `Couldn't verify the certificate of <host>.` with how to trust the CA with `NODE_EXTRA_CA_CERTS` (`network_error` in JSON).
- Release notes (vercel@69.10.0): when a team asks for SAML authentication but you are not a member of it, the CLI shows that you don't have access to the team instead of starting a login that can't succeed.
- Release notes (vercel@69.10.0): added `vercel reviews` to show and turn on or off a team's Code Review and Security Review. It has no docs page yet (checked 2026-12-24); see `vercel reviews --help`.
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)
- Source: https://vercel.com/docs/cli (fetched 2026-12-24; installation section only)

## Related

- [global-options.md](./global-options.md)
- [deploy.md](./deploy.md)
- [login.md](./login.md)
- [link.md](./link.md)
