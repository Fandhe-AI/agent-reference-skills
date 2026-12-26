<!-- source: https://code.claude.com/docs/en/ship-command-troubleshooting.md / last verified: 2026-12-26 -->

# Troubleshoot /ship and /steward

Look up a message or symptom: a missing command, nothing committed or pushed, a watch that didn't start, or one that stopped.

## Signature / Usage

```json
{
  "env": {
    "CLAUDE_CODE_DISABLE_SHIP": "1"
  }
}
```

(Turns off the built-in `/ship` and `/steward`, e.g. to keep a custom command of the same name; v2.1.331+. Remove any `"off"` entry for your command under `skillOverrides` first. For only `/ship`, set `"ship-local": "off"`, v2.1.333+.)

## Options / Props

| Symptom or message | What to do |
|--------------------|------------|
| `/ship` missing or `Unknown command: /ship` | `claude update`, restart (twice), check `disableBundledSkills`, `skillOverrides`, `CLAUDE_CODE_DISABLE_SHIP`, feature-flag fetching; use the CLI for cloud sessions |
| `Skill "ship-local" is disabled via skillOverrides` | Remove the entry |
| `This session was started by another session` / `Nothing started. /ship starts only from a line that you type` | Type it yourself in your own interactive session (not `claude -p`) |
| `Bundled skills are disabled by your organization's policy` | Owner turns on **Plugins and skills** |
| `GitHub CLI (gh) isn't installed` / `isn't signed in` | Install, `gh auth login` |
| `For a public repository /ship doesn't commit anything for you` | Commit on a non-default branch yourself |
| `By its name, this file may hold secrets` | Commit it yourself if safe, else `git stash push -u -- <file>` |
| `Your work changes files that can run code or set rules elsewhere` | Commit yourself |
| `you're on the default branch, which /ship never pushes` | Move commits to a new branch |
| `Nothing pushed` / `/ship didn't commit your uncommitted work` with an open pull request | Run the printed `git push` line or `/ship` again |
| `may land merge request` / `may land pull request` | Turn off auto-merge or auto-complete (bitbucket.org: leave the merge queue), then commit and push |
| `A permission rule or a hook in this session applies` | Push yourself, then `/steward` |
| `Nothing pushed: the sandbox is on` | Follow the message or push yourself |
| `rejected your token` / `rejected your sign-in` | Replace the saved token, rerun the command |
| `terminal prompts disabled` | `gh auth setup-git` (GitHub) or set a git credential helper, sign in with `git push --dry-run origin HEAD`, then `/steward` |
| `Claude Code did not run this` / `Not run · permission denied` | A watch limit or your rule or hook refused a step |
| `1 comment not read` | `/steward +<botname>`, or tell Claude what to change |

## Notes

- Watch didn't start: branch has no pull request; branch not checked out; PR Steward label present (stop PR Steward and pull); `bypassPermissions` or background session; bad `PATH` entry or a `PATH` folder inside the checkout; `gh` older than 2.63; deny rule on `git push`; project hooks that could approve commands; Windows without Git for Windows or Claude Code older than v2.1.339; someone else opened the GitHub pull request. `/ship` can still review.
- `Stopped watching ... because` reasons include: cancelled (`Esc`, `/tasks`), session resumed or moved, `/loop` replaced it, new `/ship`, deny rule, about seven days, turn ended without a next check-in, plan mode, background session, `you asked`, or a file the watch relies on changed (git settings, `.claude/settings.local.json`).
- Bot names for `+botname`: GitHub username without `[bot]`; GitLab username; bitbucket.org display name without spaces and punctuation; Data Center profile URL name; Azure DevOps email or account ID.
- Limited watch (API key, cloud provider, etc.): conflicts and pushes only; no replies, resolves, re-runs, or CI logs.
- Adapted: the official page adds a hook-skipping flag to the `git push --dry-run` sign-in command; it is left out here so that repository hooks run.
- Self-signed CA on a self-hosted server: set `NODE_EXTRA_CA_CERTS`.
- Don't edit the repository's `.claude/skills/steward/SKILL.md` because of a "custom command not loaded" message.

## Related

- [Get a pull request ready with /ship and /steward](./ship-command.md)
