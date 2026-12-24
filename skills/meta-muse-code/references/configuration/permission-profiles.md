---
source: https://dev.meta.ai/docs/muse-code/permissions#profiles
---

# Permission profiles

A **permission profile** is the posture a session starts in. New sessions default to **Auto-review**.

## Signature / Usage

Set the profile a session starts in with the `permissions.default_profile` setting in your [settings file](./settings-file.md) (`~/.config/muse/settings.json` by default):

```
permissions.default_profile
```

## Options / Props

| Profile | Description |
|---------|-------------|
| Ask me | You decide every eligible approval request |
| Auto-review | The same access as Ask me, with an automated reviewer deciding eligible approval requests. When the reviewer is unavailable, it falls back to asking you. The reviewer is the approval judge |
| Unrestricted | No approval and no sandbox, with the workspace trusted for the run. Same posture as `--yolo`, so use it only in an already-isolated environment |
| Read-only | The agent can read the workspace but not write files or run side-effecting commands |

## Notes

- The permissions page does not document the accepted values or the JSON shape for `permissions.default_profile`. The changelog (1.4.6), in an entry about `muse serve`, mentions the values `":auto-review"` and `":ask-me"`.
- A profile sets the session's overall posture; the approval mode and approval judge are the finer controls it builds on. Ask me and Auto-review both run in the default `on-request` mode — Ask me sends every eligible approval to you, while Auto-review lets the judge clear the ones it can.
- Muse Code remembers your permission selections and applies them to new sessions. The changelog (1.4.28) gives an exception: choosing Unrestricted applies to the current session only and is no longer saved as the default.
- If a profile has filesystem rules the session can't enforce, such as extra file or home-directory paths, workspace subrules, or deny patterns, Muse Code refuses the profile when you select it and tells you why. To run such a profile read-only instead, set `MUSE_PERMISSION_PROFILE_FAIL_OPEN=1`; Muse Code then shows a warning at startup.
- Source: https://dev.meta.ai/docs/muse-code/permissions (retrieved 2026-12-24)
- Source: https://dev.meta.ai/docs/muse-code/changelog (retrieved 2026-12-24)

## Related

- [Approval modes](./approval-modes.md)
- [Run without guardrails](./run-without-guardrails.md)
- [Settings file](./settings-file.md)
