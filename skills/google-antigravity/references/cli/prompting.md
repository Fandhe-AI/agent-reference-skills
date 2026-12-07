---
source: https://antigravity.google/docs/cli/prompting
---

# Prompting and interaction

Primary interaction patterns, multiline composition, session interruption, and media pasting in the Antigravity CLI prompt box.

## Signature / Usage

```text
> Describe your next engineering task here...
```

Submit with Enter. Press Esc to halt an active turn.

## Notes

- Esc is a universal escape: it cancels any active agent turn, closes overlay panels, and returns focus to a clean prompt box.
- Newlines: Shift + Enter or Ctrl + J; on Apple Terminal press Option + Enter (check **Use Option as Meta key** in Terminal Preferences); or end a line with a trailing backslash `\` and press Enter (the backslash is removed and a newline inserted).
- `$EDITOR`: press Ctrl + G in the empty prompt to open your editor (configured via `/config` or `$EDITOR`); saving and exiting imports the buffer back into the prompt.
- Mentions: type `@` to add a file or directory, or start the prompt with `@` and a subagent's name to message that subagent directly. See https://antigravity.google/docs/at-mentions?tab=cli.
- Media: press Ctrl + V (or native paste) to attach clipboard media. Images: PNG, JPEG, GIF, WebP, BMP, TIFF, SVG. Videos: MP4, MOV, WebM, AVI.
- Available on: Antigravity CLI.
- Source: https://antigravity.google/docs/cli/prompting (retrieved 2026-12-07)

## Related

- [reference-keybindings.md](./reference-keybindings.md)
- [settings-and-tips.md](./settings-and-tips.md)
- [conversations.md](./conversations.md)
