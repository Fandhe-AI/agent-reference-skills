---
source: https://docs.grok.com/build/agents-window/security-review
---

# Security review

Security Review checks pull requests for security bugs, risky patterns, and vulnerabilities before they merge. Security Reviewer agents run on Automations, and the `/review-security` skill runs the same review from your own agent before you push.

## Signature / Usage

Check in a threat model file (see the threat-models page):

```text
.grok/SECURITY_REVIEW.md                # Always included
.grok/security_review/auth.md           # Always included
services/
  payments/
    .grok/SECURITY_REVIEW.md            # Included when reviewing payments files
```

## Options / Props

### Source control support

| Source control provider | Security Review | Bugbot |
| :---------------------- | :-------------- | :----- |
| Origin | Supported | Supported |
| GitHub | Supported | Supported |
| GitLab | Supported | Supported |
| Bitbucket Cloud | Supported | Supported |
| Bitbucket Data Center | Not supported | Supported on Teams and Enterprise; automatic reviews only; no `bugbot run`, `cursor review`, or Autofix |
| Azure DevOps Services | Not supported | Supported (public beta) |

### Analytics metrics

| Metric | Meaning |
| :----- | :------ |
| **Vulnerabilities found** | The number of security findings reported by agents. |
| **Issues fixed** | The number of findings that were resolved after they were reported. |
| **Resolution rate** | The percentage of reported findings that were fixed. |

## Notes

- Setup: open the Security Review page in Automations (https://cursor.com/automations/from-cursor/security-review) to create and configure Security Reviewer agents. Security Reviewer agents require Cloud Agents.
- Triggers: Security Reviewer agents support Git-based Automations triggers, including pull request and merge request events.
- Security checks: built-in checks; enable or disable individual checks based on what each agent should review.
- Custom instructions give each agent more context: types of issues to prioritize, project-specific security expectations, or how the agent should behave.
- Tools and MCPs: a Security Reviewer needs at least one tool or MCP before you can save it. Use them to send vulnerabilities to a Slack channel, issue tracker, or another connected system; add custom instructions on when and how to use each MCP; give the agent extra context before it reports a finding.
- Environment setup: both Grok Build-managed hosting and Cloud Agents are used. If a team requires Self-Hosted Machines then scans remain on Cloud Agents.
- Billing: Security Reviewer agents are billed at the team usage level; usage is charged to the team's usage pool, and agents run under a shared team service account, so they don't affect any individual user's usage.
- To determine whether an issue was fixed, Grok Build uses LLMs to review incremental diffs and assess whether the flagged issue was resolved.
- Viewing runs: the Security Review page lists **Recent Runs** (when an agent ran, which tools it used, final status, duration). Open a run to inspect the underlying Cloud Agent. A review that ran on Grok Build-managed hosting has no Cloud Agent; opening it shows a read-only view of the review session.
- To scan code that's already merged and patch what you find, use Vulnerability Remediation.
- Grok Build Security Review is a different product from Codex Security (openai-codex) and from Claude Code's security review features (anthropic-claude-code*).
- Source: https://docs.grok.com/build/agents-window/security-review (retrieved 2026-12-24)

## Related

- [security-review-threat-models.md](./security-review-threat-models.md)
- [security-review-run-in-agent.md](./security-review-run-in-agent.md)
- [vulnerability-remediation.md](./vulnerability-remediation.md)
- [bugbot-overview.md](./bugbot-overview.md)
- [rollouts-overview.md](./rollouts-overview.md)
