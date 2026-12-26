---
source: https://antigravity.google/docs/getting-started
---

# Install Antigravity App

Download the desktop installer for macOS, Windows, Linux, or Googlebook, launch it, and sign in to choose how to set up your workspace.

## Signature / Usage

Linux: on Debian, Ubuntu, and ChromeOS, install the downloaded `.deb`, which also configures automatic APT updates:

```bash
sudo apt install ./Antigravity.deb
```

On Fedora, Arch, and other distros, use the auto-updating AppImage:

```bash
chmod +x Antigravity.AppImage && ./Antigravity.AppImage
```

Or use the standalone archive (manual updates):

```bash
tar -xzf Antigravity.tar.gz && ./Antigravity-*/antigravity-app
```

### First launch

Launch Google Antigravity from your applications launcher or menu, then sign in and choose how you want to set up your workspace:

- **Personal Google Accounts** (`v2.30.0+`): After signing in through your browser, Antigravity asks what best describes your work: **Software Engineering**, **Knowledge Work**, **Data & Analytics**, **Science**, **Design**, or **Other** (click **Skip** to start with the default **Software Engineering** setup).
  - Your selection sets the initial interface layout (**Knowledge Work** for Knowledge Work, Science, Design, and Other; **Software Engineering** for Software Engineering and Data & Analytics) and surfaces up to three dismissible starter prompts above the Home message box after you confirm the **Terms & Data Use** notice.
  - Clicking a starter prompt installs its Marketplace plugin on demand and prefills an editable prompt (connected apps prompt for sign-in on first run).
  - Selecting **Software Engineering** also offers to import MCP servers, skills, rules, and instructions from Claude Code, Codex, Cursor, and Gemini CLI. You can switch layouts anytime in **Settings** > **General** > **Interface Layout**.
- **Business, Google Workspace, and Gemini Enterprise**: Click **Continue with Google** (or **Use enterprise SSO (Workforce Identity Federation)**) during sign-in and confirm your plan on **Select plan**, or choose **Use a Google Cloud project ID**. Refer to the Google Workspace accounts page.

## Options / Props

### Download builds

All builds are listed at antigravity.google/download.

| OS | Requirements | Download | Install step |
| --- | --- | --- | --- |
| macOS | macOS 13 (Ventura) or later (Apple Silicon or 64-bit Intel) | [Apple Silicon](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.1-4643048328658944/darwin-arm/Antigravity.dmg), [Intel](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.1-4643048328658944/darwin-x64/Antigravity.dmg) | Open the downloaded `Antigravity.dmg` disk image and drag **Antigravity** into your **Applications** folder. If you are upgrading an existing installation, select **Replace** when prompted instead of **Keep Both**. |
| Windows | Windows 10 (64-bit) or Windows 11 | [x64](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.1-4643048328658944/windows-x64/Antigravity-x64.exe), [ARM64](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.1-4643048328658944/windows-arm/Antigravity-arm64.exe) | Run the downloaded `.exe` installer and follow the guided setup wizard. |
| Linux | glibc >= 2.28, glibcxx >= 3.4.25, or ChromeOS with the Linux development environment turned on | .deb [x64](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.1-4643048328658944/linux-x64/Antigravity.deb) / [ARM64](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.1-4643048328658944/linux-arm/Antigravity.deb), .AppImage [x64](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.1-4643048328658944/linux-x64/Antigravity.AppImage) / [ARM64](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.1-4643048328658944/linux-arm/Antigravity.AppImage), .tar.gz [x64](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.1-4643048328658944/linux-x64/Antigravity.tar.gz) / [ARM64](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.1-4643048328658944/linux-arm/Antigravity.tar.gz) | See the commands above. Launch **Antigravity App** from your applications menu, or run `antigravity-app` in a terminal after installing the `.deb`. |
| Googlebook | Googlebook OS (pre-installed on Googlebooks; update or reinstall via Google Play) | [Google Play](https://play.google.com/store/apps/details?id=com.google.android.apps.antigravity) | Google Antigravity comes pre-installed on Googlebooks. Open Google Play to install updates or reinstall the application. |

## Notes

- The download URLs above are pinned to build 2.43.1-4643048328658944 as published on the page at retrieval time.
- The `.deb` package adds the `antigravity-app-debian` APT repository, so later updates arrive with `sudo apt update && sudo apt upgrade`; the page also documents adding that repository by hand. Installing the `.deb` replaces older Antigravity App `.deb` installs and leaves **Antigravity IDE** (`antigravity`) untouched.
- No install is needed for cloud Remote Agents or Remote Control: open antigravity.google.com in a browser. The Google Play app isn't available on Chromebooks.
- Antigravity is a separate product from Claude Code, OpenAI Codex, OpenCode and Gemini CLI; the import step above is a migration feature, not shared configuration.
- Source: https://antigravity.google/docs/getting-started (retrieved 2026-12-23)
- Download URLs re-checked against https://antigravity.google/docs/getting-started (retrieved 2026-12-26).

## Related

- [Install the CLI](./install-cli.md)
- [Start a project](./start-a-project.md)
- [Authenticate the App](./authenticate-app.md)
- [Workspace accounts](./workspace-accounts.md)
