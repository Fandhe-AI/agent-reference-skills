# Bundled Skills Catalog

Catalog of skills bundled with Hermes Agent. They are copied into `~/.hermes/skills/` on install and synced on `hermes update` (the sync respects local deletions and user edits).

## Signature / Usage

```bash
# Restore a bundled skill that is missing from your profile
hermes skills reset <name> --restore
```

## Options / Props

Skill names link to the official page of each skill. Descriptions are the short ones from the official catalog list. Bundled skills are installed by default, so there is no install command; restore a missing one with `hermes skills reset <name> --restore`.

### apple

| Skill | Description |
|---|---|
| [`apple-notes`](https://hermesagent.com/docs/user-guide/skills/bundled/apple/apple-apple-notes) | Manage Apple Notes via memo CLI: create, search, edit. |
| [`apple-reminders`](https://hermesagent.com/docs/user-guide/skills/bundled/apple/apple-apple-reminders) | Apple Reminders via remindctl: add, list, complete. |
| [`findmy`](https://hermesagent.com/docs/user-guide/skills/bundled/apple/apple-findmy) | Track Apple devices/AirTags via FindMy.app on macOS. |
| [`imessage`](https://hermesagent.com/docs/user-guide/skills/bundled/apple/apple-imessage) | Send and receive iMessages/SMS via the imsg CLI on macOS. |

### autonomous-ai-agents

| Skill | Description |
|---|---|
| [`claude-code`](https://hermesagent.com/docs/user-guide/skills/bundled/autonomous-ai-agents/autonomous-ai-agents-claude-code) | Delegate coding to Claude Code CLI (features, PRs). |
| [`codex`](https://hermesagent.com/docs/user-guide/skills/bundled/autonomous-ai-agents/autonomous-ai-agents-codex) | Delegate coding to OpenAI Codex CLI (features, PRs). |
| [`computer-use`](https://hermesagent.com/docs/user-guide/skills/bundled/autonomous-ai-agents/autonomous-ai-agents-computer-use) | Drive desktop apps using screenshots and UI controls. |
| [`hermes-agent`](https://hermesagent.com/docs/user-guide/skills/bundled/autonomous-ai-agents/autonomous-ai-agents-hermes-agent) | Use, configure, theme, extend, and orchestrate Hermes Agent. |

### creative

| Skill | Description |
|---|---|
| [`architecture-diagram`](https://hermesagent.com/docs/user-guide/skills/bundled/creative/creative-architecture-diagram) | Dark-themed SVG architecture/cloud/infra diagrams as HTML. |
| [`ascii-video`](https://hermesagent.com/docs/user-guide/skills/bundled/creative/creative-ascii-video) | ASCII video: convert video/audio to colored ASCII MP4/GIF. |
| [`baoyu-infographic`](https://hermesagent.com/docs/user-guide/skills/bundled/creative/creative-baoyu-infographic) | Infographics: 21 layouts x 21 styles (信息图, 可视化). |
| [`claude-design`](https://hermesagent.com/docs/user-guide/skills/bundled/creative/creative-claude-design) | Design one-off HTML artifacts (landing, deck, prototype). |
| [`humanizer`](https://hermesagent.com/docs/user-guide/skills/bundled/creative/creative-humanizer) | Humanize text: strip AI-isms and add real voice. |
| [`manim-video`](https://hermesagent.com/docs/user-guide/skills/bundled/creative/creative-manim-video) | Manim CE animations: 3Blue1Brown math/algo videos. |
| [`p5js`](https://hermesagent.com/docs/user-guide/skills/bundled/creative/creative-p5js) | p5.js sketches: gen art, shaders, interactive, 3D. |
| [`popular-web-designs`](https://hermesagent.com/docs/user-guide/skills/bundled/creative/creative-popular-web-designs) | 54 real design systems (Stripe, Linear, Vercel) as HTML/CSS. |
| [`songwriting-and-ai-music`](https://hermesagent.com/docs/user-guide/skills/bundled/creative/creative-songwriting-and-ai-music) | Songwriting craft and Suno AI music prompts. |

### devops

| Skill | Description |
|---|---|
| [`sdlc-review`](https://hermesagent.com/docs/user-guide/skills/bundled/devops/devops-sdlc-review) | Review Kanban handoffs and route verified outcomes. |

### email

| Skill | Description |
|---|---|
| [`email-inbox-triage`](https://hermesagent.com/docs/user-guide/skills/bundled/email/email-email-inbox-triage) | Triage an inbox: prioritize threads, draft replies safely. |
| [`himalaya`](https://hermesagent.com/docs/user-guide/skills/bundled/email/email-himalaya) | Himalaya CLI: IMAP/SMTP email from terminal. |

### media

| Skill | Description |
|---|---|
| [`youtube-content`](https://hermesagent.com/docs/user-guide/skills/bundled/media/media-youtube-content) | YouTube transcripts to summaries, threads, blogs. |

### note-taking

| Skill | Description |
|---|---|
| [`obsidian`](https://hermesagent.com/docs/user-guide/skills/bundled/note-taking/note-taking-obsidian) | Read, search, create, and edit notes in the Obsidian vault. |

### productivity

| Skill | Description |
|---|---|
| [`document-to-action-items`](https://hermesagent.com/docs/user-guide/skills/bundled/productivity/productivity-document-to-action-items) | Extract cited obligations, deadlines, tasks from documents. |
| [`maps`](https://hermesagent.com/docs/user-guide/skills/bundled/productivity/productivity-maps) | Geocode, POIs, routes, timezones via OpenStreetMap/OSRM. |
| [`meeting-action-items`](https://hermesagent.com/docs/user-guide/skills/bundled/productivity/productivity-meeting-action-items) | Turn meeting notes into cited decisions, owners, tickets. |
| [`microsoft-office`](https://hermesagent.com/docs/user-guide/skills/bundled/productivity/productivity-microsoft-office) | Create, read, and edit Word, PowerPoint, and Excel files. |
| [`pdf`](https://hermesagent.com/docs/user-guide/skills/bundled/productivity/productivity-pdf) | PDF files: create, read, merge, fill, OCR, edit text. |
| [`product-price-monitor`](https://hermesagent.com/docs/user-guide/skills/bundled/productivity/productivity-product-price-monitor) | Watch product, flight, or listing prices; alert on target. |
| [`teams-meeting-pipeline`](https://hermesagent.com/docs/user-guide/skills/bundled/productivity/productivity-teams-meeting-pipeline) | Teams meeting summaries, job replay, Graph subscriptions. |
| [`weekly-review-planning`](https://hermesagent.com/docs/user-guide/skills/bundled/productivity/productivity-weekly-review-planning) | Weekly reset: commitments, stalled work, next-week plan. |

### research

| Skill | Description |
|---|---|
| [`arxiv`](https://hermesagent.com/docs/user-guide/skills/bundled/research/research-arxiv) | Search arXiv papers by keyword, author, category, or ID. |
| [`competitor-news-monitor`](https://hermesagent.com/docs/user-guide/skills/bundled/research/research-competitor-news-monitor) | Watch named companies for material news; cited digests. |
| [`grounded-citations`](https://hermesagent.com/docs/user-guide/skills/bundled/research/research-grounded-citations) | Ground answers and documents in cited, verifiable sources. |

### social-media

| Skill | Description |
|---|---|
| [`xurl`](https://hermesagent.com/docs/user-guide/skills/bundled/social-media/social-media-xurl) | X/Twitter via xurl CLI: raw post search, posting, DM, media. |

### software-development

| Skill | Description |
|---|---|
| [`codebase-inspection`](https://hermesagent.com/docs/user-guide/skills/bundled/software-development/software-development-codebase-inspection) | Inspect codebases w/ pygount: LOC, languages, ratios. |
| [`dogfood`](https://hermesagent.com/docs/user-guide/skills/bundled/software-development/software-development-dogfood) | Exploratory QA of web apps: find bugs, evidence, reports. |
| [`github`](https://hermesagent.com/docs/user-guide/skills/bundled/software-development/software-development-github) | GitHub via gh CLI: PRs, issues, reviews, repos, auth. |
| [`requesting-code-review`](https://hermesagent.com/docs/user-guide/skills/bundled/software-development/software-development-requesting-code-review) | Pre-commit review: security scan, quality gates, auto-fix. |
| [`simplify-code`](https://hermesagent.com/docs/user-guide/skills/bundled/software-development/software-development-simplify-code) | Parallel 4-agent cleanup of recent code changes. |
| [`spike`](https://hermesagent.com/docs/user-guide/skills/bundled/software-development/software-development-spike) | Throwaway experiments to validate an idea before build. |
| [`systematic-debugging`](https://hermesagent.com/docs/user-guide/skills/bundled/software-development/software-development-systematic-debugging) | 4-phase root cause debugging: understand bugs before fixing. |
| [`test-driven-development`](https://hermesagent.com/docs/user-guide/skills/bundled/software-development/software-development-test-driven-development) | TDD: enforce RED-GREEN-REFACTOR, tests before code. |

### web

| Skill | Description |
|---|---|
| [`blocked-page-recovery`](https://hermesagent.com/docs/user-guide/skills/bundled/web/web-blocked-page-recovery) | Use when a fetch fails: 403/429, paywall, WAF, bot wall. |

## Notes

- A skill missing from `~/.hermes/skills/` is still shipped with Hermes; restore it with `hermes skills reset <name> --restore`.
- The catalog is generated by `apps/docs/scripts/generate-skill-docs.py`; a skill present in the repo but absent here means the catalog has not been regenerated.
- Each skill also has a dedicated page under `user-guide/skills/bundled/<category>/` on the official site; their `SKILL.md` contents are not reproduced here.
- Hermes bundled skills are Hermes Agent's own `SKILL.md` procedure files, distinct from Claude Code Agent Skills.
- Source: https://hermesagent.com/docs/reference/skills-catalog (v1.0.8, retrieved 2026-12-24; v1.0.8 -> v1.1.1 differences applied 2026-12-26)
- v1.0.3: `google-workspace` is no longer in the bundled catalog; it moved to the optional skills (install with `hermes skills install official/productivity/google-workspace`). See the optional skills catalog.

### Migration (v0.22 -> v0.23)

Migration (v0.22 -> v0.23): these v0.22 bundled skills are no longer in the bundled catalog and appear in the optional catalog instead: `opencode`, `design-md`, `gif-search`, `songsee`, `box`, `llm-wiki`, `hermes-agent-skill-authoring`, `inspecting-hermes-desktop-dom`, `node-inspect-debugger`, `python-debugpy`. `microsoft-office` (Word, PowerPoint, Excel) is new, and `docx`, `powerpoint` and `xlsx` are no longer listed. `airtable` and `notion` are no longer in this catalog.

## Related

- [Optional Skills Catalog](./optional-skills-catalog.md)
- [Skills Hub](./skills-hub.md)
- [Automation Blueprints Catalog](./automation-blueprints-catalog.md)
