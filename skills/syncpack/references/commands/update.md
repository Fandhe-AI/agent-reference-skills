# update

Source: https://syncpack.dev/command/update/

Update dependencies in your monorepo to newer versions from the registries your package manager is configured to use (since 15.4.0; see [Registries](#registries)). Fetches latest published versions and modifies `package.json` files (and catalog entries in `pnpm-workspace.yaml` or the root `.yarnrc.yml` when present). Differs from `fix`, which synchronizes versions across packages without consulting a registry.

## Usage

```bash
syncpack update [options]
```

## Options

| Flag | Type | Description |
|------|------|-------------|
| `--check` | boolean | List outdated dependencies without modifying files; exits with code `1` if updates exist |
| `--config <path>` | file path | Override default config file location (`.cjs`, `.cts`, `.js`, `.json`, `.mjs`, `.mts`, `.ts`, `.yaml`, `.yml`) |
| `--dependencies <pattern>` | glob | Filter by dependency name or key (as written); prefix with `!` to exclude. A scoped override is only included by a pattern that matches its key |
| `--dependency-types <types>` | comma-separated | Include specific categories (`dev`, `prod`, `peer`, `pnpmCatalog`, etc.); prefix with `!` to exclude (e.g. `'!peer'`) |
| `--dry-run` | boolean | Preview changes without modifying files |
| `--interactive` | boolean | Pick which updates to apply through an interactive prompt (↑↓ navigate, space toggle, `a` toggle all, enter confirm and write, `esc` cancel without writing); cannot be combined with `--check` |
| `--log-levels <levels>` | comma-separated | Control verbosity: `off`, `error`, `warn`, `info`, `debug` |
| `--no-ansi` | boolean | Disable colored output and hyperlinks |
| `--no-cache` | boolean | Bypass registry response caching (responses are cached locally for 30 minutes by default) |
| `--source <pattern>` | glob | Target specific `package.json` files |
| `--source-mode <mode>` | enum | How custom `source` patterns interact with workspace discovery: `replace` (default) or `extend` |
| `--specifier-types <types>` | comma-separated | Filter by version specifier format (`exact`, `range`, `latest`, etc.); prefix with `!` to exclude (e.g. `latest,workspace-protocol` to include only those) |
| `--target <strategy>` | enum | Limit updates to the given semver portion: `latest`, `minor`, or `patch`; when `updateGroups` also applies, the stricter of the two wins |
| `--help` / `-h` | boolean | Display command documentation |

## Update Strategies (`--target`)

| Value | Behavior |
|-------|----------|
| `latest` | Accept any newer version (x.x.x) |
| `minor` | Restrict to minor updates (1.x.x) |
| `patch` | Restrict to patch updates (1.2.x) |

## Examples

```bash
# Accept any available update
syncpack update --target latest

# Minor updates only
syncpack update --target minor

# Patch updates only
syncpack update --target patch

# Check without modifying
syncpack update --check

# Check a single package
syncpack update --check --source 'packages/pingu/package.json'

# Pick which updates to apply interactively
syncpack update --interactive

# Interactively pick from patch updates only
syncpack update --interactive --target patch

# Interactively pick which @aws-sdk packages to update
syncpack update --interactive --dependencies '@aws-sdk/**'

# Update prod and dev only
syncpack update --dependency-types dev,prod

# Update only pnpm catalog entries in pnpm-workspace.yaml
syncpack update --dependency-types pnpmCatalog

# Update only the named pnpm catalog 'react18'
syncpack update --dependency-types 'pnpmCatalog:react18'

# Update only Yarn catalog entries in .yarnrc.yml
syncpack update --dependency-types yarnCatalog

# Offer updates to every pnpm or npm override of zoo under a parent
syncpack update --dependencies '**>zoo'

# Only update dependencies with a semver range specifier (^, ~, etc.)
syncpack update --specifier-types range

# Update a specific dependency
syncpack update --dependencies react

# Wildcard match
syncpack update --dependencies '**react**'

# Scoped packages
syncpack update --dependencies '@aws-sdk/**'
```

## Notes

- Requires network access to the registries your package manager uses (npm, Yarn, Bun and pnpm config; see [Registries](#registries))
- Versions newer than `minimumReleaseAge` (default: 1440 minutes) are excluded to reduce supply chain attack risk. When the rcfile does not set it, the value is inherited from your package manager's config (inheritance from `.npmrc`, `.yarnrc.yml` and `bunfig.toml` added in 15.6.0; before, only `pnpm-workspace.yaml` was read), and [`minimumReleaseAgeExclude`](../config/minimum-release-age-exclude.md) exempts packages from it
- Registry responses are cached locally for 30 minutes; use `--no-cache` to bypass. Since 15.3.4 the cache file is `$XDG_CACHE_HOME/syncpack/cache.json`, else `<home>/.cache/syncpack/cache.json` (home is `$HOME`, else `$USERPROFILE`; with neither, nothing is cached on disk); only `update` reads or writes it, and it writes the file only when it fetched a response
- Per-dependency update control is available via `updateGroups` in the config file; the stricter of CLI `--target` and group `target` wins
- Source: https://syncpack.dev/command/update/ (tag `15.6.0`, retrieved 2026-12-23). The Registries section condenses the official page, which documents each package manager in much greater detail (Yarn Berry `npmRegistries`, pnpm `_auth`, Bun scope entries, TLS and differences from the package managers); read the official page for the full rules
- Quote special characters in glob patterns to prevent shell interpretation
- `update` makes no registry request for a dependency named like a package in your monorepo (even a third-party package sharing that name; packages excluded by `--source` are not loaded so are not known to be local; the root package.json is always loaded; a dependency group alias is skipped when any package it groups is local), nor for a dependency every instance of which is matched by an `isIgnored` update group (since 15.3.4)
- When `fix`, `format` or `update` cannot write a file, the other files are still written, every failed path is listed and the exit code is `1`
- Exception to the above: catalog files are written before `package.json` files, so a catalog file which cannot be written leaves every `package.json` untouched (15.6.0; see [What's New](https://syncpack.dev/guide/whats-new/))
- Package discovery order: `--source` flag → config file → `packages` in `pnpm-workspace.yaml` for pnpm, otherwise `workspaces` in `package.json` → Lerna → defaults; see [source](../config/source.md)
- A [scoped override](../reference/dependency-types.md#pnpm-override-keys) is only included by a `--dependencies` pattern that matches its key, such as `qar@1>zoo` or `**>zoo`: `--dependencies zoo` leaves out `qar@1>zoo`, and a query which only excludes, such as `'!zoo'`, leaves out every scoped override. Without `--dependencies`, every instance is included (15.6.0)

### Scoped overrides

A scoped override, such as the [pnpm override](../reference/dependency-types.md#pnpm-override-keys) `qar@1>zoo`, a nested npm override or the Yarn resolution `qar/zoo`, is offered updates only when `--dependencies` or an [update group](../config/update-groups.md)'s `dependencies` matches its key. Otherwise it is reported as `IsScopedOverride`, left unchanged, and the registry is not asked on its account. When offered, the update is looked up under the dependency name `zoo`, and written to the key as written.

### Registries

Since 15.4.0 `update` asks the registry your package manager would ask, with the credentials it would send. It reads your package manager's own config files and environment variables and has no registry settings of its own; no other command reads them. Before 15.4.0 every package came from `registry.npmjs.org` (`npm.jsr.io` for `@jsr`) with no credentials.

Syncpack follows the rules of the package manager named by `packageManager` in the root `package.json`, such as `"pnpm@9.1.0"` (since 15.6.0). Without one, it follows the first package manager it finds in the project root (the directory `update` runs in), so a lockfile left over from a tool you stopped using decides which config is read:

| Order | Found in the project root | Rules followed |
|-------|---------------------------|----------------|
| 1 | `pnpm-lock.yaml` or `pnpm-workspace.yaml` | pnpm |
| 2 | `yarn.lock` | Yarn Berry when the project shows it is Berry (a `.yarnrc.yml` in the project root, `packageManager` naming `yarn@2` or later, or `__metadata` as the first key of `yarn.lock`), otherwise Yarn classic, which follows npm |
| 3 | `package-lock.json` | npm |
| 4 | `bun.lock` or `bun.lockb` | Bun |
| 5 | none of these | npm |

#### Config sources per package manager

For each key, the later source wins unless noted.

| Package manager | Sources (earliest to latest) |
|-----------------|------------------------------|
| npm, Yarn classic, no lockfile | `~/.npmrc` (or the file named by `NPM_CONFIG_USERCONFIG`); `.npmrc` in the project root (parent directories and packages are not searched); `NPM_CONFIG_REGISTRY` (default registry) |
| Yarn Berry | `~/.yarnrc.yml`; `.yarnrc.yml` in every directory from the filesystem root down to the project root (nearer wins); `YARN_NPM_REGISTRY_SERVER`, `YARN_NPM_AUTH_TOKEN`, `YARN_NPM_AUTH_IDENT`, `YARN_NPM_ALWAYS_AUTH`. `.npmrc` and `NPM_CONFIG_*` are not read |
| Bun | user `.npmrc`; project `.npmrc`; global bunfig (`$XDG_CONFIG_HOME/.bunfig.toml` or `~/.bunfig.toml`); project `bunfig.toml`; `BUN_CONFIG_REGISTRY` / `NPM_CONFIG_REGISTRY` / `npm_config_registry` and `BUN_CONFIG_TOKEN` / `NPM_CONFIG_TOKEN` / `npm_config_token` |
| pnpm | user `.npmrc` (`pnpm_config_npmrc_auth_file` / `PNPM_CONFIG_NPMRC_AUTH_FILE` / `PNPM_CONFIG_USERCONFIG`, else `npmrcAuthFile` in `config.yaml`, else `NPM_CONFIG_USERCONFIG`, else `~/.npmrc`); `auth.ini` in the pnpm config directory; project `.npmrc`; credential variables such as `pnpm_config_//npm.example.com/:_authToken`; `registries` / `registry` in `config.yaml`; the same in `pnpm-workspace.yaml`; `_auth` in `config.yaml` then `pnpm_config__auth`; `PNPM_CONFIG_REGISTRY`. `NPM_CONFIG_REGISTRY` is ignored |

`registry=` sets the default registry and `@scope:registry=` the registry for one scope. In `.npmrc` files a credential is set per registry with a key starting `//host[:port]/path/:` (`_authToken` sends `Bearer`; `_auth` sends `Basic` with the value as written; `username` plus `_password` (base64) sends `Basic`). A key applies to every URL below its path, the longest match wins, and the host must match exactly. Examples:

```ini
@my-org:registry=https://npm.pkg.github.com/
//npm.pkg.github.com/:_authToken=${GITHUB_TOKEN}
```

```yaml
# ~/.yarnrc.yml (Yarn Berry)
npmRegistryServer: "https://npm.example.com"
npmAuthToken: "${NPM_TOKEN}"
npmAlwaysAuth: true
npmScopes:
  acme:
    npmRegistryServer: "https://npm.pkg.github.com"
    npmAuthToken: "${GITHUB_TOKEN}"
```

```toml
# bunfig.toml
[install]
registry = { url = "https://npm.example.com/", token = "$NPM_TOKEN" }

[install.scopes]
acme = { url = "https://npm.pkg.github.com/", token = "$GITHUB_TOKEN" }
```

```yaml
# pnpm-workspace.yaml
registries:
  default: https://npm.example.com/
  "@acme": https://npm.pkg.github.com/
```

#### Project files

A project file cannot make `update` send a token from your environment to a host the file names. Not trusted with your environment: the project `.npmrc` (npm, Yarn classic, Bun, pnpm), the project `bunfig.toml` (Bun), and under Yarn Berry every `.yarnrc.yml` except `~/.yarnrc.yml` (including parent directories). In them `${VAR}` (and a whole-value `$NAME` in `bunfig.toml`) is not expanded; a credential holding one is not sent, with a warning, and a registry URL holding one is an invalid route. A token written out in the file is still sent.

To keep `${VAR}` in a project `.npmrc`, set `NPM_CONFIG_USERCONFIG` to its path (pnpm: `PNPM_CONFIG_NPMRC_AUTH_FILE`) or run `update` from your home directory. Under Yarn Berry, put the token under `npmRegistries` in `~/.yarnrc.yml`, or set `YARN_NPM_REGISTRY_SERVER` together with `YARN_NPM_AUTH_TOKEN`. A committed `npmAuthToken: "${NPM_TOKEN}"` in the project `.yarnrc.yml`, or CI which sets only `YARN_NPM_AUTH_TOKEN` against a committed `npmRegistryServer`, gets a `401` from `update`.

#### Rules for every package manager

- Credentials are sent only to the registry URLs their key, scope or route names. Over `http` they are sent only to `localhost`, `127.0.0.0/8` and `[::1]`; for any other `http` registry which has credentials the request is not sent, the package fails and `update` exits `1`. A token which cannot be an HTTP header value (e.g. a trailing newline) is not sent either
- A bad registry (not a valid `http` / `https` URL, no host, an unset `${VAR}`) is an invalid route: only the packages which need it fail, and they are never looked up on `registry.npmjs.org`
- `@jsr` packages come from `https://npm.jsr.io/` unless you configure a registry for `@jsr`; default registry credentials are never sent there
- The dependency name is appended to the registry's path; the `/` in a scoped name is sent as `%2f`. A name which cannot be made into a safe URL is not requested
- A `.npmrc`, `.yarnrc.yml`, `bunfig.toml` or pnpm file which exists but cannot be read or parsed stops `update`, naming the file; a missing file is fine
- `HTTPS_PROXY`, `HTTP_PROXY`, `ALL_PROXY` and `NO_PROXY` are honoured (proxy keys in config files are not); up to 10 redirects are followed and credentials are dropped when a redirect changes host or port; the operating system's certificate store is trusted as well as the bundled roots (`SSL_CERT_FILE` / `SSL_CERT_DIR` replace the store)
- Not supported: `tokenHelper` (never run), `always-auth` in `.npmrc`, `cafile` / `strict-ssl` / `proxy` / `https-proxy` in config files, `NODE_EXTRA_CA_CERTS`, per-package `.npmrc`, Yarn classic `.yarnrc`, global and built-in npmrc, `.env` files, pnpm `include:`
- Never put a secret in a registry URL path or query or in an auth key: debug output, cache keys and the `Referer` header on a redirect can expose it. Credentials are shown as `[redacted]` in debug output

See what was resolved (registry config with credentials redacted, where each came from, and every request URL):

```bash
syncpack update --dry-run --log-levels error,warn,debug
```

#### Failed requests

When a package cannot be looked up, `update` still applies the other updates, then lists each failure after the update table, one line per package sorted by name:

```text
✗ @a/ui: 401 from registry.example.com (auth from /repo/.npmrc)
✗ @b/ui: 500 from registry.example.com (no auth sent)
✗ @c/ui: could not connect to localhost:4873 (no auth sent)
✗ @d/ui: not requested, @d:registry in /repo/.npmrc is not a valid registry url
```

The lines are errors, so `--log-levels` without `error` hides them. `update` exits `1` when a registry answers `401` or `403`; when credentials were not sent (over `http` to a non-local registry, or not a valid header value); or, with `--check`, when every lookup failed (so a registry which is down cannot pass a CI gate). With `--check` the first two apply even when nothing is outdated. Any other failure (`404`, `5xx`, network error, invalid registry URL, a dependency name which cannot be made into a safe URL) is listed without changing the exit code. Before 15.4.0 `update` printed `Failed to fetch <name>` and did not change the exit code.

## Related

- [fix](./fix.md)
- [lint](./lint.md)
