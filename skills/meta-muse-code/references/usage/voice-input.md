---
source: https://dev.meta.ai/docs/muse-code/interactive
---

# Voice input

Dictate rather than type. Press `Alt+V` (`option-V` on macOS) to start or stop voice input. Muse Code transcribes your speech into the composer, and `Enter` submits it like any other text.

## Signature / Usage

```
/voice status   # show voice status
/voice debug    # toggle voice diagnostics
```

## Notes

- Voice is enabled by default on macOS, off by default on Linux, and unavailable on Windows.
- `/voice` inspects state only. Turn voice on or off in `/settings`, not with `/voice on`.
- Source: https://dev.meta.ai/docs/muse-code/interactive (retrieved 2026-12-07)

## Related

- [slash-commands.md](./slash-commands.md)
