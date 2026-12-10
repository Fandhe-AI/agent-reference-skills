# Security

The `security` option in `kubb.config.ts`. It decides which local files and hosts a spec's `$ref` may read. A refused file or host fails the run with `KUBB_ACCESS_REFUSED`.

## Signature / Usage

```ts
import { defineConfig } from 'kubb/config'

export default defineConfig({
  security: {
    read: { allow: ['../shared-schemas'], deny: ['fixtures/private/**'] },
    net: { allow: ['specs.corp.internal'], deny: ['*.example.org'] },
  },
})
```

- The rules apply everywhere Kubb runs, including CI and the Kubb Studio runner
- Without `security`, `kubb generate` / `kubb validate` / `unplugin-kubb` read every file and every host
- The Kubb Studio runner always applies the built-in rules (table below)
- For per-case configuration examples, see "Limit what a spec may read" in the official how-to. For what the Studio runner may do on this machine, see [permissions](./permissions.md)

## Options / Props

### Built-in rules

When you set `security`, Kubb starts from these rules and adds your values.

| Part | Built-in rule |
|------|---------------|
| Files | Inside the project `root`, and the folder of a file `input` |
| Secret files | Always refused (see Secret files below) |
| File endings | `.json`, `.yaml`, `.yml`, `.md` |
| Hosts | Public hosts only |

### read

The local files a `$ref` may read. `false` reads nothing; `true` reads any folder and skips the file-extension check.

| Setting | Default | What it does |
|---------|---------|--------------|
| `read.allow` | `['.']` | The folders or globs (relative to `root`) that a `$ref` file must be in. Entries are added to the project folder |
| `read.deny` | Secret files | Globs that are refused even inside `allow`. Entries are added to the secret list |
| `read.extensions` | `.json`, `.yaml`, `.yml`, `.md` | The extensions a `$ref` file must have. Entries are added to the list |

A glob accepts `*` / `**` / `?` / non-nested `{a,b}` groups. There are no `[abc]` classes and no `!` negation, and matching is case-sensitive. A `deny` pattern without a slash matches the file name in any folder.

### net

The hosts Kubb may request. `false` reaches nowhere; `true` reaches any host.

| Setting | Default | What it does |
|---------|---------|--------------|
| `net.public` | `true` | Allows hosts whose addresses are all public. With `false`, only hosts in `allow` |
| `net.allow` | `[]` | Hosts that are always allowed (private ones too): `host` / `*.host` / `host:port` / an IP address |
| `net.deny` | `[]` | Hosts that are always refused. Takes precedence over `allow` |
| `net.proxy` | `false` | Send through HTTP_PROXY / HTTPS_PROXY (see Proxy below) |
| `net.transport` | `nodeTransport` | The code that opens a connection |

`localhost`, private network addresses and cloud metadata addresses are not public. Every redirect is checked with the same rules.

### Secret files

Files that are always refused, even with `read: true`:

- `.env` and `.env.*`
- Keys and certificates: `*.crt`, `*.pem`, `*.key`, `*.p12`, `*.pfx`, `*.cer`, `*.der`
- `.npmrc`, `.netrc`, `auth.json`, `token.json`, `kubeconfig*`
- `credentials*.json`, `credentials*.yaml`, `credentials*.yml`, `service-account*.json`
- `secret.*` and `secrets.*`
- `*.tfstate`, `*.tfvars`, `*.tfvars.json`
- Everything under `.git` / `.ssh` / `.aws` / `.kube` / `.gnupg` / `.docker` / `.kubb`

## Notes

- Source: https://kubb.dev/docs/5.x/reference/security (kubb@5.40.0, docs/5.x/reference/security.md, retrieved 2026-12-10)
- Migration (5.20 → 5.40): `security` was added in 5.29.0 (#4842). `kubb studio --allow-file-refs` was removed in the same release; use `security: { read: { allow: [...] } }` instead (changelog v5.29.0)
- Source inconsistency: the official page for [configuration](./configuration.md) writes the type of `security` only up to `{ allow?: string[]; deny?: string[] }` for each of `read` / `net`, but this page and the `@kubb/core` 5.40.0 type definitions (`SecurityRead` / `SecurityNet` in `dist/index.d.ts`) also have `read.extensions`, `net.public`, `net.proxy` and `net.transport`. The tables on this page match the type definitions. For `net.allow`, the type comment lists only `host` / `*.host` / `host:port`; "an IP address" on this page is not in the type comment

### The input

The config's `input` can always be read.

- The folder of a file input is readable
- Every URL on the origin of a URL input is allowed
- The host of a git input is allowed. A git repository on a host that the `net` rules refuse is not fetched

### Different rules per environment

The config is TypeScript, so the rules can differ by environment:

```ts
import { defineConfig } from 'kubb/config'

export default defineConfig({
  security: {
    // No network on a CI runner.
    net: process.env.CI ? false : { allow: ['specs.corp.internal'] },
  },
})
```

### Proxy

With `net.proxy: true`, requests go through HTTP_PROXY / HTTPS_PROXY. The proxy makes the connection, so Kubb checks only the host name.

A host listed in NO_PROXY is connected to directly, and its address is checked. Entries are `host` / `.host` / `host:port` / `*`. An address range such as `10.0.0.0/8` does not match.

### Kubb Studio

| Run | Files it reads | What the `security` option can do |
|-----|----------------|-----------------------------------|
| A self-hosted Kubb Studio runner | The built-in rules | Open and close |
| A hosted Kubb Studio runner | Only the repository of a git input | Only close |

- "Only close" means deny lists, `false` and `net.public: false` take effect, while `allow` lists and `true` do not
- Studio cannot change the `security` option with any permission ([permissions](./permissions.md))

## Related

- [configuration](./configuration.md)
- [diagnostics](./diagnostics.md)
- [permissions](./permissions.md)
