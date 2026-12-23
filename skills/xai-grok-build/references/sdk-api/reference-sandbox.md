---
source: https://docs.grok.com/build/agents-window/reference/sandbox
---

# sandbox.json Reference

Configure sandbox behavior (network access, filesystem paths and more) with a `sandbox.json` file. This page covers the Agents Window; the Terminal UI uses the `[sandbox]` section of `config.toml`.

## Signature / Usage

```text
per-user  <  per-repo  <  team-admin  <  hardcoded
(lowest)                                (highest)
```

```json
{
  "networkPolicy": {
    "default": "deny",
    "allow": [
      "registry.npmjs.org",
      "pypi.org",
      "*.githubusercontent.com"
    ]
  }
}
```

```json
{
  "networkPolicy": {
    "default": "allow"
  }
}
```

```json
{
  "networkPolicy": {
    "default": "deny",
    "allow": [
      "registry.npmjs.org",
      "registry.yarnpkg.com",
      "pypi.org",
      "files.pythonhosted.org",
      "*.docker.io",
      "ghcr.io",
      "*.googleapis.com"
    ],
    "deny": [
      "*.internal.corp.example.com"
    ]
  },
  "additionalReadwritePaths": [
    "/home/me/.docker"
  ],
  "additionalReadonlyPaths": [
    "/opt/shared/design-tokens"
  ],
  "enableSharedBuildCache": true
}
```

## Options / Props

| Location | Scope | Priority |
| --- | --- | --- |
| `~/.cursor/sandbox.json` | All workspaces (per-user) | Lower |
| `<workspace>/.cursor/sandbox.json` | Single workspace (per-repo) | Higher |

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `type` | string | `"workspace_readwrite"` | `"workspace_readwrite"` gives read/write access in the workspace; `"workspace_readonly"` restricts to read-only; `"insecure_none"` disables the sandbox entirely. |
| `additionalReadwritePaths` | `string[]` | `[]` | Extra paths the agent can read and write. Only applies when `type` is `"workspace_readwrite"`. |
| `additionalReadonlyPaths` | `string[]` | `[]` | Extra paths the agent can read. |
| `readBoundary` | `"workspace"` \| `"system"` | `"system"` | Read access mode. `"workspace"` asks before the agent reads files outside the workspace and limits what sandboxed commands can read. Requires Grok Build 3.23 or later. |
| `additionalReadPaths` | `string[]` | `[]` | Read Allowlist paths and globs readable outside the workspace. Only applies when `readBoundary` is `"workspace"`. |
| `disableTmpWrite` | `boolean` | `false` | When `true`, removes default write access to `/tmp` and system temp directories. |
| `privateTmp` | `boolean` | `false` | Linux only. `/tmp` inside sandboxed commands becomes the workspace's own temporary folder. Only applies when `readBoundary` is `"workspace"` and `disableTmpWrite` is off. Requires `cursor-agent` v2026.11.17 or later, or Grok Build 3.32 or later in the Agents Window (first on the Nightly channel). |
| `enableSharedBuildCache` | `boolean` | `false` | Redirects build-tool caches (npm, cargo, pip, etc.) to a shared tmpdir shared by sandboxed and unsandboxed commands. |
| `networkPolicy.default` | `"allow"` \| `"deny"` | `"deny"` | Action when no allow/deny rule matches. |
| `networkPolicy.allow` | `string[]` | `[]` | Patterns to allow: exact domains, wildcards, CIDR. |
| `networkPolicy.deny` | `string[]` | `[]` | Patterns to deny. Highest priority; blocks even if also in `allow`. |

### Network pattern syntax

| Format | Example | Matches |
| --- | --- | --- |
| Exact domain | `"registry.npmjs.org"` | That exact host |
| Wildcard | `"*.example.com"` | Any subdomain of `example.com`, including `example.com` itself |
| CIDR | `"10.0.0.0/8"` | Any IP in that range |

## Notes

- Both files are optional and merged, per-repo winning. Enterprise team-admin policies and Grok Build's hardcoded rules layer on top and cannot be weakened. Grok Build Nightly reads the per-user file from `~/.cursor-nightly/sandbox.json`; the legacy CLI (`cursor-agent`) always reads `~/.cursor/sandbox.json`; the per-repo file works in every build.
- Network rules: deny beats allow; private/RFC 1918 addresses (`10.x`, `172.16.x`, `192.168.x`, `127.x`), cloud metadata (`169.254.169.254`) and IPv6 private ranges (`::1`, `fe80::/10`, `fc00::/7`) are blocked by default to prevent SSRF; URL paths are ignored.
- Merge rules: paths are unioned; `readBoundary` per-repo replaces per-user (a team-admin `"workspace"` policy applies to everyone); `additionalReadPaths` per-repo replaces per-user, then the admin Read Allowlist is added (only the admin list if the admin turns off user extensions); network allow lists unioned unless a team-admin allowlist replaces the union; deny lists always unioned; `networkPolicy.default` `"deny"` wins; restrictive booleans (`disableTmpWrite`, `networkPolicyStrict`) `true` wins; `privateTmp` per-repo replaces per-user.
- Always write-protected paths: `.cursor/*.json`, `.cursor/**/*.json`, `.cursor/.workspace-trusted`, `.claude/*.json`, `.claude/**/*.json`, `.vscode/**`, `.code-workspace`, `.git/hooks/**`, `.git/config`, `.git/info/attributes`, `.cursorignore`. Writable `.cursor` subdirectories: `rules/`, `commands/`, `worktrees/`, `skills/`, `agents/`. SSL certificate paths and `~/.ssh` are readable when `readBoundary` is `"system"`; with `"workspace"` only certificate stores and `~/.ssh/known_hosts`.
- Temporary files: with `readBoundary: "workspace"` and `disableTmpWrite` off, each workspace gets a scratch folder `cursor-sandbox-<workspace>` in `$TMPDIR` (or `/tmp`); inside sandboxed commands `$TMPDIR` points to its `tmp/` subfolder, and with `privateTmp` on that folder appears as `/tmp`. There is no scratch folder for the `"system"` boundary or on Windows. The scratch folders must be real, owned by you, and not group/other writable. `privateTmp` is skipped, with a `sandbox: privateTmp not applied: <reason>` message on stderr, when `TMPDIR` is a folder inside `/tmp`, or when the workspace, an `additionalReadwritePaths` entry, or the main repository of a linked Git worktree is `/tmp`, contains `/tmp`, or is inside `/tmp`. With `privateTmp` on, `additionalReadPaths` and `additionalReadonlyPaths` entries inside the host `/tmp` are hidden. A `TMPDIR` inside the workspace shows up in `git status`; add it to `.gitignore`.
- Grok Build injects environment variables into sandboxed processes, including `CURSOR_SANDBOX`, `CURSOR_ORIG_UID`, and `CURSOR_ORIG_GID`.
- Grok Build's own sandbox configuration, distinct from the Claude Code sandbox (anthropic-claude-code-admin), OpenAI Codex sandbox (openai-codex) and OpenCode permissions (opencode-usage).
- Source: https://docs.grok.com/build/agents-window/reference/sandbox (retrieved 2026-12-07; product naming re-checked against the source 2026-12-10)

## Related

- [permissions.json reference](./reference-permissions.md)
- [Cloud agents: TypeScript SDK safety](./typescript-safety.md)
