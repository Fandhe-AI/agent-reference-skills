<!-- source: https://claude.dev/champion-kit/ / last verified: 2026-12-23 -->

# Champion kit

A kit for the engineer everyone asks about Claude Code: demos for your repo, a playbook, a plugin that does the prep, and a report for your lead. It is not a second job, a rollout (admins and leads own that), a support role, or a schedule.

## Signature / Usage

Install the companion plugin, then type `/champion-kit:` in a new session to see its commands:

```bash
claude plugin install champion-kit@claude-plugins-official
```

First demo (about 2 minutes): pick a file nobody fully understands, and ask its owner "Is that right?".

```text
Explain @path/to/file and where it is called from
```

## Options / Props

Four steps that describe how people work (not a benchmark or ranking; step 0, "Gated", means no access yet):

| Step | How people work | What is in the way | Guardrails to keep |
| --- | --- | --- | --- |
| 1 Assisted | One engineer, one agent; reads nearly every change | Attention: no way for Claude to check itself | Spend caps, managed settings, plan mode |
| 2 Parallel | Several agents, each in its own worktree; review final diffs | Review load | Tests, lint, typecheck, end-to-end checks, one quality bar |
| 3 Supervised autonomy | Claude writes nearly all code; ask what context was missing | Trust in the loop; token spend | Automatic code and security review, sandboxing, CLAUDE.md and skills |
| 4 AI-native | Claude starts most agents; many run unattended | Choosing what to automate | Cost controls and model selection |

Playbook:

| Play | Smallest version |
| --- | --- |
| Office hours | One open hour and a shared doc for questions |
| Spot patterns worth sharing | One person shares one time saver |
| Add a question to retros | Ask what context Claude was missing |
| Find your next champion | Ask one person who already helps others |
| Improve onboarding | Run `/team-onboarding` once and hand over the result |
| Help people climb the steps | One person, one move |
| Team skills library | Shared CLAUDE.md with test commands and three conventions |
| Hackathon | Two hours with one team; every project checks its own work |

When it stalls:

| Problem | What to do |
| --- | --- |
| People ignore my nudges | Send two specific nudges instead of ten generic ones: name a real task and ask for ten minutes at most. Then go through someone they already trust, and let it go |
| The channel went quiet | Post one failure of your own this week, and ask one person directly instead of broadcasting |
| I'm the only one posting | Tag one person a week with a specific ask; offer to help with the wording and thank them publicly |
| People try it once and vanish | Run `/champion-kit:climb` for them, sit with them for fifteen minutes on something they have been avoiding, and check that `/init` has been run on the repo |
| I'm drowning in DMs | Ask them to post the question, answer in the channel, and DM the link; find a second champion early |
| My demo flopped | Practice the recovery before the next demo, and post what broke and how you recovered |
| My lead wants proof | Run `/champion-kit:maturity` and share the report; ask your admin for team totals (see Notes) |
| Someone senior is against it | Ask "What would you need to see?", find out what they are protecting, and offer one contained demo on their terms. Don't go around them |
| Reviewers are drowning | Ask what is worst (size, quality, or authors who can't explain their diff), move checks upstream with a `/precommit` skill and `/code-review`, and keep ownership with whoever opened the PR |
| Someone asks what it costs | Send the costs page, agree on the question a small pilot should answer before it starts, and ask your admin about spend limits |
| We already have a tool | Ask "What would you never hand to it?" and show that |

Plugin commands (none need arguments):

| Command | Purpose |
| --- | --- |
| `/champion-kit:hackathon` | Plan a hack day around the backlog or starter ideas |
| `/champion-kit:office-hours` | Set up office hours, agenda and answer write-up |
| `/champion-kit:patterns` | Find repeats worth turning into rules or skills |
| `/champion-kit:climb` | Find which step a person or team is on and what to try next |
| `/champion-kit:faq` | Turn repeat questions into one findable answer |
| `/champion-kit:maturity` | Score the organization with evidence and write an HTML report |
| `/champion-kit:routines` | Give `/schedule` lines for recurring checks |

Routines are scheduled tasks that run unattended in the cloud on your claude.ai account and usage: weekly patterns digest, monthly stale-guidance check, weekly question digest, quarterly maturity check, and a monthly lead update draft. Their prompts ask for report-only output, but these are instructions only, and a new task includes all your connectors by default, so remove those it does not need.

## Notes

- Signs it is working include open questions, others sharing examples, teammates helping each other, and a lead raising it unprompted.
- Demo ideas by step: plan before editing (`claude --permission-mode plan`, or Plan in the desktop mode selector); `/rewind` (restores files changed by edit tools, not by shell commands or subagents, so commit first); `claude agents` (research preview); `claude --worktree <name>`; `/goal`, `/batch`, `/loop`, `/schedule` (cloud, claude.ai sign-in, research preview); `claude -p` in CI; Claude Tag.
- For unattended or CI demos, keep the first run read-only: limit tools (`--tools "Read,Grep,Glob" --disallowedTools "mcp__*"`), treat PR, issue, log and file text as data rather than instructions, and never add a flag that skips permission prompts.
- Run the plugin commands in Manual mode: their instructions to ask before reading history, creating events or writing files are not guarantees. If the plugin is not listed, add the marketplace with `/plugin marketplace add anthropics/claude-plugins-official`, or ask your admin whether it is allowed.
- Lead asks for proof: team totals come from the analytics dashboard (Team and Enterprise); skip leaderboards and do not lead with lines of code. Coming from another tool: `/import` (preview with `/import --dry-run`), not available through a cloud provider.
- Previously published at https://code.claude.com/docs/en/champion-kit, which now redirects (HTTP 308, checked 2026-12-23).
- Source: https://claude.dev/champion-kit/ (fetched 2026-12-23)

## Related

- [communications-kit](./communications-kit.md)
