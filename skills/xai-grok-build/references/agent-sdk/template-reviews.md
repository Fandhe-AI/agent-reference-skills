---
source: https://docs.grok.com/build/agents-window/agent-sdk/templates/reviews
---

# Review and triage templates

Each template is one model turn. A review template reads the diff and posts one comment, and the triage template comments on a ticket you already filed.

## Signature / Usage

Scaffold (swap the folder and the `--template` id for the row you want):

```text
agent-sdk init ./security-reviewer --template security-reviewer \
  --var repos=acme/api
```

Try it locally:

```text
agent-sdk dev --cursor-events --repo acme/api
agent-sdk github replay https://github.com/acme/api/pull/12 --dir .
```

Run the smoke evals:

```text
agent-sdk eval
```

Deploy from the agent's git checkout:

```text
agent-sdk login
agent-sdk deploy --cursor-events-repo acme/api
```

Change the watched repositories later without a redeploy:

```text
agent-sdk deployment update my-agent --event-repo acme/api --event-repo acme/web
```

Triage a tracker:

```bash
curl -X POST http://127.0.0.1:3000/triage-agent/v1/channels/queue/issue \
  -H 'content-type: application/json' \
  -d '{
    "identifier": "ENG-142",
    "title": "CSV export returns 500",
    "description": "Export has returned 500 since this morning."
  }'
```

## Options / Props

| Template | `--template` id | What it posts | Channel |
| - | - | - | - |
| Security reviewer | `security-reviewer` | One comment on exploitable bugs, such as injection, authz bypass, secret leaks, SSRF, and RCE | GitHub |
| Thermo review | `thermo-review` | One comment on bugs, breaking side effects, and unintended feature exposure | GitHub |
| Thermo quality review | `thermo-quality-review` | One comment on structure, such as missing abstractions, deep nesting, and files past 1,000 lines | GitHub |
| Triage | `triage-linear`, `triage-jira`, or `triage` | A `Triage:` comment, a bug priority, and a duplicate link when titles match | Linear or Jira |

## Notes

- `triage` is short for `triage-linear`. No review template comments on style, and the quality template doesn't argue about behavior. The Agentic Approver template is separate: it applies an owners policy instead of posting one findings comment.
- `--var repos` is only for `security-reviewer`. Name repositories already connected in Grok Build, separated by commas; they must share one owner. `init` writes that list to `bot/lib/repos.ts`.
- Connect GitHub for the repositories you watch (Grok Build Settings or https://grok.com/dashboard), then sign the host in with `agent-sdk login`. You need pull access to replay. The channel skips drafts, writes the diff to `pr/diff.patch`, and starts a turn. The model calls `post_findings` once, and that call writes the GitHub comment. Chat replies stay in the playground.
- Eval sessions skip the GitHub write. Edit `bot/instructions.md` for what counts as a finding, and `evals/review.eval.ts` for the smoke cases.
- Repeat `--cursor-events-repo` for each repository, and every repository must share one owner. The deployment watches those repositories through your team's Grok Build GitHub connection.
- Triage template: it runs after someone files a ticket. Connect Linear or Jira under MCP in the Grok Dashboard, then run `agent-sdk dev` and open `/queue/issue` in the playground. For create webhooks, set `LINEAR_WEBHOOK_SECRET` or `JIRA_WEBHOOK_SECRET` and point the provider at `/v1/channels/webhook` on the deployed alias. `record_triage` comments on the issue that started the session. Edit `bot/skills/triage-rubric.md` for kinds and what `urgent` means on your team. Eval sessions skip tracker writes.
- These templates belong to the Grok Build Agent SDK, distinct from Claude Code, OpenAI Codex, and OpenCode review features.
- Source: https://docs.grok.com/build/agents-window/agent-sdk/templates/reviews (retrieved 2026-12-07)

## Related

- [Agentic Owners template](./template-agentic-owners.md)
- [GitHub agents](./guide-github.md)
- [Webhook agents](./guide-webhooks.md)
- [Quickstart](./quickstart.md)
