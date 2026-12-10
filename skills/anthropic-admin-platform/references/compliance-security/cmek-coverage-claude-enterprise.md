<!-- source: https://platform.claude.com/docs/en/manage-claude/cmek-coverage-claude-enterprise / last verified: 2026-12-10 -->

# What CMEK covers on Claude Enterprise

Lookup of which Claude Enterprise data a customer-managed encryption key encrypts, what turns off or changes for users, and what stays under Anthropic's key. Beta and research preview features might not be covered and can break in CMEK organizations; the list is not exhaustive.

## Signature / Usage

Snippet taken from https://platform.claude.com/docs/en/manage-claude/cmek-troubleshooting (message shown on claude.ai when adding a key fails):

```text
The encryption key couldn’t be added.
```

## Options / Props

Encrypted with your key:

| Data |
| --- |
| Chat content, including skills and plugins |
| Chat attachments and project attachments |
| Artifact content in conversations and the Artifacts tab, including Claude Design, Claude Slides, Claude Docs, Claude Data, and (beta) design systems, Claude Motion, Claude Sheets, Claude Whiteboards |
| Claude Code on the CLI, including message content |
| Cowork in Claude Desktop |
| Chats in the unified Claude experience (chat and Cowork together) on the web, in Claude Desktop, and in the mobile apps |
| Office agents, including Claude for Outlook |
| Scheduled tasks in the unified Claude experience: each task's name and instructions, and the content of its runs |
| Claude in Chrome |
| Claude Science (beta) |
| Plugins API (beta) plugin versions: description, release notes, components, files |
| Compliance API local session transcripts from sessions on users' machines; if the key can't be used the messages endpoint returns 503 Service Unavailable instead of transcript content, session metadata is still listed |
| Backups and snapshots (inherit the key) |

Turned off or changed:

| Feature | What people see |
| --- | --- |
| Claude Code on the web | Off; new sessions can't start even if an admin turns the product on |
| Claude Code Desktop | Off by default; an owner can turn it on for local sessions under claude.ai > Organization settings > Claude Code |
| Code Review | Off; doesn't run on pull requests |
| Artifact publishing and sharing | Changed; shareable within the organization, not publicly |
| Analytics: skills and connectors | Changed; admin analytics (claude.ai dashboard and Claude Enterprise Analytics API) don't include usage in chat (including the unified Claude experience), hide names of custom connectors, and replace names of custom skills and plugins with a placeholder |
| Response ratings (thumbs up/down) | Off |
| Skill and plugin security scanning | Off; can't be turned on, skills and plugins install without a scan |
| OpenTelemetry export from Cowork sessions in the cloud | Off; in the unified Claude experience this includes cloud runs of scheduled tasks and the cloud part of a chat |
| Computer access | Off; the setting can't be turned on (it lets Claude use a member's computer in cloud runs of scheduled tasks and in web / mobile chats; it doesn't govern chats in Claude Desktop; Claude in Chrome has its own setting) |
| Claude in Slack (beta) | Off; Claude declines requests even if an admin turns it on |
| Analytics: smart reports and contribution metrics | Off regardless of admin settings (Claude smart reports; Claude Code contribution metrics from GitHub, beta) |
| Claude Security (beta) | Off regardless of admin settings |
| Standalone Claude Design app (being deprecated) | Not supported |

Encrypted with Anthropic's key (features stay available; you can turn off some in Settings):

| Data | Details |
| --- | --- |
| Existing data before key setup | Written before the key takes effect |
| Standalone Claude Design app (being deprecated) | claude.ai/design is not supported with CMEK and its data might not be under your key; the app is closing. Claude Design in conversations and the Artifacts tab is under your key |
| Personal preferences and Cowork Global instructions | "Instructions for Claude" section and Cowork Global instructions; account level, shared across all of a user's organizations |
| Account data for users | Names, email addresses, profile pictures, device names |
| Preserved records | Anthropic can preserve specific records in three narrow cases |
| Claude Code telemetry | Through an LLM gateway or proxy (custom `ANTHROPIC_BASE_URL`) CMEK does not apply; set `DISABLE_TELEMETRY` to `1` to turn it off |

## Notes

- For Claude Platform see the Claude Platform coverage page.
- Source: https://platform.claude.com/docs/en/manage-claude/cmek-coverage-claude-enterprise (retrieved 2026-12-10)
- Source (snippet): https://platform.claude.com/docs/en/manage-claude/cmek-troubleshooting (retrieved 2026-11-14)

## Related

- [cmek.md](./cmek.md)
- [cmek-coverage-claude-platform.md](./cmek-coverage-claude-platform.md)
- [cmek-data-retention.md](./cmek-data-retention.md)
- [cmek-how-it-works.md](./cmek-how-it-works.md)
- [cmek-troubleshooting.md](./cmek-troubleshooting.md)
