<!-- source: https://code.claude.com/docs/en/approvals.md / last verified: 2026-12-26 -->

# Claude Approvals

Claude Approvals is a check on GitHub pull requests that reports who still has to approve. It follows a policy file that can set how many people must approve changes to a path and where Claude may approve. Public beta for Team and Enterprise plans, part of Claude Ship.

## Signature / Usage

A policy is a list of rules in `.claude/approvals.yml`:

```yaml
# .claude/approvals.yml
version: 1
mode: observe
rules:
  - purpose: "A change takes two people, and Claude doesn't approve."
    paths: ["**"]
    verdict: { claude: comments, seats: 2 }
    advisory: [claude/code_review]
```

## Options / Props

| Part | Meaning |
|------|---------|
| `mode: observe` | The check shows what the policy would decide |
| `purpose` | Why the rule exists |
| `paths` | Files the rule matches |
| `seats: 2` | Two people, one of whom can be the author |
| `claude: comments` | Claude doesn't approve |
| `advisory` | Keeps automatic Code Reviews |

A rule can also take a condition reading facts about the pull request (lines changed, opener, target branch) and classifiers' answers. A condition can't read CI results; keep CI as its own required check.

## Notes

- The check is named **Claude Approvals**; its title says what's still needed, e.g. **Waiting on human review from any person (1/2)**; `(observe mode)` titles mean the policy wasn't enforced. Claude also comments with reasons. Where allowed, Claude's approving review comes from `claude[bot]` (or `claude-approvals[bot]` on pull requests `claude[bot]` opened).
- github.com including GitHub Enterprise Cloud. Not available with Zero Data Retention, HIPAA configuration, or CMEK; can't start Approvals with FERPA or Access Transparency settings.
- Anyone who can merge a policy file into the default branch can turn Approvals on (once prerequisites are met). An Owner or Claude Ship admin can turn it off for the organization.
- A pull request can merge without human review if the check is optional, `seats` is `1` or `0` (with `1` the author alone can meet it), GitHub counts Claude's approval toward a one-approval rule, or a rule says `claude: approves`.
- Automatic Code Reviews normally stop on a pull request whose changed files are each under a directory with a policy file, unless a rule for them names `claude/code_review`.
- Billing: usage credits by tokens for the Code Reviews and classifier runs a policy starts, including in observe mode.

## Related

- [Set up Claude Approvals](./approvals-setup.md)
- [Work with Claude Approvals on a pull request](./approvals-pull-requests.md)
- [Claude Approvals and your GitHub rules](./approvals-github-rules.md)
- [Claude Approvals policy file reference](./approvals-policy.md)
- [Claude Approvals classifiers](./approvals-classifiers.md)
- [Troubleshoot Claude Approvals](./approvals-troubleshooting.md)
