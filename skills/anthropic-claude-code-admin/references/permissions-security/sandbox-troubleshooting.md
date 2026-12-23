<!-- source: https://code.claude.com/docs/en/sandbox-troubleshooting.md / last verified: 2026-12-23 -->

# Troubleshoot Bash sandboxing

Fix sandboxed commands that fail, including blocked hosts, git errors and sandbox startup errors. Press `Ctrl+O` to read a failed command's error in the transcript viewer.

## Signature / Usage

Ubuntu: create an AppArmor profile that allows user namespaces for `/usr/bin/bwrap`, then run `sudo systemctl reload apparmor` and restart Claude Code.

```bash
sudo tee /etc/apparmor.d/bwrap > /dev/null <<'EOF'
abi <abi/4.0>,
include <tunables/global>

profile bwrap /usr/bin/bwrap flags=(unconfined) {
  userns,
  include if exists <local/bwrap>
}
EOF
```

## Options / Props

| Symptom | Fix |
| --- | --- |
| `CONNECT tunnel failed, response 403`, `Connection blocked by network allowlist` | Add the host to `sandbox.network.allowedDomains`; for `host is on the deny list` remove it from `deniedDomains` or the `WebFetch` deny rule; `only managed settings can add it` needs an admin |
| `not in this command's allowed_domains` | In auto mode, ask Claude to rerun the command with the host in the command's `allowed_domains` parameter |
| `For AWS STS and IAM the sandbox signs only GetCallerIdentity, because other calls can return credentials it cannot mask` | Add the STS or IAM host named in the message to `injectHosts` on the access key ID's `sandbox.credentials.envVars` entry. The list replaces the default of every allowed host, so include the other hosts the key needs, such as `*.amazonaws.com`. If managed settings mask the key ID, an admin adds the host |
| Git over SSH fails, `Permission denied (publickey)` | Allow the host with no port; check the corporate proxy permits port 22; add the key and `~/.ssh/config` to `filesystem.allowRead` (any sandboxed command can then read that key); use a key file (the agent socket is blocked). If it still fails, remove those `allowRead` entries, then switch to HTTPS or exclude `git fetch *` etc. (excluded git commands can reach any host) |
| `ssh`, `dig`, database clients can't reach an allowed host | They ignore the proxy: add the command to `excludedCommands` |
| Can't reach a server on localhost | macOS: `sandbox.network.allowLocalBinding: true` (opens every localhost port to sandboxed commands); Linux/WSL2: exclude the command |
| `resolved to a loopback address` | Add the IP address and port beside the hostname in `allowedDomains` |
| `gh`, `gcloud`, `terraform` fail TLS verification on macOS | Exclude them (`enableWeakerNetworkIsolation` exists for custom TLS proxies, but can let data leave) |
| `aws`, `vault` report missing credentials | The location is hidden by default: add it to `filesystem.allowRead` (any sandboxed command can then read it), or exclude the command |
| `gcloud`, `az` report missing credentials | Add the commands you need, such as `gcloud projects list` or `az account show`, to `excludedCommands` (they run with your full access) |
| `No private key found` (commits signed with an SSH key file) | Add the private key file to `filesystem.allowRead` (any sandboxed command can then read it) |
| `gpg: signing failed: No secret key` | Commit in your own terminal or approve an unsandboxed retry |
| `jest` hangs | Run `jest --no-watchman` |
| `docker` commands fail | Add a narrow pattern such as `docker compose *` to `excludedCommands` |
| `No usable sandbox!` (Chromium), `cannot clone` (Podman), `unshare: unshare failed` | `--no-sandbox` for Chromium (turns off Chromium's sandbox for web content); exclude Podman commands; see `allowNestedUserNamespaces` (can let code escape the sandbox) |
| `Read-only file system`, `Device or resource busy`, `Operation not permitted` on write | Add the folder to `filesystem.allowWrite` (create it first on Linux); edit protected paths and hidden credential folders outside Claude Code |
| `Sandboxed commands can't write through your symlinked home folder` | Add the real paths beside `~/` entries, deny entries first (v2.1.341+ warns) |
| `unable to unlink old` | Finish the merge or checkout in a terminal outside Claude Code |
| `could not lock config file .git/config` | Run the git command outside Claude Code |
| `Unable to create '…/index.lock'` | Restart at the repository or worktree root |
| Empty read-only files in the project | Run `claude doctor` where the session started and remove the mask files |
| `HEAD`, `objects`, `refs` renamed or deleted | Claude Code guards against folders that look like bare repositories: recreate the entry, or rename the `.claude-sandbox-quarantine-<hex>` folder back after moving `HEAD` |
| `Sandbox not running`, only the **Dependencies** tab | Fix the reason shown, then restart |
| `Ubuntu's AppArmor restriction on user namespaces stops bubblewrap here`, `setting up uid map: Permission denied`, `loopback: Failed RTM_NEWADDR` | Add the AppArmor profile above (skip if managed `sandbox.bwrapPath` points elsewhere) |
| `Can't mount proc on /newroot/proc` | See `sandbox.enableWeakerNestedSandbox` (exposes process information) |
| `sandbox required but unavailable` | Fix the reason; on native Windows or WSL1 use WSL2 |
| `Sandbox is required` | Fix the reason after `but failed to initialize:` or `stopped being available in this session:`, then restart |
| `Sandboxing is disabled for the rest of this session` | Restart Claude Code |
| `Sandbox settings can't be changed here`, `Sandbox settings are overridden by a higher-priority configuration` | A key is set in managed settings or `--settings`; check **Setting sources** in `/status` |
| `Sandboxing needs WSL2` | `wsl --set-version <distribution> 2` |
| `Sandbox settings not changed` | Fix the JSON in `.claude/settings.local.json`, or restart in a writable folder |

## Notes

- Excluded commands run with your access to files and hosts, so keep patterns narrow. Have Claude omit `cd` (and `git -C`) from them, because it can keep the command sandboxed; an `aws` command with `--profile` or an `AWS_PROFILE=` prefix also stays sandboxed under an `aws *` pattern.
- If your organization requires sandboxing, save fixes in `~/.claude/settings.json`; a project's `.claude` settings can be ignored, and locked keys need an admin.
- Startup and mid-session failure: without `failIfUnavailable`, a sandbox that fails to start leaves commands unsandboxed. After `Sandboxing is disabled for the rest of this session`, Claude Code has refused that command and turned sandboxing off, and later commands run unsandboxed. With `failIfUnavailable`, sandboxed commands are refused instead.
- A CA or TLS proxy that sandboxed tools reject: see the `sandbox.enableWeakerNetworkIsolation` setting for custom TLS proxies.
- Running `sudo sysctl -w kernel.apparmor_restrict_unprivileged_userns=0` lifts the Ubuntu restriction for every program until reboot; prefer the profile.
- Don't allow writes to `~/.config/gcloud` or `~/.azure`: a command could leave code there that later runs unsandboxed. For AWS role or SSO profiles, allow writes to `~/.aws/cli/cache` (and `~/.aws/sso/cache`), at the cost that any sandboxed command can replace the cache or plant a symlink.
- On Linux and WSL2, a file written into a hidden folder can be discarded without an error; run login commands outside the sandbox, and note that `git commit -a` can commit a deletion for tracked files there.
- Source: https://code.claude.com/docs/en/sandbox-troubleshooting.md (fetched 2026-12-23)

## Related

- [sandboxing](./sandboxing.md)
- [sandbox-setup](./sandbox-setup.md)
- [sandbox-admin-config](./sandbox-admin-config.md)
