---
source: https://antigravity.google/docs/mobile/workflows
---

# Mobile workflows and UI

Available on: Antigravity Mobile

## Signature / Usage

Antigravity Mobile adapts the desktop Antigravity agent dashboard into native **Android Material 3** and **iOS 26** interfaces—optimized for single-hand triage on phones and two-pane side-by-side review on unfolded Android foldables, Android tablets, iPhone Duo, and iPad.

Use the tabs below to see how each core workflow behaves on mobile.

Snippet taken from https://antigravity.google/docs/mobile/workflows (inline code spans of the page, verbatim; the page itself has no fenced code):

```text
4/5
5/5 steps
http://localhost:<port>
browser
2.40.0+
1.5.28+
antigravity.google.com
/r/
/remote/
antigravity.google
600dp+
localhost
```

## Options / Props

### Core mobile workflows

#### Remote Agents

##### Run autonomous tasks remotely

When you select **Remote** in the composer scope bar, your session executes inside an isolated, Google-managed cloud sandbox ([Remote Agents](https://antigravity.google/docs/remote-agents/?tab=mobile)).

- **Always-on background execution**: Lock your phone, switch apps, or step onto a flight—the agent keeps running and syncs every step back to your dashboard.
- **GitHub repositories and standalone runs**: On personal Google Accounts, connect GitHub with in-app OAuth to create a project (**From GitHub repo…**) and pick your target branch (GitHub repository connections aren’t available on Google Workspace accounts; see [Remote Agents availability](https://antigravity.google/docs/remote-agents#availability)). You can also start a standalone run without a project (**No project**, or **Empty project** in Android’s project picker) or continue existing remote projects. (Google Drive pickers and persistent project file uploads are configured on desktop or web.)
- **Models, thinking effort, and permissions**: Pick from supported frontier models (including plan-eligible preset **Orchestrator** variants), tune thinking effort (Low, Medium, High, Extra, or Max where supported), and set your **Remote** permission preset (**Request review** / **Request Review** or **Turbo**) per conversation or under **Settings > Permissions** (new **Remote** conversations default to **Turbo**, with the inherited option badged **From settings**). Custom **Orchestrator** planner and effort controls—and the **Auto** permission preset where supported on the host—are available on paired Remote Control sessions.
- **Attachments**: Attach up to 10 files or photos per turn (up to 8 MiB each on **Remote**; up to 20 MiB each on paired Remote Control hosts; 80 MiB total per turn; inline remote attachments support text, code, and images—plus PDFs where enabled—and exclude audio, video, and archives).
- **Step checklists, live previews, scheduled-task consent, and control**: Follow progress in the expandable step checklist above the composer (for example, `4/5` to `5/5 steps` checked off live), open interactive HTML pages and SVG previews directly in the app (**Preview** and **Code**), preview `http://localhost:<port>` servers started by the agent, and tap **Watch live** on a running `browser` subagent card to view live frames. When asking a remote agent to run a scheduled task while you are offline, authorize one-time offline access inline (**Connect** and **Retry**), or tap **Stop** anytime to redirect the run.

#### Remote Control

##### Steer your local workstation from mobile

When you enable [Remote Control](https://antigravity.google/docs/remote-control/?tab=mobile) in the desktop Antigravity App (`2.40.0+` for work accounts), Googlebook, or CLI (`1.5.28+` for work accounts), your paired computers appear alongside **Remote** in the **Devices** sheet:

- **Encrypted WebRTC transport and live host states**: Immediately see whether each workstation is **Connected · Direct** (peer-to-peer on your local network), **Connected · Relayed**, **Available** (online on standby when more than two computers are active, connecting on demand), **Connecting…**, **Reconnecting…**, **Locked**, or **Offline**, filter your Home dashboard from the **All devices** picker beside the Antigravity mark (**All devices**, **Remote**, any paired computer, or **Connect a Computer…**, remembered per account), and get an inline notice if a conversation is also open in another app on the host.
- **Biometric and screen-lock security**: Remote Control sessions are protected by default by Android biometrics or device screen lock on Android and by Face ID, Touch ID (on iPhone Duo), or passcode on iOS and iPadOS. You can toggle **Require authentication** per Google Account under **Settings > Connected machines** (Android) or **Settings > Connected Machines** (iOS and iPadOS); turning it off requires a fresh biometric, passcode, or screen-lock check.
- **Built-in QR scanner and instant handoff links**: Scan the host QR code directly inside Antigravity Mobile—or open an `antigravity.google.com` `/r/` or `/remote/` link via Android App Links or iOS Universal Links (the in-app parser also accepts `antigravity.google` links)—to jump straight into that live Remote Control session.
- **Native repository, folder, branch, and worktree picker**: Pick any local repository on the host machine, select **Clone from GitHub…** or **Open Folder…** (including **New Folder**), switch branches, or create an isolated Git worktree from the mobile bottom sheet.
- **Live browser takeover and localhost preview**: Tap **Watch live** on a running `browser` subagent card to watch frames in real time and tap **Take control** / **Hand back** (Android) or **Take Control** / **Hand Back** (iOS and iPadOS) to tap, navigate, or sign in interactively on your paired workstation. Tapping `http://localhost:<port>` links opens an isolated in-app web preview (WebSockets and SSE are not supported).

#### Approvals

##### Unblock agents safely from anywhere

Instead of digging through chat history, Antigravity Mobile surfaces pending decisions through your dashboard, lock-screen alerts, and interactive approval cards:

- **Live dashboard triage**: Open **View options** (badged whenever a run awaits you) to filter by **Needs you** or **Archived** and toggle **Group by** (**Status** — **Pinned**, **Unread**, **Running**, **Idle** — or **Project**), plus instant client-side search by title or project.
- **Granular approval cards**: Approve or deny terminal commands, file access, tool invocations, and external browser URLs with action-scoped choices: **Allow** (or **Allow once**), **Allow for this conversation**, and confirmed **Always allow** (iOS and iPadOS) / **Allow always** (Android) where offered, plus **Deny** or **Deny with instructions…**. You can also answer multi-choice clarifying questions inline; on Android, sending a message from the main composer skips a pending question with your reply, and inline plan cards offer a one-tap **Proceed** button that approves and submits queued artifact comments.
- **Private push alerts**: Separate **Needs you** and **Finished runs** channels redact sensitive details on locked screens. On Android, notifications bundle into a single group, and you can answer clarifying questions directly from the notification shade or pop active threads into floating **Bubbles**.

#### Diffs and files

##### Inspect diffs, artifacts, and subagents

Antigravity Mobile includes native viewers built for reading deliverables cleanly on small and large screens alike:

- **Review Changes unified diff viewer**: Inspect added and removed lines per file across the current turn, or tap **View File** on an expanded file card to open the full workspace file. On unfolded Android foldables and Android tablets (`600dp+`), unfolded iPhone Duo, and iPad, the diff viewer opens in a side-by-side inspector pane alongside the live conversation, and you can collapse or hide the sidebar anytime for full-screen reading.
- **Interactive HTML and `localhost` previews**: Tap generated `.html` or `.svg` files and page artifacts to run self-contained apps, dashboards, and diagrams directly inside a state-preserving sandboxed viewer with **Preview** and **Code** modes, interact with inline HTML embeds in the thread, or open `http://localhost:<port>` links in an isolated in-app preview.
- **Rich artifacts and native viewers**: Read formatted Markdown, syntax-highlighted code blocks, LaTeX math, carousels, inline PDFs (Jetpack PDF on Android; PDFKit on iOS), inline video playback, and zoomable images—then export via native **Save** or **Share**.
- **Inline artifact comments and Quote**: Select passages inside Markdown artifacts to add numbered inline **Comments** (queued into a review or toggled to **Send right away**), or select text in an agent response and tap **Quote** to stage the passage above the composer. (For inline diff line comments, open the synced conversation in the desktop [Antigravity App](https://antigravity.google/docs/review-changes/?tab=mobile).)
- **Subagents, Swarm, and live browser frames**: Track running or waiting child agents from the persistent status pill above the composer (for example, **1 subagent running**, **1 subagent waiting** on iOS, or **1 subagent needs approval** on Android), open **Subagents** from the conversation overflow menu to browse **Active** and **Previous** subagents, or tap any inline subagent card to inspect its read-only transcript and tap **Stop** to interrupt it. From Swarm coordinator messages, open the **Swarm** sheet to view board posts and jump into workers; on running `browser` subagent cards, tap **Watch live** to stream frames (or take interactive control on a Remote Control host).

#### Plugins

##### Browse and authorize plugins on the go

Open **Settings > Manage plugins** (Android) or **Settings > Plugins** (iOS and iPadOS) to discover and connect integrations—including **Google Workspace**, **GitHub**, **Build with Google** (plus **Google Cloud: Antigravity Apps** on **Remote** for Google AI Pro and Google AI Ultra personal accounts), and partner plugins such as **Linear**, **Notion**, and **Sentry**—for **Remote** (**Remote plugins** / **Remote Plugins**) or any paired Remote Control computer (**`<Computer> plugins`** / **`<Computer> Plugins`**). On **Remote**, OAuth Marketplace plugins (including Google Workspace apps and GitHub) are available on personal Google Accounts only (see [Remote Agents availability](https://antigravity.google/docs/remote-agents#availability)).

- **Browse and Installed tabs across environments**: Switch between **Remote** and paired computers, see which plugins are **Connected**, **Installed**, or flagged **Needs reconnect**, toggle installed plugins on or off, and expand shelves on Android with **See more** and **See less**. Inline plugin cards inside a Remote Control conversation connect and install directly on that paired computer (with an explicit confirmation prompt on Android before installing a plugin or skill on the host) and resume the turn once ready.
- **In-app OAuth and credential sign-in**: Authorize, reconnect, or manage multiple accounts via secure system browser sheets (Chrome Custom Tabs on Android; `ASWebAuthenticationSession` on iOS), including paste-code OAuth and API-key or HTTP Basic credential sign-in where a plugin requires it.

### Input, slash commands, mentions, and dictation

- **Slash commands, skills, workflows, and MCP prompts**: Type `/` in the mobile composer to trigger slash commands, installed [Skills](https://antigravity.google/docs/skills/), workflows, and (on Remote Control sessions) MCP prompts synced from your account or host.
- **Context `@` mentions**: Type `@` in the composer on both **Android** and **iOS** to mention files, folders, past conversations, and rules.
- **Built-in voice dictation vs. Live Voice**:
  - Both **Android** and **iOS / iPadOS** include a built-in microphone dictation button inside the composer for hands-free prompt capture (tapping **Send** while recording automatically finalizes active speech). Android also adds a **Voice run** Quick Settings tile for starting dictated runs from anywhere.
  - Two-way real-time [Voice mode](https://antigravity.google/docs/voice-mode/) (Gemini Live) is not supported on mobile.

### Platform highlights: Android vs. iOS

Both apps deliver the same core agent dashboard, cloud agents, biometric-secured Remote Control, built-in QR scanner, approvals, inline Markdown artifact comments, diffs, Swarm sheet, live browser streaming, localhost previews, `@` mentions, voice dictation, and Plugin Marketplace, while leaning into native OS strengths on each platform:

| Platform capability | Android (14+) | iOS and iPadOS (26+) |
| --- | --- | --- |
| **Appearance** | Material 3 UI with system, light, and dark themes plus Full color, Zenith, and Graphite app-logo finishes | iOS 26 UI with system, light, and dark themes plus Full color, Zenith, and Graphite app-logo finishes |
| **Large-screen split view** | Draggable two-pane split on unfolded foldables (hinge-aware, such as Pixel Fold) and Android tablets (`600dp+`) | Two-pane sidebar and conversation or diff inspector on iPad and unfolded iPhone Duo |
| **Multitasking and shortcuts** | Floating Android Bubbles, **New run** and **Voice run** Quick Settings tiles, and launcher shortcuts | Separate **Needs you** and **Finished runs** push alerts, Universal Links (`/r/`, `/remote/`), and `antigravity://` links |
| **Security and capture** | Biometric or screen-lock host unlock, App Links, inline notification replies, Share sheet, and **Ask Antigravity** | Face ID, Touch ID (iPhone Duo), or passcode host unlock, redacted lock-screen alerts, and in-app QR scanner |
| **Media and composer** | Inline PDF and video playback, one-tap **Proceed** on plans, voice dictation, `@` mentions, `/` menu, and **Quote** | Inline PDF and video playback, voice dictation, `@` mentions, `/` menu, and **Quote** |

### Troubleshooting

| Symptom | What to do |
| --- | --- |
| **Paired computer shows Offline** | Confirm the desktop Antigravity App (`2.40.0+` for work accounts), Googlebook, or CLI (`1.5.28+` for work accounts) is awake, online, signed in with the same Google Account, and has Remote Control enabled (including in the [Gemini Admin Console](https://antigravity.google/docs/business/gemini-admin-console#remote-features) for work accounts). |
| **Paired computer shows Locked** | Tap the computer and authenticate with biometrics, Face ID, Touch ID, passcode, or device screen lock (controlled by **Require authentication** under **Settings > Connected machines** / **Connected Machines**). |
| **Paired computer shows Available** | When more than two paired computers are online, standby hosts appear as **Available**—tap the host to connect on demand over WebRTC. |
| **Plugin shows Needs reconnect** | Open **Settings > Manage plugins** (Android) or **Settings > Plugins** (iOS and iPadOS), select **Remote** or the paired computer, and reconnect via OAuth or credentials. |
| **Remote run unavailable or asks to verify** | Confirm you are signed in with a [supported account](https://antigravity.google/docs/mobile/overview/#eligibility) (including **Hosted remote agents** enabled for Google Workspace accounts), complete any in-app verification prompt, or check usage and subscription status under **Settings**; otherwise select a paired Remote Control computer. |
| **Local preview lacks live reload** | Isolated `http://localhost:<port>` previews support standard HTTP requests and do not proxy WebSockets or Server-Sent Events (SSE); reload the preview or open the host browser for live sockets. |

## Notes

- Images, videos and navigation link lists of the source page are not included.
- Source: https://antigravity.google/docs/mobile/workflows (`.md` twin, retrieved 2026-12-26)

## Related

- [README](./README.md)
