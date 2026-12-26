# vercel upgrade

Upgrade the Vercel CLI to the latest version and manage automatic updates.

## Signature / Usage

```bash
vercel upgrade
vercel upgrade --dry-run
vercel upgrade --autoupdate
vercel upgrade --no-autoupdate
vercel upgrade --json
vercel upgrade 59.11.7
vercel upgrade latest
vercel upgrade --bypass-min-release-age
vercel upgrade --no-bypass-min-release-age
```

## Options / Props

| Name | Description |
|------|-------------|
| `--dry-run` | Print the upgrade command that would run without running it |
| `--enable-binary` | Removed in vercel@65.4.0 (see Notes) |
| `--disable-binary` | Removed in vercel@65.4.0 (see Notes) |
| `--autoupdate` | Enable automatic CLI updates for future releases (changes the setting only; no upgrade runs) |
| `--no-autoupdate` | Disable automatic CLI updates (changes the setting only) |
| `--json` | Emit the upgrade plan as JSON; implies `--dry-run`, no upgrade is performed |
| `--bypass-min-release-age` | Skip the package manager's minimum release-age check and install the newest release. npm and pnpm only; remembered for later manual upgrades (automatic updates always follow package manager settings) |
| `--no-bypass-min-release-age` | Turn the minimum release-age check back on (changes the setting only) |
| `[version]` | (Homebrew supports the latest version only) `vercel upgrade 59.11.7` installs an exact full `major.minor.patch` version; `vercel upgrade latest` installs the newest release your package manager's settings allow |

## Notes

- The standalone CLI downloads the latest release directly. A global package is updated with npm, pnpm, Yarn, or Bun, and Homebrew with `brew upgrade vercel`; `vercel upgrade` keeps the current installation method. To switch from a package manager, install the standalone CLI (see overview.md)
- Automatic updates run only after a successful interactive command; the CLI skips them in CI, in agent and non-interactive sessions, and after a nonzero exit. Homebrew installations and other native binaries (`VERCEL_VC_NATIVE=1`) outside the standalone installer also skip them
- The standalone installer downloads releases directly and has no minimum release age
- Package-manager upgrades update the `vercel` package (Node.js or native execution), not the legacy `@vercel/vc-native` wrapper; if you installed `@vercel/vc-native` directly, migrate to `vercel` first (see overview.md)
- If `vercel upgrade` can't detect a supported global package-manager installation it exits with an error; update with the package manager that installed it. Use `--dry-run` to inspect the command, and `vercel doctor` to check the active installation and other copies on `PATH`
- Release notes (vercel@65.4.0): `vercel` runs the one package each platform maps to: the native binary on macOS and Linux x64/arm64, and `@vercel/cli-support` on Windows and every other platform. The native binary became the default (for that release `VERCEL_CLI_USE_NATIVE_BINARY=0` or a persisted `useNativeBinary: false` still opted out). `nativeBinaryAutoOptIn` and `vercel upgrade --enable-binary` / `--disable-binary` are removed.
- Release notes (vercel@66.0.0, MAJOR): `vercel` no longer falls back to the JS CLI on macOS, Linux and Windows x64/arm64. When the native binary cannot be installed, downloaded or started, it reports why and how to fix it instead. If none of those fixes work, the error suggests installing `vercel@65.16.0`, the last release that still falls back to the JS CLI, and then running `vercel feedback` to tell Vercel what machine it is on. `vercel` now has no dependencies: `@vercel/cli-support` is an optional dependency whose `os` field lists only the operating systems without a native binary, and the launcher bundles the config paths it used to load from `@vercel/cli-config`. CPUs without a native binary on macOS, Linux and Windows, such as linux-ia32, linux-arm and win32-ia32, are reported as unsupported. Installs without a `node_modules` folder, such as Deno's, now run the native binary too: the launcher resolves it from the install or downloads it.
- Release notes (vercel@66.5.0): the CLI no longer prints the `Vercel CLI <version>` line on stderr when you pass `--non-interactive`, or when an AI agent runs the command with no terminal on stdin. Other runs still get the line, in a terminal and in CI. `--non-interactive=false` restores it. `vercel --version` always prints the line.
- Release notes (vercel@66.0.0): added `vercel help search <query>`, which finds commands by task offline and without a login (prints up to 10 commands with their summaries, best match first; `--json` returns `{ "commands": [{ "path", "summary" }] }`; `--with-help` also prints the help page of the first command). `vercel search --help` still shows the help of a `vercel-search` extension.
- If npm/pnpm minimum release age blocks the newest release, `vercel upgrade` does not install it and offers two options: keep the check (`vercel upgrade latest`) or skip it (`--bypass-min-release-age`).
- Earlier docs listed `--enable-auto`, `--disable-auto`, and `--format json`; the current official page documents `--autoupdate`, `--no-autoupdate`, and `--json`. `--enable-binary` / `--disable-binary` are not on the current page and were removed in vercel@65.4.0.
- Release notes (vercel@69.5.0): the standalone CLI checks for a new version in the background every 30 minutes while you use it and shows a reminder at most once a day. Automatic installation now requires explicit opt-in with `vercel upgrade --autoupdate`. Agents can read the cached status with `vercel version --json`.
- Source: https://vercel.com/docs/cli/upgrade (fetched 2026-12-26)
- Source: https://vercel.com/docs/cli/release-notes (fetched 2026-12-24)

## Related

- [overview.md](./overview.md)
- [version.md](./version.md)
