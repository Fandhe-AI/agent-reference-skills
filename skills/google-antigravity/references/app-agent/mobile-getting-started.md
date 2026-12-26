---
source: https://antigravity.google/docs/mobile/getting-started
---

# Get started with Antigravity Mobile

Install Antigravity Mobile on an Android phone, foldable, or tablet, iPhone, iPhone Duo, or iPad to check in on active agents, start new Cloud or Remote Control runs, and approve steps from anywhere.

## Signature / Usage

Snippet taken from https://antigravity.google/docs/mobile/getting-started (inline code spans of the page, verbatim; the page itself has no fenced code):

```text
com.google.android.apps.antigravity
2.40.0+
agy remote-control start
agy --remote-control
/remote-control
1.5.28+
antigravity.google.com
/r/
/remote/
antigravity.google
localhost
600dp+
```

## Options / Props

### Install the app

Select your mobile operating system below:

#### Android

1. Download **Google Antigravity** from Google Play on your Android phone, foldable, or tablet (**Android 14 / API 34 or later**):

   [Get it on Google Play](https://play.google.com/store/apps/details?id=com.google.android.apps.antigravity)

   Android

   Google Play serves both Android mobile devices (phones, foldables, and tablets) and Googlebook desktop from the same listing (`com.google.android.apps.antigravity`), automatically matching your device form factor.

2. Open **Antigravity** and choose your personal Google Account or eligible [Google Workspace](https://antigravity.google/docs/workspace) account (for example, tap **Continue as <name>**).

3. Tap **Turn on notifications** during onboarding (or enable notifications later in **Settings**) so approval alerts and inline quick-reply prompts arrive immediately. (Connecting to a computer over Remote Control is protected by default with Android biometrics or your device screen lock, configurable via **Require authentication** under **Settings > Connected machines**.)

#### iOS and iPadOS

1. Download **Google Antigravity** from the Apple App Store on your iPhone, iPhone Duo, or iPad (**iOS 26 / iPadOS 26 or later**):

   [Download on the App Store](https://apps.apple.com/app/google-antigravity/id6825611661)

   iOS and iPadOS

2. Open **Antigravity** and tap **Continue with Google** with your personal Google Account or eligible [Google Workspace](https://antigravity.google/docs/workspace) account.

3. During onboarding, tap **Turn on notifications** so iOS alerts you the moment a task completes or requests approval. (Connecting to a computer over Remote Control is protected by default with Face ID, Touch ID on iPhone Duo, or device passcode, configurable via **Require authentication** under **Settings > Connected Machines**.)

Account, plan, and regional eligibility

For supported Google Accounts (personal accounts and eligible admin-enabled Google Workspace accounts on Android, iOS, and iPadOS; Gemini Enterprise not supported), plan limits, host version requirements, and regional availability, see [Supported devices, OS versions, and plans](https://antigravity.google/docs/mobile/overview/#eligibility).

### Start your first mobile run

Choose how you want to execute your first session:

#### Remote Agents

1. On the Home dashboard, tap the bottom composer (**Ask anything, or start a run**).
2. Ensure **Remote** is selected in the **Devices** and environment picker.
3. Tap the project selector to connect GitHub via in-app OAuth on a personal Google Account and pick a repository and branch—or start a standalone remote run without a project (**No project**, or **Empty project** in Android’s project picker; on Google Workspace accounts, GitHub connections aren’t available—see [Remote Agents availability](https://antigravity.google/docs/remote-agents#availability)).
4. _(Optional)_ Choose a model, thinking effort (Low, Medium, High, Extra, or Max on supported models), and permission preset (**Request review** / **Request Review** or **Turbo**; new **Remote** runs default to **Turbo** via **Settings > Permissions**). You can also attach up to 10 files or photos (up to 8 MiB each), then tap **Send**.
5. Switch away freely—Antigravity runs in the managed cloud sandbox, notifies you when it finishes or needs approval, and lets you open interactive previews (**Preview** and **Code**) and **Review Changes** diffs right in the thread.

#### Remote Control

1. On your workstation, turn on **Enable Remote Control** under **Settings** > **Environments** > **Remote Control** in the desktop [Antigravity App](https://antigravity.google/docs/remote-control/?tab=app) (`2.40.0+` for work accounts), on Googlebook, or by running `agy remote-control start` (or `agy --remote-control` / `/remote-control`) from [Antigravity CLI](https://antigravity.google/docs/remote-control/?tab=cli) (`1.5.28+` for work accounts), signed in with the same Google Account.
2. Scan the pairing QR code shown under **Device name** (or **Pair a new device** on supported work accounts, or a conversation’s title-bar menu (**⋮**) > **Remote Control**) using the built-in in-app QR scanner, open an `antigravity.google.com` `/r/` or `/remote/` link directly via Android App Links or iOS Universal Links (the in-app parser also accepts `antigravity.google` links), or open the **All devices** picker beside the Antigravity mark on Home and tap **Connect a Computer…**.
3. Unlock the host with biometrics or your device screen lock if prompted, then choose an online computer (**Connected · Direct** on your local network, **Connected · Relayed** remotely, or **Available** on standby when more than two computers are online). Pick a local repository and branch—or clone from GitHub, open a host folder, or create an isolated Git worktree—and send your prompt.
4. Follow streaming updates, open interactive HTML and `localhost` previews, inspect **Review Changes** diffs, and approve local commands right from your device.

### Configure notifications and privacy

Antigravity Mobile separates notifications into two independent channels so you only get interrupted for what matters:

- **Needs you**: Fires when an agent asks a question or needs your approval for a tool, command, file, or external browser URL.
- **Finished runs**: Fires when an autonomous run completes in the background.

On lock screens, sensitive approval summaries and prompt details are automatically redacted by default so private code and repository names stay hidden until you unlock your device. On Android, agent alerts bundle cleanly into a single notification group.

### Platform quick-launch tips

#### Android

- **Inline notification reply**: Answer clarifying questions directly from the Android notification shade (requires device unlock).
- **Android Bubbles**: Pop an active conversation into a floating bubble to keep monitoring a run while switching across other apps.
- **Quick Settings tiles and launcher shortcuts**: Add the **New run** or **Voice run** Quick Settings tile, or long-press the Antigravity app icon to jump straight into a new run or your recent conversations.
- **Share and Ask Antigravity**: Share screenshots, files, or links into Antigravity via the Android Share sheet, or highlight text in any app and tap **Ask Antigravity**.
- **Foldable and tablet split view and composer helpers**: Unfold a Pixel Fold or other Android foldable or open the app on an Android tablet (`600dp+`) to view the conversation alongside **Review Changes** diffs or interactive previews with a draggable divider, and use `@` mentions, `/` commands and skills, or microphone dictation in any run.

#### iOS and iPadOS

- **iPad and iPhone Duo split-view inspector**: On iPad and unfolded iPhone Duo, Antigravity automatically expands into a two-pane workspace so you can open **Review Changes** or a generated PDF or interactive HTML preview side by side with the live conversation.
- **Universal Links, deep links, and in-app QR scanner**: Tapping an `antigravity.google.com` Remote Control link (`/r/...` or `/remote/...`) in Messages, Mail, or Safari—or scanning a host QR code in-app—jumps straight into the live mobile session. iOS and iPadOS also route `antigravity://open?prompt=...` links into a prefilled run and `antigravity://plugin/<plugin-name>` links straight into plugin details.
- **Composer `@` mentions, `/` menu, and voice dictation**: Type `@` to reference files, folders, past runs, and rules, type `/` for commands, skills, and workflows, or tap the microphone button to dictate prompts directly into any Cloud or Remote Control run (tapping **Send** automatically finishes capturing active speech).

## Notes

- Images, videos and navigation link lists of the source page are not included.
- Source: https://antigravity.google/docs/mobile/getting-started (`.md` twin, retrieved 2026-12-26)

## Related

- [README](./README.md)
