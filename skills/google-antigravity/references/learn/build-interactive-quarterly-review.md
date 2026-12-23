---
source: https://antigravity.google/docs/learn/build-interactive-quarterly-review
---

# Build an interactive quarterly review hub

Build a clickable 4-tab **Quarterly Review Hub** in the Antigravity App side panel using the official Google Workspace plugins, `/generative_ui`, and `/learn`. The workflow pulls metrics from Google Sheets, context from Google Drive, and questions from Gmail, flags off-track metrics with cell-level citations, and stages an unsent pre-read draft in Gmail. Available on: Antigravity App.

## Signature / Usage

In the App, click **New Project** > **Add Folder**, create an empty `quarterly-review-hub` folder, and click **Create**. Then run the starter prompt with your own folder and thread names, or keep it as written to generate a fictional sample packet:

```prompt
Read my @drive folder "Fieldnote Q4 2026 Review" (KPI Tracker Sheet, Product Updates Doc, and Q1 Draft Priorities Doc) plus my Gmail thread "Q4 Review prep". If those files are not in my Drive or Gmail yet, generate a realistic fictional Q4 2026 sample packet locally first so I can test the workflow right away. Verify every Q4 metric against its exact source cell, flag any metric more than 5% off target in red, cluster customer feedback quotes by theme and ARR impact, and use /generative_ui to build a standalone interactive 4-tab Quarterly Review Hub (Executive Summary with clickable source citations, Metrics Explorer with region filters and inline SVG charts, Customer Voice with clickable theme bars, and Q1 Priorities with a preview of an unsent Gmail pre-read draft).
```

Send one formatting change, then type `/learn` in the same conversation to save it as a rule:

```text
Put Net Revenue Retention first, keep executive summaries to 4 bullets max, and always flag misses over 5% in red.
```

Stage an unsent Gmail draft:

```text
Save a concise pre-read email as a draft in Gmail summarizing the top 3 Q1 decisions from our Q4 hub. Do not send it.
```

CLI users who only want a standalone HTML file can work in a terminal folder instead:

```bash
mkdir quarterly-review-hub && cd quarterly-review-hub
agy
```

## Options / Props

### Requirements

| Requirement | Details |
| --- | --- |
| **Format** | Single starter prompt + `/learn` formatting rule + unsent Gmail pre-read draft |
| **Antigravity surface** | Antigravity App (`v2.39.0+` recommended). CLI users can generate a standalone HTML file instead of a side-panel widget. |
| **Local tools** | None. No terminal commands, local database, or external charting library required. |
| **MCP or plugins** | Official **Google Drive**, **Google Sheets**, and **Gmail** plugins (one-click install from **Plugins > Marketplace**), or let the starter prompt generate realistic sample files automatically. |

### Hub tabs

| Hub tab | What Antigravity builds |
| --- | --- |
| **Executive Summary** | Six KPI scorecards with red flags on misses over 5% and a clickable **Verified Source Trace** tying each number to its Sheet cell, Drive doc, and Gmail quote. |
| **Metrics Explorer** | Region filters and inline SVG trend charts with dashed target lines that run cleanly inside the sandbox with no external charting scripts. |
| **Customer Voice** | Theme bars ranked by ARR and pipeline impact; clicking any bar filters verbatim customer quotes with exact Sheet row citations. |
| **Q1 Priorities & Draft** | Filterable Accelerate, Keep, and Pause board plus a collapsible preview of an unsent Gmail pre-read draft. |

## Notes

- Source: https://antigravity.google/docs/learn/build-interactive-quarterly-review (retrieved 2026-12-23)
- `/generative_ui` renders interactive widgets in the Antigravity App only. The CLI can save the same self-contained HTML file for you to open in a browser.
- Version details given by the guide: Knowledge Work layout on personal Google Accounts; `@drive` mentions from `v2.31.0+` (consumer) or `v2.32.0+` (business); trusted Google Workspace plugins from `v2.38.0+`; the **Request Review** preset from `v2.39.0+`. The changelog lists the Google Workspace plugin permission change under `v2.39.0`, for personal accounts (https://antigravity.google/docs/changelog).
- The workflow also works in the **Software Engineering** layout. It runs on **Gemini 4 Hydrogen (`Medium`)** across all plans, or **Gemini 4 Neon (`Medium`)** and **Orchestrator** on eligible plans.
- Antigravity plugins, `/generative_ui`, and `/learn` are separate from similarly named Claude, OpenAI Codex, and OpenCode features (see the anthropic-claude-code-extend, openai-codex, and opencode-usage skills).

### Set up

- Open **Settings > General > Interface Layout** and pick **Knowledge Work**. Check that **Permission preset** is **Request Review** so outbound email actions wait for your approval.
- Open **Plugins > Marketplace** (labeled **Customizations** in earlier 2.x layouts), scroll to the **Google Workspace** shelf, add Google Drive, Google Sheets, and Gmail, and complete the browser OAuth sign-in when prompted.
- To attach your own Drive files, click **Add Context** (**+**) > **Drive** or type `@drive:` and pick them, instead of typing literal `@drive` text.

### Explore the hub

- Click the generated artifact card to open the hub at full height in the side panel.
- Click a KPI scorecard to inspect its Sheet cell, Drive note, and Gmail reply in **Verified Source Trace**.
- In **Metrics Explorer**, switch metrics and filter by region. In **Customer Voice**, click a theme bar to filter matching quotes and ARR impact with Sheet row citations.

### Save the style, stage the draft, export

- `/learn` creates a **Learning Proposal** without changing any settings. Review the suggested rule in the side panel, then click **Proceed** to save it.
- Approve the Gmail draft action if prompted, then inspect or edit the message in your Gmail **Drafts** folder before sending. Without the Gmail plugin, ask for the pre-read as a copy-ready Markdown artifact.
- To share a standalone copy, click **More actions** (**⋮**) at the top of the artifact panel and select **Export Artifact**. The exported HTML doesn't include the App's theme colors, so it can look different in a browser.

### Why this prompt works

- **Inline SVG charts**: `/generative_ui` widgets run isolated with no external JavaScript charting CDNs, so inline SVG avoids blank canvases and matches your theme.
- **Sample fallback**: generating a fictional packet when files are missing lets you test the workflow before granting access to live files.
- **Unsent-draft guardrail**: asking for an unsent draft pairs with **Request Review** so stakeholder email always waits for a human check.
- **Plugins instead of copy-paste**: reading Sheets, Drive, and Gmail directly keeps every headline figure tied to its original cell or message.

### Make it yours

What-if next-quarter forecast slider (quick tweak):

```prompt
Update the Metrics Explorer tab in my Quarterly Review Hub to add two interactive sliders for next quarter's customer retention rate and new deal volume, and recalculate the projected Q1 revenue bar live as I drag them.
```

Six-slide leadership deck in Google Slides (quick tweak):

```prompt
Using the Google Slides plugin, turn this Quarterly Review Hub into a clean 6-slide leadership presentation with speaker notes covering executive summary, off-track KPIs, customer voice themes, and the 3 Q1 decisions.
```

Weekly Monday pulse check (intermediate):

```prompt
Use /automation every Monday at 9am to check my @drive KPI Tracker Sheet and update a short weekly pulse summary highlighting any metric that drifted more than 5% from target.
```

### Troubleshooting

- **Interactive widget does not appear in the CLI**: ask the CLI to write the hub as a standalone `q4-quarterly-review-hub.html` file and open it in your browser, or open the project in the App.
- **Numbers look stale after someone edits the Sheet**: widgets are point-in-time snapshots. Ask Antigravity to re-read your `@drive` Sheet and refresh the widget.
- **Google Drive folder or Gmail thread not found**: confirm you finished the browser OAuth prompt for all three plugins, and check the exact folder or subject spelling.
- **Want the weekly pulse to persist across restarts**: use [`/automation`](../cli/command-automation.md) instead of [`/schedule`](../cli/command-schedule.md), which only runs inside an active session.

## Related

- [/generative_ui](../cli/command-generative-ui.md)
- [/learn](../cli/command-learn.md)
- [Marketplace](../customize/marketplace.md)
- [Getting started with Knowledge Work](./knowledge-work.md)
- [Draft a launch brief from messy files](./draft-a-launch-brief.md)
