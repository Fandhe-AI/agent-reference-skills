---
source: https://geminicli.com/docs/cli/notifications
---

# Notifications (experimental)

Gemini CLI can send system notifications when a session completes or when it needs your attention, such as waiting for tool approval.

## Signature / Usage

Notifications are disabled by default. Enable them with `/settings` (General category, toggle **Enable Notifications** to **On**) or in `settings.json`:

```json
{
  "general": {
    "enableNotifications": true
  }
}
```

## Options / Props

| Event | Description |
| --- | --- |
| Action required | Triggered when the model is waiting for user input or tool approval. |
| Session complete | Triggered when a session finishes successfully; useful for tracking completion of automated tasks. |

## Notes

- Experimental feature under active development; may need to be enabled under `/settings`.
- Terminal support: the CLI uses the OSC 9 terminal escape sequence, supported by several modern terminals including iTerm2, WezTerm, Ghostty, and Kitty. Otherwise it falls back to a terminal bell (BEL), which most terminals answer with a taskbar flash or system alert sound.
- Particularly useful for long-running tasks or Plan Mode.
- Source: https://geminicli.com/docs/cli/notifications (v0.72.1, retrieved 2026-12-07)

## Related

- [Headless mode](./headless-mode.md)
