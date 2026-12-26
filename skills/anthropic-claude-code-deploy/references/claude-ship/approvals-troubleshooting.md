<!-- source: https://code.claude.com/docs/en/approvals-troubleshooting.md / last verified: 2026-12-26 -->

# Troubleshoot Claude Approvals

When no check appears, the check doesn't pass, a policy file is refused, or a classifier gives no answer.

## Signature / Usage

Commands as the official page writes them inline:

```text
@claude approvals rerun
```

## Options / Props

No check:

| Cause | What to do |
|-------|------------|
| Draft | Mark ready |
| File not at `.claude/approvals.yml` on the default branch with `version: 1` | Move it |
| Nothing happened since the file merged | Push a commit |
| Observe mode, non-default base branch | Expected (unless policy/classifier files change) |
| Enforced, no rule covers any changed file | See how rules combine |
| Claude says Approvals "did not run on this change" | Follow it (e.g. split a move in or out of covered paths into add and remove pull requests) |
| "More than one Claude organization is connected" | Owner or Claude Ship admin clicks **Connect**, then push |
| Organization checks | Availability, app access and linking (**Git providers**), **Approvals** turned off on the Claude Ship page |
| GitHub IP allow list | Allow all of Anthropic's outbound addresses, then push |

Refused policy files:

| Title | Fix |
|-------|-----|
| **This change breaks a policy file** | In this pull request |
| **Default branch policy file cannot be used** / **must be version 1** / **is too large** | New pull request (its check also fails; someone who can bypass merges it) |
| **A policy file cannot be used** | The directory's file on the default branch |

Refusal messages:

| Message | Fix |
|---------|-----|
| "no key of this name is read at this place" | Check spelling and level |
| "this names no fact and no usable classifier" | Check the fact or that `.claude/classifiers/<name>/def.yml` loads |
| "a condition has no NOT" | Use the opposite operator |
| "a login goes in single quotes inside a condition" | Quote logins; bots as `bot:name` |
| "no local has this name" | Define the local |
| "this is not YAML" | Check quotes, brackets, tabs |

## Notes

- One refusal makes the whole policy file unusable. After a fix, wait five minutes, then rerun on each stale open pull request (forks: add the full SHA).
- Still not passing after resolving a thread: check the `findings` list names you; after editing it, wait five minutes, reopen the thread, and have a listed person resolve it, or push a fix.
- Check passes but GitHub blocks: a GitHub branch rule needs a review the policy doesn't.
- Classifier: a budget hit means split the pull request or raise `time`/`cost`; titles: **A classifier definition is not valid**, **A classifier's definition cannot be used**, **Cannot evaluate: classifier outside advisory**, **... reached its run limit** (push a diff change or rerun; a rerun can discard every classifier's result).

## Related

- [Work with Claude Approvals on a pull request](./approvals-pull-requests.md)
- [Set up Claude Approvals](./approvals-setup.md)
- [Claude Approvals policy file reference](./approvals-policy.md)
