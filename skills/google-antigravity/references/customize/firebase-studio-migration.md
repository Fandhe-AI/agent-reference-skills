---
source: https://antigravity.google/docs/firebase-studio-migration
---

# Firebase Studio migration

Move a Firebase Studio project to the local Antigravity IDE, either automatically with the `@fbs-to-agy-export` agent prompt or manually with the Firebase CLI.

## Signature / Usage

```prompt
@fbs-to-agy-export
```

```bash
npx firebase-tools@latest studio:export <path>
```

```prompt
Publish my app
```

## Options / Props

| Prerequisite | Requirement |
| --- | --- |
| Google Antigravity IDE | Installed locally and fully up to date |
| Node.js | Version 20 or later |
| Firebase CLI | Version 15.10.0 or later |

## Notes

- Antigravity runs locally, giving you full control over your filesystem, versions, and terminal; it provides agentic development workflows that can autonomously format, test, and implement entire tasks; you can still deploy to Firebase, use the Firebase CLI, and test functions locally.
- Mapping from Firebase Studio: cloud IDE code view becomes the local VS Code-based IDE with AI; agentic chat is natively integrated into the IDE; App Hosting deployments continue through the Firebase CLI or built-in IDE integrations; browser-based emulators become the Firebase Local Emulator Suite run on your machine.
- Option 1 (automated): in Firebase Studio click **Move now** at the top of your workspace; click **Zip and Download** if it appears, otherwise open the Command Palette (Cmd + Shift + P on macOS or Ctrl + Shift + P on ChromeOS, Windows, or Linux) and run **Firebase Studio: Zip & Download**; extract the folder locally and open it in Antigravity; in the Agent pane enter the prompt above. The source recommends the **Gemini Flash** model for speed and efficiency on high-volume transformation tasks such as file conversion, and says to prompt the agent to try again on errors. If the download window doesn't appear, check your browser for a pop-up blocker.
- Option 2 (manual): run the `npx` command, replacing `<path>` with the path to your extracted project folder or the original `.zip` file. It doesn't use AI tokens or require agent interaction. The `studio:export` command is currently optimized for Next.js, Flutter, and Angular workspaces; other workspace types might not migrate fully.
- Preview: use **Run and Debug** in the left sidebar, click the play button to start the local development server, and follow the terminal instructions. If the agent pane is hidden, click the **Toggle Agent** icon at the top of the window.
- Publish: Antigravity uses agent skills with Firebase best practices; enter the prompt above, choose **Yes** when asked to run `firebase deploy`. The agent publishes to your existing URL if you've previously published to App Hosting; otherwise it walks you through the process. For future updates, instruct the agent to `publish my app`.
- Continue your work: run a skill by typing `/<skill-name>` in the chat panel; migrate existing workflows to skills (see ../migration/workflows-to-skills.md); for deployment issues, try re-authenticating with the Firebase CLI or verifying your project secrets. Report migration bugs at https://github.com/firebase/firebase-tools/issues.
- Source: https://antigravity.google/docs/firebase-studio-migration (retrieved 2026-12-07)

## Related

- [../migration/workflows-to-skills.md](../migration/workflows-to-skills.md)
- [agent-skills.md](./agent-skills.md)
