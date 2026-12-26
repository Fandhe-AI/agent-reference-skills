---
source: https://antigravity.google/docs/mobile/overview
---

# Antigravity Mobile overview

**Antigravity Mobile** brings the Antigravity agent dashboard to native **Android**, **iOS**, and **iPadOS** apps so you can start, monitor, steer, and approve agentic work from anywhere.

## Signature / Usage

Unlike chat-only mobile assistants that drop you onto a blank thread, Antigravity Mobile opens directly to your live dashboard grouped by **Status** (**Pinned**, **Unread**, **Running**, **Idle**) or **Project**, with a badged **View options** menu for **Needs you** and **Archived** filters so finished deliverables and pending approvals stay easy to reach.

Narrated walkthrough of Antigravity Mobile across Android (Pixel 11 Pro and Pixel 11 Pro Fold) and iOS and iPadOS (iPhone 18 Pro, unfolded iPhone Duo, and iPad Pro)—covering live cloud runs, the Devices switcher for Remote Control, Review Changes diffs, interactive previews, adaptive split view, and plugins. The video has sound.

Snippet taken from https://antigravity.google/docs/mobile/overview (inline code spans of the page, verbatim; the page itself has no fenced code):

```text
com.google.android.apps.antigravity
2.40.0+
1.5.28+
localhost
.cloud.run
/r/
/remote/
600dp+
@
/
```

## Options / Props

### Supported devices, OS versions, and plans

| Category | Supported | Notes |
| --- | --- | --- |
| **Android** | Android phones, foldables, and tablets (**Android 14 / API 34 or later**) | Distributed via Google Play (`com.google.android.apps.antigravity`), which automatically serves Android phones, foldables, and tablets as well as Googlebook desktop by form factor. |
| **iOS and iPadOS** | iPhone, iPhone Duo, and iPad (**iOS 26 / iPadOS 26 or later**) | Native SwiftUI experience on the Apple App Store, including adaptive split-view layouts on iPad and unfolded iPhone Duo. |
| **Google Account** | Personal Google Accounts and eligible Google Workspace accounts (Android, iOS, and iPadOS) | Supports personal Google Accounts plus eligible [Gemini Team](https://antigravity.google/docs/teams) and [Google Workspace pay-as-you-go](https://antigravity.google/docs/workspace#pay-as-you-go-eligibility) accounts with remote features enabled in the [Gemini Admin Console](https://antigravity.google/docs/business/gemini-admin-console#remote-features) (off by default) on Android, iOS, and iPadOS. **Gemini Enterprise** accounts are not supported on mobile (use the desktop [Antigravity App](https://antigravity.google/docs/install/), [Antigravity CLI](https://antigravity.google/docs/install/?tab=cli), or [IDE extensions](https://antigravity.google/docs/install/?tab=ide)). |
| **Remote Control** | All personal plans; eligible Google Workspace accounts (Android, iOS, and iPadOS) | Pair with your desktop [Antigravity App](https://antigravity.google/docs/getting-started/) (`2.40.0+` for work accounts), Googlebook, or [Antigravity CLI](https://antigravity.google/docs/cli/using/) (`1.5.28+` for work accounts) host over encrypted WebRTC (requires **Remote Control** enabled by an administrator on work accounts). |
| **Remote Agents** | All personal plans; eligible Google Workspace accounts (Android, iOS, and iPadOS) | Available across Free, Google AI Plus, **Google AI Pro**, and **Google AI Ultra** (higher usage limits and expanded model access on Pro and Ultra), and for eligible work accounts with **Hosted remote agents** enabled on Android, iOS, and iPadOS (GitHub repository connections and OAuth Marketplace plugins on Remote Agents require a personal Google Account—see [Remote Agents availability](https://antigravity.google/docs/remote-agents#availability)). Where available, eligible personal accounts can upgrade or tap **Manage subscription** in-app under **Settings**. |
| **Regional availability** | Same [countries and territories as Google Antigravity](https://antigravity.google/docs/faq/#mobile-regional-availability), except the EEA (including the EU), UK, and Switzerland | Both the Android and iOS/iPadOS mobile apps are available in all countries and territories where Google Antigravity is supported, except the European Economic Area (EEA—all European Union member states, Iceland, Liechtenstein, and Norway), the United Kingdom (UK), and Switzerland (including associated territories). In those regions, Google Antigravity remains supported on desktop (macOS, Windows, Linux, and Googlebook), the web, the IDE, and the CLI. |

### Two ways to run agents from mobile

Antigravity Mobile shares the same account state, conversation history, and agent harness as the desktop [Antigravity App](https://antigravity.google/docs/overview/?tab=app), [Antigravity CLI](https://antigravity.google/docs/cli/using/), and web dashboard. Use the tabs below to compare the two execution modes available inside the mobile app:

#### Remote Agents

Run autonomous tasks in an isolated, Google-managed cloud sandbox without keeping your laptop awake.

- Start new runs against connected GitHub repositories and branches—or launch a standalone cloud run without a project—directly from your Android phone, foldable, or tablet, iPhone, iPhone Duo, or iPad, and continue existing cloud projects.
- Follow live tool calls, test runs, interactive HTML and `localhost` previews, browser subagent frames, and summaries in real time while away from your desk.
- Build and publish live full-stack web apps to Google Cloud Run (up to 10 no-cost apps per Google Cloud Starter Tier project with `.cloud.run` domains) using [Antigravity Apps](https://antigravity.google/docs/apps) on Google AI Pro and Google AI Ultra personal accounts.
- Continue the exact same conversation when you return to the desktop Antigravity App, CLI, or web dashboard.

See [Remote Agents](https://antigravity.google/docs/remote-agents/?tab=mobile) for plan eligibility and cloud sandbox details.

#### Remote Control

Connect directly over encrypted WebRTC from your mobile device to an online Antigravity desktop, Googlebook, or CLI host running on your own workstation.

- Switch between **Remote** and any paired computer (**Connected · Direct**, **Connected · Relayed**, **Available**, **Connecting…**, **Reconnecting…**, **Locked**, or **Offline**) from the **All devices** and **Devices** sheets. Sessions are protected by default with biometrics or your device screen lock (**Require authentication** in **Settings**), and you can pair a new host using the built-in QR scanner or a `/r/` or `/remote/` link.
- Browse local repositories, clone from GitHub, open or create a host folder, select branches, or create isolated Git worktrees from the native picker.
- Inspect diffs, open interactive HTML and `localhost` previews, take interactive control of live browser subagents, answer clarifying questions, and approve local tool calls while away from your keyboard.

See [Remote Control](https://antigravity.google/docs/remote-control/?tab=mobile) for host pairing instructions.

### Adaptive layouts across Android, iOS, and iPadOS

Antigravity Mobile scales natively across each platform’s device family—from single-hand phone triage with quick bottom sheets for devices, branches, models, and approvals to two-pane side-by-side workspaces on unfolded foldables, Android tablets, and iPad:

#### Android

Move from compact single-hand workflows on Android phones (and folded cover displays) to a two-pane Material 3 workspace with a draggable divider on unfolded Android foldables (`600dp+`, hinge-aware on devices such as Pixel 11 Pro Fold) and Android tablets, keeping the live thread on the left and interactive artifact previews or **Review Changes** diffs on the right.

Android side by side: Pixel 11 Pro scrolling a Review Changes unified diff next to unfolded Pixel 11 Pro Fold running the live conversation and interactive artifact preview in a two-pane split view.

#### iOS and iPadOS

Start on iPhone (or the outer display of **iPhone Duo**) and expand automatically into a native SwiftUI two-pane split view when you open **iPhone Duo** to its 7.6-inch inner display or launch on **iPad**, keeping live conversations beside interactive previews, **Review Changes** diffs, and plugins.

iOS and iPadOS side by side: iPhone 18 Pro in single-hand artifact preview alongside unfolded iPhone Duo and landscape iPad Pro running native two-pane split-view workspaces.

### What is on mobile vs. desktop and CLI

Antigravity Mobile focuses on starting runs, triaging notifications, reviewing deliverables, and unblocking agents on the go, while deeper IDE editing and host configuration remain on desktop and CLI.

| Capability | Antigravity Mobile | Desktop and CLI |
| --- | --- | --- |
| **Live agent dashboard** | Group by status or project; filter by Needs you, Archived, or device | Supported |
| **Remote Agents and Remote Control** | GitHub repos, biometric-locked hosts, QR pairing, branch and worktree picker | Supported |
| **Approvals and push alerts** | Per-action approvals, permission presets, and private lock-screen alerts | Supported |
| **Artifacts and code diffs** | Review Changes diffs, HTML, SVG, PDF, and video previews, inline Markdown comments | Supported |
| **Context, commands, and dictation** | `@` mentions, `/` commands and skills, attachments, quoting, and voice dictation | Supported |
| **Live browser and local previews** | Live browser stream (with takeover on Remote Control) and `localhost` preview | Supported (App) |
| **Subagents and Swarm** | Active status, read-only transcripts, stop control, and Swarm board view | Supported |
| **Plugin Marketplace** | Browse, toggle, and connect plugins for **Remote** and paired computers | Supported |
| **Models and thinking effort** | Frontier models, thinking levels, and Orchestrator (custom planner via Remote Control) | Supported |
| **File tree, terminal, and Git UI** | Not supported (inspect diffs and reply or quote to request edits) | Supported |
| **Customizations and forks** | Invoke installed skills and commands; edit rules, MCP, hooks, and forks on desktop or CLI | Supported |
| **Live Voice mode** | Not supported (composer dictation only) | Supported |

## Notes

- Images, videos and navigation link lists of the source page are not included.
- Source: https://antigravity.google/docs/mobile/overview (`.md` twin, retrieved 2026-12-26)

## Related

- [README](./README.md)
