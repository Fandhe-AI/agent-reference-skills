<!-- source: https://code.claude.com/docs/en/pr-steward-pull-requests.md / last verified: 2026-12-26 -->

# Work with PR Steward on a pull request

What PR Steward adds to a pull request, how to instruct it, start or stop it, and limit what it does.

## Signature / Usage

Start a comment with `@claude` on a pull request you opened to give instructions:

```text
@claude only fix the lint failures. I'm still working on the tests.
```

Keep PR Steward off a pull request from the start (put it in the description; remove it to start later):

```html
<!-- claude-pr-steward-disable -->
```

Repository instructions, `.claude/skills/steward/SKILL.md` on the default branch:

```markdown
---
name: steward
description: House rules for PR Steward in this repository
user-invocable: false
disable-model-invocation: true
---

- Work on failing checks, merge conflicts, and Important findings from Code Review.
- Leave comments from human reviewers to the author.
- Regenerate `package-lock.json` with `npm install`. Don't edit it directly.
- The `e2e-nightly` check is flaky. Re-run it once before you look for a cause.
```

## Options / Props

Commands (start of a top-level comment on an open pull request; write access required):

| Comment | What it does |
|---------|--------------|
| `@claude stop` | Stops PR Steward (the whole comment) |
| `@claude steward stop` or `@claude unwatch` | Stops PR Steward |
| `@claude steward` | Starts PR Steward |
| `@claude babysit`, `@claude watch`, `@claude babysit stop`, `@claude watch stop` | Other spellings |
| `@claude steward mute` / `@claude steward unmute` | Mute / unmute progress comments (only text of the comment) |

Additions to a pull request (comments as `claude[bot]` on github.com):

| Item | When |
|------|------|
| `claude-pr-steward-watching` label | While watching |
| `claude-pr-steward-is-working` label | While working |
| `claude-pr-steward-muted` label | Muted |
| Comment headed **Claude PR Steward** | First start |
| Progress comments | Before and after a piece of work |
| Commits authored and committed by `Claude <noreply@anthropic.com>` | When it pushes a fix |

Your own setting (**Settings > Code > PR Steward**; needs a connected GitHub account):

| Option | Behavior |
|--------|----------|
| **Off** | Starts only when you add the label or comment `@claude steward` yourself |
| **Only when tagged** | Starts when you or a teammate with write access does that |
| **Act on its own** | Starts on each eligible pull request, even in **Manual** repositories |
| **Customize** | Follows each repository's start setting; toggles for **Failing CI and merge conflicts**, **Findings from Code Review and other review bots**, **Reviewer comments** (with **Reply and resolve threads**), **Include your draft PRs** |

## Notes

- Default behavior (no instructions): fixes a failing check in code the pull request touches; re-runs a flaky failed job once; merges the base branch on conflicts (and can when behind); regenerates lockfiles and generated files; pushes small review requests and resolves the thread; replies to large or design requests without pushing; replies and resolves optional Code Review findings without pushing for them alone; picks an approach itself. With the CI toggle on, **Update your branch from the base** is **When it falls behind**, **Only on conflicts**, or **Never**.
- Saved personal instructions: **Instructions for Steward**, up to 1,000 characters.
- It also reads `CLAUDE.md`, `.claude/CLAUDE.md`, `.claude/rules/`, and `AGENTS.md` at the repository root, from the default branch. `/ship` and `/steward` read the same steward file (from your checkout).
- Priority: whether it starts is decided by your setting and **Include your draft PRs**; after start, the repository file beats your settings, your pull request comments beat your settings, and a comment asking it to stop or hold off also overrides the file. A muted switch in your settings keeps it muted even after `@claude steward unmute`.
- It stays stopped after a stop, even on later pushes or comments.
- Undo a fix: stop PR Steward first (otherwise it can make the same fix again), then revert the commits by `Claude <noreply@anthropic.com>`.
- Anyone GitHub lets remove labels can stop it by removing the label.

## Related

- [PR Steward](./pr-steward.md)
- [Set up PR Steward](./pr-steward-setup.md)
- [Troubleshoot PR Steward](./pr-steward-troubleshooting.md)
