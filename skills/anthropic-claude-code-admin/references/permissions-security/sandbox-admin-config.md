<!-- source: https://code.claude.com/docs/en/sandbox-admin-config.md / last verified: 2026-12-23 -->

# Require Bash sandboxing for your organization

Require Bash sandboxing with managed settings, limit which settings developers and repositories can change, and test the policy.

## Signature / Usage

Example policy (replace hosts and credential entries with your own):

```json
{
  "sandbox": {
    "enabled": true,
    "failIfUnavailable": true,
    "allowUnsandboxedCommands": false,
    "autoAllowBashIfSandboxed": false,
    "enableWeakerNestedSandbox": false,
    "enableWeakerNetworkIsolation": false,
    "allowAppleEvents": false,
    "allowNestedUserNamespaces": false,
    "allowNewRepositories": false,
    "filesystem": { "disabled": false },
    "network": {
      "allowManagedDomainsOnly": true,
      "allowedDomains": ["git.example.com", "packages.example.com"],
      "allowAllUnixSockets": false,
      "allowLocalBinding": false
    },
    "credentials": {
      "files": [
        { "path": "~/.aws/credentials", "mode": "deny" },
        { "path": "~/.ssh", "mode": "deny" }
      ],
      "envVars": [{ "name": "GITHUB_TOKEN", "mode": "deny" }]
    }
  }
}
```

## Options / Props

What each key in the example policy does:

| Key | Result |
| --- | --- |
| `enabled` | Turns sandboxing on; the managed value wins over developer values |
| `failIfUnavailable` | Claude Code exits when sandboxing fails its startup check, and refuses sandboxed commands if it fails later (excluded and `!` commands can still run) |
| `allowUnsandboxedCommands` | Ignores Claude's requests to run a command unsandboxed |
| `autoAllowBashIfSandboxed` | Sandboxed commands follow permission rules and mode; `true` turns on auto-allow |
| `network.allowManagedDomainsOnly`, `network.allowedDomains` | The proxy refuses hosts you have not allowed, including hosts Claude names in auto mode |
| `credentials` | Blocks reads of the listed paths and removes the listed variables (denying `~/.ssh` can break git over SSH) |

Locking developer settings (keys relative to `sandbox`):

| Setting | Lock in managed settings |
| --- | --- |
| `network.allowedDomains`, `WebFetch(domain:...)` allow rules, `network.httpProxyPort`, `network.socksProxyPort` | `network.allowManagedDomainsOnly: true` |
| `filesystem.allowRead` | `filesystem.allowManagedReadPathsOnly: true` |
| `credentials.preset` | `"standard"` (v2.1.341+; developers can still open a hidden location, for example with `allowRead`; some Claude Desktop sessions ignore the key, so add managed `deny` entries for the locations to hide there) |
| `filesystem.disabled`, `enableWeakerNestedSandbox`, `enableWeakerNetworkIsolation`, `allowAppleEvents`, `allowNestedUserNamespaces`, `allowNewRepositories`, `network.allowAllUnixSockets`, `network.allowLocalBinding` | `false` |

Developers can still add entries to `excludedCommands`, `filesystem.allowWrite`, `filesystem.ask`, `network.allowUnixSockets`, `network.allowMachLookup` and `ignoreViolations`, and add write paths with `Edit` allow rules, `permissions.additionalDirectories` and `--add-dir`.

## Notes

- Sandboxing is not a security boundary. Some tools and commands run unsandboxed under the policy, and developers can exclude more commands with `excludedCommands`.
- A path in `network.allowUnixSockets` can grant broad access: allowing `/var/run/docker.sock`, for example, lets a sandboxed command control the Docker daemon.
- Linux and WSL2 need `bubblewrap` and `socat`; on Ubuntu check whether an AppArmor profile is needed ([troubleshooting](./sandbox-troubleshooting.md)).
- Windows: set `wslInheritsWindowsSettings` to `true` (HKLM or the Windows managed settings file) so WSL2 reads the policy. With `enabled` and `failIfUnavailable`, Claude Code exits on native Windows: move developers to WSL2, or deliver the policy through MDM or `managed-settings.json` to macOS and Linux only. With `failIfUnavailable` off, native Windows runs Bash unsandboxed, and PowerShell commands don't run when `allowUnsandboxedCommands` is `false` (apart from some excluded commands).
- On Claude Desktop v5.1231.0+ the example policy also turns off the iOS Simulator tools; `allowMobileSimulatorToolsOutsideSandbox` keeps them, and builds started with them run unsandboxed.
- Corporate proxy: set `HTTPS_PROXY` / `HTTP_PROXY` to an `http://` or `https://` URL; the sandbox proxy filters hosts and forwards allowed traffic through it.
- Test on one computer per platform: `/status` should list `Enterprise managed settings` under `Setting sources`; from a project folder other than your home folder, run `claude --permission-mode manual`, ask Claude to run `touch ~/sandbox-probe`, approve it, and confirm it fails with `Read-only file system` (Linux, WSL2) or `Operation not permitted` (macOS).
- Repository loosening (v2.1.285+): with `sandbox.enabled: true` plus `allowManagedDomainsOnly: true` or `allowUnsandboxedCommands: false` in managed settings (the latter can also come from `--settings` unless managed settings set `true`), Claude Code ignores these entries from `.claude/settings.json` and `.claude/settings.local.json`: list entries of `excludedCommands`, `ignoreViolations`, `allowedDomains`, `allowUnixSockets`, `allowMachLookup`; proxy ports; write paths from `allowWrite`, `Edit` allow rules and `additionalDirectories`; `WebFetch` allow rule hosts; `true` for `enableWeakerNestedSandbox`, `enableWeakerNetworkIsolation`, `allowAllUnixSockets`, `allowLocalBinding`; `false` for `enabled` / `failIfUnavailable` when user settings say `true`; `allowRead` network paths, wildcard paths other than a trailing `/**`, and paths under a denied path. Repository deny entries and `autoAllowBashIfSandboxed` still apply.
- Locks that apply without an admin-required sandbox (v2.1.285+; carried over from earlier fetches, not found on the live sandbox pages as of 2026-12-23): the repository's other sandbox settings still apply.

| Setting (where set) | Ignored in a repository's settings |
|---|---|
| `network.deniedDomains` or a `WebFetch(domain:...)` deny rule (managed, `--settings`) | `httpProxyPort`, `socksProxyPort` |
| `network.strictAllowlist` (managed, `--settings`, user) | proxy ports, `allowedDomains`, `WebFetch(domain:...)` allow rules |
| `filesystem.denyRead`, a `Read(...)` deny rule, or a `credentials.files` entry (managed, `--settings`) | An `allowRead` / `allowWrite` / `Edit(...)` allow / `additionalDirectories` entry at or under a path denied for reads, or a glob that could match one |

- Custom proxy ports (`httpProxyPort` / `socksProxyPort`): with `allowManagedDomainsOnly` only managed settings can set one; when admin-required or a narrower network lock applies, managed, `--settings`, and user settings; otherwise any settings file. Before v2.1.285 any file could set a port. Once a port applies, your proxy must filter everything sent to it (`allowedDomains`, `strictAllowlist`, prompts and the local-address check stop applying to that traffic).
- Before v2.1.285 (v2.1.282-284) only a repository's `excludedCommands` were ignored under an admin-required sandbox. `allowAppleEvents` can't be turned on by a repository, and `allowManagedReadPathsOnly` / `allowManagedDomainsOnly` lock array keys to managed values; other array keys merge across scopes.
- Separate controls for unsandboxed tools: `Read` deny rules for file tools, `allowManagedHooksOnly` for hooks, managed MCP for local MCP servers.
- Excluded commands and `!` commands can reach the developer's files, credentials and hosts. A session in an Anthropic-hosted environment can start with sandboxing dependencies missing and then runs without your `sandbox` rules.
- v2.1.345 (changelog only; not on the live page as of 2026-12-23): added the managed setting `sandbox.allowManagedExcludedCommandsOnly` so that only admins can exclude commands.
- v2.1.352 (changelog only; not on the live page as of 2026-12-23): added `sandbox.network.allowLocalPorts` to let sandboxed commands on macOS connect to specific localhost ports.
- Managed `sandbox` settings with an invalid value are no longer ignored and can restrict commands or stop startup (v2.1.283+, noted in the v2.1.345 changelog); `claude doctor` lists most such values.
- Source: https://code.claude.com/docs/en/sandbox-admin-config.md, https://code.claude.com/docs/en/settings-reference.md, https://code.claude.com/docs/en/changelog.md (2.1.345, 2.1.352) (fetched 2026-12-23)

## Related

- [sandboxing](./sandboxing.md)
- [sandbox-reference](./sandbox-reference.md)
- [managed-settings](../enterprise-setup/managed-settings.md)
