---
source: https://antigravity.google/docs/learn/draft-a-launch-brief
---

# Draft a launch brief from messy files

Turn a folder of interview notes, support numbers, a draft PDF agenda, and a leadership checklist into a one-page **Q3 Launch Readiness Brief** in about 10 to 15 minutes, using a fictional practice folder. Available on: Antigravity App.

## Signature / Usage

Download the practice files (https://antigravity.google/assets/docs/learn/brightleaf-q3-packet.zip, 45 KB), unpack them into a regular folder, and open the folder as a project. With `brightleaf-q3-packet` selected in the project menu, send:

```prompt
Read all four files in this folder (customer-interviews.txt, q3-feedback-and-budget.csv, q3-launch-agenda.pdf, and exec-review-checklist.docx). Draft a one-page Q3 Launch Readiness Brief as an artifact so my original files stay untouched.
- Follow the four-section structure in exec-review-checklist.docx.
- Summarize the top three customer themes with exact ticket counts from the spreadsheet (q3-feedback-and-budget.csv).
- Flag the over-budget channel and the open questions from the agenda.
- Write in plain English for a VP of Product who has five minutes before a meeting.
In parentheses, note which file each number or quote came from, and list any assumptions or missing details at the end so I can verify quickly.
```

Share with the Google Docs and Gmail plugins:

```text
Create a new Google Doc titled "Brightleaf Q3 Launch Readiness Brief (Draft for Review)" from our finished artifact, keeping the headings and summary table intact. Then create a Gmail draft (do not send it) for my launch review group with a three-bullet summary, two specific questions for reviewers, and the link to the new Google Doc.
```

Or, with no plugins, write a cover note to go with an exported PDF:

```text
Draft a short review email I can copy and paste into my email client. Include a three-bullet summary of the Q3 Launch Readiness Brief, two questions for the operations and marketing leads, and a placeholder line where I will attach the PDF. Put the email in a new artifact.
```

## Options / Props

### Requirements

| Requirement | Details |
| --- | --- |
| **Format** | Downloadable ZIP practice folder + 4 guided steps (plus 1 optional step) |
| **Time** | 10 to 15 minutes |
| **Antigravity surface** | Antigravity App (latest version recommended) |
| **Practice files** | `brightleaf-q3-packet.zip` (4 fictional files for a sample launch review, nothing confidential) |
| **Plugins** | Optional. Google Docs and Gmail plugins from **Plugins** > **Marketplace** (labeled **Customizations** in earlier 2.x releases), or the built-in PDF export with no plugins. |

### What's in the packet

| File | What's inside |
| --- | --- |
| `customer-interviews.txt` | Messy notes from five customer calls with rough shorthand and two conflicting onboarding quotes. |
| `q3-feedback-and-budget.csv` | Support ticket counts by theme (354 total tickets), fix effort estimates, and Q3 channel budgets (including Paid Social $13,000 over cap). |
| `q3-launch-agenda.pdf` | A one-page draft operations agenda with tentative dates, two missing `TBD` owners, and three open questions. |
| `exec-review-checklist.docx` | Leadership's four-part template for quarterly readouts. |

### Check the first draft

| Section | What to look for |
| --- | --- |
| **Decision and structure** | All four sections from `exec-review-checklist.docx` are present and easy to scan in under two minutes. |
| **Numbers and budget flag** | Top three customer themes cite exact ticket counts (Mobile onboarding friction at 142, Billing and plan confusion at 98, and Team and household sharing at 78), and **Paid Social** is flagged as $13,000 over its $35,000 cap ($48,000 planned). |
| **Sources and assumptions** | Every number and customer quote (including the conflicting onboarding views from Priya N. and Sam K.) notes which of the four files it came from, and assumptions or gaps are listed at the end. |
| **Open questions and owners** | Both missing `TBD` owners (Aug 27 closed beta kickoff and Sep 8 support updates) and all three open schedule questions from `q3-launch-agenda.pdf` are flagged instead of guessed. |

## Notes

- Source: https://antigravity.google/docs/learn/draft-a-launch-brief (retrieved 2026-12-23)
- The **Knowledge Work** layout needs a personal Google Account and App `v2.30.0+`. Business and Gemini Enterprise accounts use **Software Engineering**, and every step still works there; use **Workspace** wherever this guide says **Folders**.
- Antigravity artifacts, plugins, and `/learn` are separate from similarly named Claude, OpenAI Codex, and OpenCode features (see the anthropic-claude-code-extend, openai-codex, and opencode-usage skills).

### Step 1: Open the sample folder

- Unpack the ZIP into a regular folder (on Windows, right-click and choose **Extract All…** into a folder such as `Documents\brightleaf-q3-packet`).
- Open the project menu at the bottom of the Home message box, choose **New Project**, click **Add Folder**, select the unzipped folder, and click **Create**. To add a file later, drag it into the message box or click **Add Context** (**+**).

### Step 2: Draft

After the draft finishes, the **Overview** panel lists your brief under **Artifacts** and your source files under **Documents**, with a **Files** link to the **Folders** tree (on a smaller screen, click **Toggle Overview Panel** at the top right of the chat). Click `q3-launch-agenda.pdf` to open it in the built-in PDF viewer, where you can highlight any line and click **Quote**.

### Step 3: Tighten with inline comments

1. Open the brief from **Overview** > **Artifacts**.
2. Highlight the over-budget **Paid Social** bullet, click **Comment**, type `Move the Paid Social $13,000 over-cap warning right under the decision summary, and turn the top three customer themes into a compact 3-row table with Theme, Ticket Count, and Effort.`, and click **Add Comment**. You can queue several comments.
3. Send `Apply my comment and keep the full brief under 400 words.`

### Step 4: Share for review

- With plugins: install Google Docs and Gmail from **Plugins** > **Marketplace**. Each plugin connects in your browser the first time you use it. Under **Request Review**, Antigravity pauses with approval cards before creating the Google Doc and saving the Gmail draft. Check the draft in Gmail, add your real recipients, and send it yourself.
- Without plugins: click **More actions** (**⋮**) at the top right of the artifact header and choose **Export as PDF**, then **Save as PDF** in the print dialog. **Export Artifact** saves a local copy and **Copy** copies the text.
- To update an existing shared Google Doc instead, follow "Edit shared Google Docs safely" in [Getting started with Knowledge Work](./knowledge-work.md).

### Step 5: Save preferences or set a weekly check-in (optional)

```prompt
/learn Always draft executive briefs as an artifact first before touching shared Google Docs, never overwrite my original files or templates (save a new copy instead), lead with the decision needed, and create Gmail drafts instead of sending emails directly.
```

Antigravity opens a short rule proposal and waits for your approval before saving anything.

```prompt
/automation every Monday at 9am, check the brightleaf-q3-packet folder for new files, summarize what changed since last week, and save a Gmail draft for my review without sending it
```

- Without the Gmail plugin, replace `save a Gmail draft for my review without sending it` with `write a new summary artifact`.
- Antigravity confirms the schedule and timezone, offers a test run to scope permissions, and saves the job under **Paused** in the **Automations** tab until you switch it on. During unattended runs, unapproved actions are blocked automatically and Gmail messages never send on their own.

### Why this workflow works

- An artifact with inline source citations keeps originals untouched and lets you verify every number in seconds.
- Inline comments fix exact paragraphs or tables in one pass instead of burying revisions in a long chat.
- Splitting drafting from sending keeps a human check in front of every external share.

### Make it yours

Turn the brief into a slide deck outline:

```text
Turn our Q3 Launch Readiness Brief into a 6-slide executive review deck outline as a new artifact. Give each slide one takeaway headline, three short bullets, speaker notes, and exact numbers pulled from q3-feedback-and-budget.csv.
```

Stress-test risks and stakeholder questions:

```text
Act as a skeptical finance lead and operations manager reviewing our Q3 Launch Readiness Brief. List the five toughest questions they are likely to ask about the over-budget channel, missing owners, and timeline, along with short answers grounded only in our four folder files. Flag any question that our current files cannot answer yet.
```

Run the same workflow on your own project folder (create a new project for it first, and replace the bracketed placeholders):

```prompt
Read the files in this folder and draft a one-page <document type, such as project update or vendor comparison> as an artifact without editing my original files. Tailor it for <audience>, highlight the top three takeaways with supporting numbers or quotes, and list open questions or missing owners at the end.
```

### Troubleshooting

- **Chat rejects a large ZIP archive or a batch of files**: unzip the archive into a regular local folder (a short path on Windows) and connect it with **New Project** > **Add Folder**.
- **Your message sits under Queued Messages**: look above the message box for an open approval card, then approve, decline, or skip it. Decline an unfamiliar request, or one to read a sensitive configuration or password file, and ask what Antigravity needs.
- **A Google Workspace plugin asks you to sign in again, or sign-in stalls**: each plugin connects separately from your main sign-in. Reconnect it under **Plugins** > **Installed**, or use the PDF export.
- **Export as PDF is missing**: it appears on text artifacts such as briefs, plans, and outlines. For images or other formats, use **Export Artifact** or **Copy**.
- **A run takes too long, heads in the wrong direction, or stops with an error**: click the red square stop button (**Cancel**) and redirect in smaller steps, then check **Overview** > **Artifacts** or **Overview** > **Files** for your last saved draft. Open any local Word or Excel file yourself to verify layout and numbers.
- **Antigravity looks in the wrong folder or skips a file**: check the active project in the project menu, or click **Add Context** (**+**) (or type `@`) and pick the file by name.

## Related

- [Getting started with Knowledge Work](./knowledge-work.md)
- [Artifacts](../app-agent/artifacts.md)
- [Mentions and quoting](../app-agent/at-mentions.md)
- [/automation](../cli/command-automation.md)
- [Permissions and unattended runs](./permissions-and-unattended-runs.md)
