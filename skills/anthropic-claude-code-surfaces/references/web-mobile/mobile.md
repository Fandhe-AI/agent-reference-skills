<!-- source: https://code.claude.com/docs/en/mobile.md / last verified: 2026-12-10 -->

# Claude Code on mobile

Start, monitor, and steer Claude Code tasks from your phone with the Claude app for iOS and Android. The app is a client for sessions rather than a place where code runs; it reaches cloud sessions, a local session via Remote Control, or the Desktop app via Dispatch.

## Signature / Usage

```text
# In a Claude Code terminal session, display a QR code to install the app
/mobile
/ios
/android

# Start Remote Control from the terminal
claude remote-control
# or inside an existing session
/remote-control
```

Sign in to the Claude app with the same claude.ai account and organization used for Claude Code. Cloud sessions and Remote Control require a claude.ai account and aren't reachable with an Anthropic Console API key or a third-party provider.

## Options / Props

| Feature | Connects to | When to use |
| --- | --- | --- |
| Claude Code on the web | A cloud session on Anthropic-managed infrastructure | Repo is on GitHub; task should keep running after you close the app |
| Projects | A conversation where Claude coordinates parallel threads of work and reports back; runs in the cloud | A stream of related work rather than one task; see which threads finished or need you |
| Remote Control | A Claude Code session on your computer | Work needs local filesystem, tools, or MCP servers |
| Dispatch | The Desktop app on your computer | Message a task and let Dispatch decide how to run it. Being retired and not available to new users |

## Notes

- If your computer will be off, use cloud sessions or a project; Remote Control and Dispatch require your machine to stay on. If the machine sleeps during a Remote Control session, Claude Code reconnects when it comes back online.
- Start a session on your phone by tapping **Code** in the app or opening claude.ai/code/new. On an iPad, install the same iOS app.
- Remote Control attachments: photos are shown to Claude directly and also saved under `~/.claude/uploads/` (Claude is told the saved path); other files are downloaded to the local machine and passed to Claude as `@` file references.
- Push notifications: when Remote Control is active, Claude can send a push notification when a long-running task finishes or needs a decision; you can also ask in the prompt, such as `notify me when the tests finish`. Two `/config` toggles control it (see the Remote Control docs in the anthropic-claude-code skill).
- Local-only commands such as `/plugin` and `/resume` don't work from the app.
- Mode selection from the app: cloud sessions offer Accept edits / Plan / Auto; Remote Control sessions offer Manual / Accept edits / Plan / Auto. Bypass permissions is unavailable from the app in either case.
- Remote Control itself (requirements, invocation modes, limitations) is documented in the anthropic-claude-code skill.
- Dispatch is being retired and is not available to new users (the 2026-11-14 version of the page listed it as Pro, Max, or Ultra only).
- Claude Code has no separate mobile app: cloud sessions and Remote Control live in the **Code** tab of the Claude app, and Dispatch is a task you message in the app. If the Code tab is missing, your plan or organization may not include these features (see availability by subscription plan in the feature-availability docs). Dispatch sends its own notification when a Code session it spawned finishes or needs approval.
- Source: https://code.claude.com/docs/en/mobile.md (fetched 2026-12-10)

### Start a session from a link

Add parameters to `https://claude.ai/code/new` to open the Claude mobile app's new-session page with values filled in. URL-encode each value, with spaces as `%20` rather than `+`.

```text
https://claude.ai/code/new?repo=acme/web-gateway&mode=plan&q=Find%20why%20the%20deploy%20failed
```

| Parameter | Value |
| --- | --- |
| `q` | Text for the prompt box. The alias `prompt` is also accepted |
| `repo` | A GitHub repository to select, written `owner/name` |
| `branch` | A branch of that repository to select. Requires `repo` |
| `mode` | `plan` selects Plan mode; `code` selects Accept edits mode for a cloud session and Manual mode for a Remote Control session |
| `model` | A model ID such as `claude-sonnet-5-5`; the person's default model doesn't change. Requires the Claude app for iOS 1.261109 or later, or for Android 1.261118 or later |

- The app ignores `model` and keeps the person's default model when they can't choose the linked model in their model picker, their organization sets the model for them, or the linked model supports Auto mode and their default model doesn't.
- On some Android accounts the app also ignores `mode=code` and any linked model that doesn't support Auto mode.
- If the app isn't installed, the link opens in the browser, which reads the prefill parameters for claude.ai/code and ignores `branch`, `mode`, and `model`.

## Related

- [claude-code-on-the-web](./claude-code-on-the-web.md)
- [web-quickstart](./web-quickstart.md)
