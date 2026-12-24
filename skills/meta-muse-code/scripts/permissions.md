---
source: https://dev.meta.ai/docs/muse-code/permissions
---

# Permissions

Approval modes, the approval judge, sandbox network control, and running without guardrails.

## Signature / Usage

### Set the approval mode

```bash
muse --approval-mode untrusted
```

Modes: `on-request` (default), `untrusted`, `never`.

### Turn the approval judge off

```bash
muse --approval-judge off
```

### Control sandbox network access

`--sandbox-network <mode>`

Modes: `proxy-only` (default), `restricted`, `unrestricted`.

### Trust the workspace at launch (loads its skills and rules)

`--trust-workspace`

### Skip approval prompts but keep the sandbox

`--disable-approval`

### Skip the sandbox but keep approval

`--disable-sandbox`

> **Warning**: `--disable-sandbox` also removes workspace confinement from the file tools, so `write_file` and `edit_file` can write anywhere on the filesystem, and it forces full network egress, overriding `--sandbox-network`.

### Run with no approval and no sandbox

`--yolo`

> **Warning**: Use `--yolo` only where you already trust both the environment and the code, such as a disposable CI container. Never use it on a workstation with real credentials or infrastructure; it trusts the workspace and loads the checkout's `AGENTS.md`, rules and skills.

### Example of stage-by-stage shell review

```bash
wc -l report.log && echo cleaning && rm -rf report.log
```

> **Warning**: This is the official illustration of a held command: `rm -rf report.log` is classified as dangerous and stops at stage 3 of 3. Running it deletes `report.log`.

### Select a permission profile

`permissions.default_profile`

Set it in your settings file (`~/.config/muse/settings.json` by default). Profiles: Ask me, Auto-review (default), Unrestricted, Read-only.

`MUSE_PERMISSION_PROFILE_FAIL_OPEN=1`

Runs a profile with unenforceable filesystem rules read-only instead of refusing it.

## Notes

- Approval and sandbox are independent layers; disabling one leaves the other in place.
- On Linux the sandbox needs a working bubblewrap; on macOS it uses Seatbelt; on Windows it may show a UAC prompt on first initialization.
- The earlier network mode name `enabled` still works but is deprecated; use `unrestricted`.
- These permissions and sandbox belong to Muse Code and differ from Claude Code permissions, OpenAI Codex approvals and sandbox, and OpenCode permissions.
- Source: https://dev.meta.ai/docs/muse-code/permissions (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [launch-flags.md](./launch-flags.md)
- [headless-ci.md](./headless-ci.md)
- [../references/configuration/permissions-overview.md](../references/configuration/permissions-overview.md)
