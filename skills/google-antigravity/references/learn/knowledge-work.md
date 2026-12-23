---
source: https://antigravity.google/docs/learn/knowledge-work
---

# Getting started with Knowledge Work

Use the desktop Antigravity App for research notes, briefs, memos, and Google Workspace work without touching code or developer tools: set up the **Knowledge Work** layout, bring in files and apps, review drafts like a document, and share finished work safely. Available on: Antigravity App.

## Signature / Usage

Save your standards once with `/learn`:

```prompt
/learn Always write new briefs and long drafts as an artifact first. Never overwrite my original files or templates (save a new version instead), and never edit a shared Google Doc or send an email without asking me first.
```

Review a step-by-step plan first with `/plan` (replace the bracketed placeholders before sending):

```prompt
/plan Read the files in this folder and outline how you will assemble a <document type, such as a quarterly brief or project plan> for <audience> before drafting anything.
```

Sharpen a fuzzy brief with `/grill-me`:

```prompt
/grill-me Help me scope a Q3 customer onboarding launch brief for our leadership team before you write the first draft.
```

Review a shared doc before editing it (replace the link placeholder):

```prompt
Read this shared launch brief <paste Google Doc link>, including all open comments and suggestions. Summarize the open feedback in chat, then draft a tighter timeline section as a local artifact so I can review it before we touch the Doc.
```

## Options / Props

### What the Knowledge Work layout shows

| Area | What you see in Knowledge Work |
| --- | --- |
| **Projects and sidebar** | Works directly in your local folders without code-tracking menus or IDE handoff buttons. |
| **Conversation thread** | Shows a short live progress line while Antigravity works and clears it once your reply is ready. Permission prompts use plain-language summaries. |
| **Overview and side panel** | Stays hidden until a chat produces output, then groups your work into **Documents**, **Artifacts** (drafts Antigravity creates for you), **Links**, **Uploads**, and **Background Tasks**, with a **Files** link that opens your project's **Folders** tree. |
| **Settings and Plugins** | Highlights installed **Plugins** while saved preferences and instructions run quietly in the background, and tucks developer options under **Advanced Settings**. |

### Where to start a chat

| Option | Best for | How to start |
| --- | --- | --- |
| **No Project** | Quick standalone questions, brainstorming, or summarizing a few small files you drop into chat. | Start typing right from the Home screen. |
| **Folder project** | Ongoing work, large ZIP archives, or batches of many files that belong together, such as a launch packet, research folder, or quarterly review. | Open the project menu at the bottom of the Home message box and choose **New Project**, click **Add Folder**, pick one or more regular folders on your computer, and click **Create**. |

### Share a deliverable

| How your team reviews | Fastest handoff from Antigravity | What to know |
| --- | --- | --- |
| **Google Docs comments** | Install the Google Docs plugin and ask Antigravity in chat to create a new Google Doc from your draft. | Converts headings, lists, links, tables, and images into a ready-to-share Google Doc (pageless by default; switch under **File** > **Page setup** in Docs to print). There is no one-click "Open in Google Docs" button in the artifact menu. |
| **Notion workspace** | Install the **Notion** plugin from Marketplace and ask Antigravity to publish the draft to a Notion page. | Places your finished brief directly inside your team's existing workspace. |
| **PDF or local file (no plugins)** | Click **More actions** (**⋮**) at the top right of the artifact panel and choose **Export as PDF**, **Export Artifact**, or **Copy**. | **Export as PDF** (on text artifacts) opens the print dialog ready to save a formatted PDF. **Export Artifact** saves a local copy, and **Copy** copies plain Markdown text to paste elsewhere. |
| **Stakeholder email** | Install the **Gmail** plugin and ask Antigravity to save a review summary as a **Gmail draft**. | Drafts never send automatically, including from scheduled automations. Check wording and recipients in Gmail, then send it yourself. |

### More everyday shortcuts

| Command | What it does | Good for |
| --- | --- | --- |
| [`/automation`](../cli/command-automation.md) | Sets up a recurring background task managed in the **Automations** tab. | Weekly folder roundups or morning briefs saved as an artifact or Gmail draft (never sends email automatically). |
| [`/schedule`](../cli/command-schedule.md) | Wakes Antigravity later inside your current open conversation, once or on a schedule. | Setting an in-chat reminder or follow-up while keeping your current conversation history. |
| [`/btw`](../cli/command-btw.md) | Opens a quick **Side Question** tab in the side panel without interrupting active work or cluttering your main chat. | Checking a number, date, or source file while Antigravity finishes a longer draft. |

## Notes

- Source: https://antigravity.google/docs/learn/knowledge-work (retrieved 2026-12-23)
- Antigravity plugins, artifacts, and `/learn` are separate from similarly named Claude, OpenAI Codex, and OpenCode features (see the anthropic-claude-code-extend, openai-codex, and opencode-usage skills).

### Set up the workspace

- **Knowledge Work** needs a personal Google Account (Free, Google AI Plus, Google AI Pro, or Google AI Ultra) and Antigravity App `v2.30.0+`. Business and Gemini Enterprise accounts always use the **Software Engineering** layout, so **Interface Layout** does not appear in Settings; every habit in this guide still works there (the side-panel file tree says **Workspace** instead of **Folders**).
- At first launch, picking **Knowledge Work**, **Science**, **Design**, or **Other** opens the layout automatically. Selecting **Knowledge Work** also adds three optional starter prompts (Google Calendar, Google Drive, and Google Slides) above the Home message box. Clicking one installs its matching plugin if needed and fills in a message without sending it.
- Already signed in: open **Settings** (Cmd + , on macOS, Ctrl + , on Windows and Linux), choose **General** > **Interface Layout**, and select **Knowledge Work**. Conversations update right away with no restart. Switch between light and dark themes under **Settings** > **Appearance**.
- Both layouts run the same assistant, privacy controls, saved preferences, and connected apps; see [App settings](../customize/settings-app-and-ide.md).

### Bring in files and tools

- Chat attachments have size and file-count limits (such as ZIP archives over 20 MB), so unzip bigger packets into a regular folder and open a **Folder project**. On Windows, use a short path such as `Documents\LaunchReview` to avoid filename-length limits. See [Projects](../app-agent/projects.md). (The mentions page describes the limit differently: inline images have a 20 MB maximum, while larger local files are referenced by path; https://antigravity.google/docs/at-mentions.)
- Drag files into the message box, or click **Add Context** (**+**) (or type `@`) to pick files inside your project folder. PDFs open in a built-in **PDF viewer** in the side panel, where you can search, highlight a passage, and click **Comment** or **Quote**. See [Mentions and quoting](../app-agent/at-mentions.md).
- Open **Plugins** in the left sidebar (labeled **Customizations** in earlier 2.x releases) and browse **Marketplace** for the official Google Docs, Drive, Sheets, Slides, Calendar, and Gmail plugins, or partner plugins such as Notion, Dropbox, Figma, Canva, and Docusign. See [Marketplace](../customize/marketplace.md).
- Each Google Workspace app connects separately in your browser the first time you use its plugin; check status under **Plugins** > **Installed**. If sign-in stalls or a workplace policy blocks a connection, export a PDF or local file instead.
- Once **Google Drive** is connected, click **Add Context** (**+**) > **Drive** (or type `@drive:`) to search Drive files, or paste a Docs, Sheets, Slides, or Drive link into chat.

### Draft and review loop

- Ask for briefs, memos, and outlines as an [artifact](../app-agent/artifacts.md) so the draft opens beside your chat and your original files stay untouched. For larger multi-file jobs, ask for a short outline, file citations, and a list of assumptions first.
- If a long run heads in the wrong direction, click the red square stop button (**Cancel**) in the message box and redirect in smaller steps. If a run stops with an error, your last saved draft stays under **Overview** > **Artifacts** (or in your project folder).
- To mark up a text artifact or a PDF: highlight a sentence, heading, or table row, click **Comment**, type your note, and click **Add Comment**. Queue as many comments as you like, then send a short message such as `Apply my comments`. To follow up on a chat reply, highlight the phrase and click **Quote**.

### Approvals and originals

- Antigravity starts in **Request Review** (adjustable in **Settings** > **Permissions** > **Permission preset**, or in the permissions picker beside the message box). It can read and edit files inside your open project folder without pausing, and stops with a summary before touching files outside that folder, running sensitive commands, or creating, editing, sharing, sending, or deleting in connected apps.
- Read-only Google Workspace lookups run automatically on personal Google Accounts, while changes ask separately. The Permissions page lists MCP and web access as **Ask** under **Request Review** in general; the `v2.39.0` release notes describe the exception for the official Google Workspace plugins on personal accounts (https://antigravity.google/docs/changelog). See [App permissions](../customize/permissions.md).
- Antigravity can edit files inside your active folder directly when asked, so protect originals by asking for an artifact or a new versioned filename.
- When an approval card appears above the message box, check what it asks first. If a prompt looks unfamiliar or asks to read a sensitive configuration or password file that you did not expect, decline it and ask what Antigravity needs. Messages sent while a card is open wait under **Queued Messages**.

### Slash commands

- [`/learn`](../cli/command-learn.md) writes a short proposal in the artifact panel to review, comment on, and approve before saving. Saved preferences run in the background across future chats even though **Plugins** > **Installed** lists plugins only.
- [`/plan`](../app-agent/plan.md) reads your files without editing them, opens a structured plan, and waits for inline comments or **Proceed**.
- [`/grill-me`](../cli/command-grill-me.md) reads your workspace files first, then asks one question at a time in a card above the message box, with a recommended answer first plus **Other (write your answer)**. Combine `/plan /grill-me` in one message to turn your answers into a written plan.
- For questions about Antigravity itself, ask [`/antigravity-guide`](../cli/command-antigravity-guide.md), or see [Slash commands](../customize/slash-commands.md).

### Share files and workflows

- If you ask for a local Word (`.docx`) or Excel (`.xlsx`) file, open it from **Overview** > **Files** or **Documents** to verify layout and numbers before sharing.
- To share a repeatable workflow, run `/learn` to save it as a rule or skill inside a shared project folder, or bundle it as a plugin; see [Extending Antigravity](./extending-antigravity.md).

### Edit shared Google Docs safely

Conversations and artifacts stay private to your workspace; there is no public "share this chat" link. Updates made through the Google Docs plugin write straight to the live document (no Suggesting-mode tracked changes), and rewriting a full doc in place can orphan open comments or break smart chips.

- Read the document and its open discussion first, and ask for a summary of open comments and suggestions before proposing edits.
- Draft revisions privately in a local artifact.
- Put bigger rewrites in a **new tab** inside the same Google Doc so teammates can compare changes.
- Keep direct live edits small and limited to comment-free sections; where teammates are debating text, add or reply to a **comment** instead. When a Doc has unresolved comments or suggestions, the plugin pauses to confirm first.

## Related

- [Draft a launch brief from messy files](./draft-a-launch-brief.md)
- [Build an interactive quarterly review hub](./build-interactive-quarterly-review.md)
- [Permissions and unattended runs](./permissions-and-unattended-runs.md)
- [Choosing a surface](./choosing-a-surface.md)
- [Learn overview](./overview.md)
