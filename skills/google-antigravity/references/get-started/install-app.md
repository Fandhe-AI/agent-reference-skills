---
source: https://antigravity.google/docs/getting-started
---

# Install Antigravity App

Download the desktop installer for macOS, Windows, Linux, or Googlebook, launch it, and sign in to choose how to set up your workspace.

## Signature / Usage

Linux archive steps (extract, then launch):

```bash
tar -xzf Antigravity.tar.gz
./Antigravity
```

### Download builds

All builds are listed at antigravity.google/download.

| OS | Requirements | Download | Install step |
| --- | --- | --- | --- |
| macOS | macOS 13 (Ventura) or later (Apple Silicon or 64-bit Intel) | [Apple Silicon](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.0-5263520628080640/darwin-arm/Antigravity.dmg), [Intel](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.0-5263520628080640/darwin-x64/Antigravity.dmg) | Open the downloaded `Antigravity.dmg` disk image and drag **Antigravity** into your **Applications** folder. If you are upgrading an existing installation, select **Replace** when prompted instead of **Keep Both**. |
| Windows | Windows 10 (64-bit) or Windows 11 | [x64](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.0-5263520628080640/windows-x64/Antigravity-x64.exe), [ARM64](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.0-5263520628080640/windows-arm/Antigravity-arm64.exe) | Run the downloaded `.exe` installer and follow the guided setup wizard. |
| Linux | glibc >= 2.28, glibcxx >= 3.4.25 (Ubuntu 20+, Debian 10+, Fedora 36+, RHEL 8+) | [x64](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.0-5263520628080640/linux-x64/Antigravity.tar.gz), [ARM64](https://storage.googleapis.com/antigravity-public/antigravity-hub/2.43.0-5263520628080640/linux-arm/Antigravity.tar.gz) | Extract the archive with `tar -xzf Antigravity.tar.gz` and launch `./Antigravity`. |
| Googlebook | Googlebook OS (pre-installed on Googlebooks; update or reinstall via Google Play) | [Google Play](https://play.google.com/store/apps/details?id=com.google.android.apps.antigravity) | Google Antigravity comes pre-installed on Googlebooks. Open Google Play to install updates or reinstall the application. |

### First launch

Launch Google Antigravity from your applications launcher or menu, then sign in and choose how you want to set up your workspace:

- **Personal Google Accounts** (`v2.30.0+`): After signing in through your browser, Antigravity asks what best describes your work: **Software Engineering**, **Knowledge Work**, **Data & Analytics**, **Science**, **Design**, or **Other** (click **Skip** to start with the default **Software Engineering** setup).
  - Your selection sets the initial interface layout (**Knowledge Work** for Knowledge Work, Science, Design, and Other; **Software Engineering** for Software Engineering and Data & Analytics) and surfaces up to three dismissible starter prompts above the Home message box after you confirm the **Terms & Data Use** notice.
  - No plugins are installed when you pick a role. Clicking a starter prompt installs its paired Marketplace plugin in the background if needed, prefills `@<Plugin>` and the prompt without sending it, and selects the first `<...>` placeholder so you can edit it first (connected services such as Google Calendar, Drive, Slides, or Figma prompt you to sign in when you run the prompt).
  - Selecting **Software Engineering** also includes **Bring over my setup from other Agentic Developer Tools** to import MCP servers, skills, rules, and instructions from Claude Code, Codex, Cursor, and Gemini CLI. You can dismiss any suggestion or switch layouts anytime in **Settings** > **General** > **Interface Layout**.
- **Business, Google Workspace, and Gemini Enterprise**: Click **Continue with Google** (or **Use enterprise SSO (Workforce Identity Federation)**) during sign-in and confirm your plan on **Select plan**, or choose **Use a Google Cloud project ID**. Refer to the Google Workspace accounts page.

## Notes

- The download URLs above are pinned to build 2.43.0-5263520628080640 as published on the page at retrieval time.
- Antigravity is a separate product from Claude Code, OpenAI Codex, OpenCode and Gemini CLI; the import step above is a migration feature, not shared configuration.
- Source: https://antigravity.google/docs/getting-started (retrieved 2026-12-07; download URLs and business sign-in step re-checked on 2026-12-23)

## Related

- [Install the CLI](./install-cli.md)
- [Start a project](./start-a-project.md)
- [Authenticate the App](./authenticate-app.md)
- [Workspace accounts](./workspace-accounts.md)
