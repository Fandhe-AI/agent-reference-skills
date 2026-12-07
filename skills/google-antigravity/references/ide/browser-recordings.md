---
source: https://antigravity.google/docs/ide/browser-recordings
---

# Browser recordings

In Antigravity IDE, the browser subagent can record its page interactions as a WebM video. Available on: IDE extensions, Antigravity IDE.

## Signature / Usage

In Antigravity IDE (`v2.6.0+`), the browser subagent runs when you type `/browser` in the Antigravity panel. It drives your own Google Chrome through the Chrome DevTools MCP server (`npx`), so Node.js must be on your `PATH` and Chrome must already be running locally with remote debugging turned on.

When a recording is produced, it's saved as `recording.webm` in the browser subagent's artifacts after the subagent finishes, and the agent lets you know it's available.

```text
/browser
recording.webm
```

## Notes

- When the subagent interacts with a page, such as clicking, typing, or filling in a form, Antigravity IDE can record those actions as a WebM video. Recording isn't guaranteed: sessions that only open pages or take screenshots don't produce a recording, and a session that interacts with a page might not produce one either.
- For setup steps, see the Set up Chrome section of the `/browser` command page (https://antigravity.google/docs/commands/browser#set-up-chrome).
- Source: https://antigravity.google/docs/ide/browser-recordings (retrieved 2026-12-07)

## Related

- [browser](./browser.md)
