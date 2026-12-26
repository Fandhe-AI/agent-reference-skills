<!-- source: https://code.claude.com/docs/en/claude-ship.md / last verified: 2026-12-26 -->

# Claude Ship

Claude Ship is a set of agents that help get a team's GitHub pull requests ready to merge: Code Review finds problems, PR Steward pushes fixes, and Claude Approvals applies your approval policy. Your settings and GitHub branch rules determine what merges. Team and Enterprise plans.

## Signature / Usage

Claude Ship settings: `https://claude.ai/admin-settings/claude-ship` (needs an Owner role or the **Claude Ship Admin** permission). To get a review and fixes locally on one of your own pull requests, run `/ship` in Claude Code:

Commands as the official page writes them inline:

```text
/ship
```

## Options / Props

| Agent | What it does | Availability |
|-------|--------------|--------------|
| Code Review | Reads a change alongside the surrounding code and posts findings as inline comments, ranked by severity | Generally available |
| PR Steward | Works on failing checks, merge conflicts, and review comments from people and review bots; pushes commits with fixes. Designed not to approve or merge | Public beta |
| Claude Approvals | A check that reports who still has to approve; its policy file can set how many people must approve a path and where Claude can post an approving review | Public beta |

## Notes

- The agents aren't available to organizations with Zero Data Retention enabled, the HIPAA configuration applied, or customer-managed encryption keys. Approvals has more limits.
- Turn on one agent at a time in one repository, in this order: Code Review, PR Steward (start the repository at **Manual (@claude steward)**; PR Steward has no spend limit of its own until you set one), then Claude Approvals (start in observe mode, which is billed).
- The Claude Approvals check blocks a merge only where you make it a required check in GitHub, and normally not in observe mode. With GitHub auto-merge or a merge queue and a policy that doesn't require a person's approval, a change can merge without anyone acting.
- Claude Ship uses AI and may miss bugs, security vulnerabilities, or other issues.
- If you already use Code Review, its settings moved to **Organization settings > Claude Ship**. Once `.claude/approvals.yml` is on the default branch, automatic reviews normally stop on a pull request unless a matching rule names the `claude/code_review` classifier (enforced policies and observe mode alike).
- Delegation (Enterprise plan): in **Organization settings > Roles** add a role with **Claude Ship Admin** set to **Can manage**, add a group with that role and the member, then set the member's role to **Custom** (they lose their built-in role). Claude Ship admins manage all three agents for all repositories and view analytics; they can't add usage credits or change organization spend limits.
- Billing: each agent bills tokens to the organization's usage credits, separately from the plan's included usage. Approvals bills classifier runs and the Code Reviews a policy asks for. Turning off usage credits doesn't stop an agent that's on from running and billing.
- Turn off in this order: Approvals (first, because a policy can start billed reviews where Code Review is off), PR Steward, Code Review. `/ship` and `/steward` stay on after the agents are turned off.

## Related

- [PR Steward](./pr-steward.md)
- [Claude Approvals](./approvals.md)
- [/ship and /steward](./ship-command.md)
- [Code Review](../cicd/code-review.md)
