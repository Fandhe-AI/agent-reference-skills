<!-- source: https://code.claude.com/docs/en/approvals-pull-requests.md / last verified: 2026-12-26 -->

# Work with Claude Approvals on a pull request

What check titles mean, comment commands, and pull requests from Claude and forks.

## Signature / Usage

Commands go in a new comment; write access required. A 😕 reaction means the command wasn't carried out in full.

Commands as the official page writes them inline:

```text
@claude approvals rerun
@claude approvals rerun claude/code_review
@claude approvals rerun repo/change_risk
@claude approve
@claude approvals resolve <ids>
```

## Options / Props

| Command | What it does |
|---------|--------------|
| `@claude approvals rerun` | Re-evaluates the latest commit; classifiers can run again (billed). Alone on the first line; forks need the full SHA as the only text |
| `@claude approvals rerun <classifier>` | Reruns one classifier (billed); non-draft, not observe mode |
| `@claude approve` | Can count as your approval of the latest commit (add full SHA to name a commit; required for forks); the only text |
| `@claude approvals resolve <ids>` | Closes findings (1 to 8 IDs such as `f-1a2b3c4d`) if the `findings` list names you |

Check titles:

| Title | What to do |
|-------|------------|
| **Waiting on human review from any person (1/2)** | A writer approves (the author usually counts as one) |
| **Claude's approval still stands; dismiss it** | Dismiss Claude's review |
| **Waiting for Code Review** / **Waiting for classifiers** | Wait |
| **A classifier had no result** / **has not run** | Rerun the check |
| **Held by Code Review's findings** | Fix and push (or resolve threads if `findings` names you) |
| **Held by** a purpose / **Held by a policy rule** | Ask the maintainer what the rule needs, then push |
| **No rule applies to ...** | Ask for a rule with no `if` covering the file, then rerun |
| **This change breaks a policy file** / **Default branch policy file cannot be used** | Fix the policy file |
| **Passed; no approval from Claude** | If GitHub requires approval, ask a person |
| **Nothing ran, not blocking: no file is covered** | Ask the maintainer to cover the files |
| **Observe mode ended: not evaluated yet** | Push or rerun (an auto-merge pull request can merge at once if it passes) |

## Notes

- For other titles read the check's summary. A failed Code Review from an earlier commit can still hold the check after a fix: comment only `@claude review`.
- Observe mode ends neutral (passing) but can wait, fail, be withheld, or be missing: policy/classifier-file changes can wait for one person, a broken default-branch policy fails it, and pull requests into non-default branches normally get no check.
- `@claude approvals rerun` from a GitHub App bot starts an evaluation (billed) but doesn't vouch for a fork commit. Withdraw an `@claude approve` by editing or deleting the comment (edited comments don't count). After three answers on the same diff, a custom classifier normally repeats its last answer until a diff-changing push.
- Pull requests opened by `claude[bot]` can show **Passed; no approval from Claude** until you install the Claude Approvals GitHub App (GitHub organization owner) and link it to the Claude organization (an Owner or Claude Ship admin who owns the GitHub organization); the check is still reported by the Claude GitHub App.
- Forks: until a maintainer (write access) vouches with `@claude approvals rerun <full SHA>`, no classifier answer counts (title can read **No classifier result counts on this commit**); a pass also needs a separate approval by a maintainer other than the opener. **Cannot tell who wrote this change** appears with `"!pr/authors"` rules: follow the summary.

## Related

- [Claude Approvals](./approvals.md)
- [Troubleshoot Claude Approvals](./approvals-troubleshooting.md)
- [Claude Approvals policy file reference](./approvals-policy.md)
