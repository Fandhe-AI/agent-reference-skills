---
source: https://docs.grok.com/build/agents-window/approval-agents
---

# PR routing and approval

PR Routing & Approval routes pull requests to the right reviewers and can approve low-risk changes. Configure it in Automations (https://cursor.com/automations/from-cursor/pr-routing-and-approval).

## Signature / Usage

Policy file discovery uses this exact filename in a changed file's directory or any ancestor directory:

```text
APPROVAL_POLICY.md
```

Top-level routing file:

```text
.cursor/approval-policies/ROUTING.md
```

## Options / Props

### `ROUTING.md` entry fields

| Name | Type | Description |
| :--- | :--- | :---------- |
| `product` | — | The product or area name. |
| `boundary` | — | A semantic boundary or explicit repository-relative path or glob. |
| `policies` | — | Policy prompt pointers, either explicit file paths or semantic descriptions. |

### Configuration signals

| Option | Description |
| :----- | :---------- |
| **Use Bugbot Review Context** | Uses Bugbot findings in the approval decision. |
| **Use Security Review Context** | Uses Security Agent findings in the approval decision. |
| **Fail Check When Not Approved** | Off by default, so a finished run reports a successful status check. When on, the check fails unless the run approves the pull request: it fails when the agent declines, approves a different PR, errors, times out, or never starts. A later run that approves the PR within the check's deadline, 30 minutes by default, marks the check successful. |
| **Use Risk Score** | Enables risk classification, which can be customized further with prompting. |
| **Maximum Risk for Approval** (Maximum Risk Threshold) | Sets the highest risk level the agent may approve. |
| **Mode** | Sets how the agent trades speed for cost. **Default** is faster. **Low** costs less and runs slower. |

### Triggers

| Trigger | Runs the agent when |
| :------ | :------------------ |
| **PR opened** | A non-draft pull request is created or a draft is marked ready for review. |
| **PR pushed / updated** | New commits are pushed to an existing PR. |
| **PR commented** | A comment matching a regex is posted on an existing PR. |
| **PR stacked** | A GitHub pull request is added to a stack, including draft PRs. Add it with **Pull request stacked** in the trigger menu. GitHub repositories only. |

## Notes

- It does not replace a full code review. It uses risk scoring, approval policy files, AI review agent findings, and your configuration to decide whether to route or approve.
- Reviewer assignment: based on code ownership and commit history. On GitHub, the agent requests a reviewer only when it has evidence: a CODEOWNERS entry for a changed path, read from the PR's base branch, or a recent commit on the base branch to a changed file. A reviewer named as `@login` in the **Custom Prompt** is always accepted. CODEOWNERS teams aren't expanded to their members. When no one qualifies, the agent requests no reviewers.
- Risk-based approval: can approve low-risk PRs when your approval criteria are met. If a PR exceeds the configured threshold, the agent will not approve it.
- AI reviewer awareness: when the Bugbot / Security Review contexts are enabled, the agent waits for the relevant agentic reviewer checks to finish and uses their findings as approval signals. It waits up to about 8 minutes; if a check still hasn't finished, the agent doesn't approve the PR. With **PR pushed / updated** on, the next push runs the agent again. It only waits for checks on the PR's latest commit; if a reviewer hasn't started a check there, or skipped it, the agent decides without that reviewer's findings. Bugbot skips draft PRs unless reviews on draft PRs are enabled, and when set to run only once per PR, it skips commits after its first review. If Bugbot or Security Agents report findings that need human review, the PR is not approved. Security Agents require a team or enterprise plan.
- Approval policy files: for each changed file, the agent checks the file's directory and each ancestor directory for the exact filename `APPROVAL_POLICY.md`. Only exact basename matches are trusted. Files such as `POLICY.md`, `approval_policy.md`, `APPROVAL_POLICY.md.bak`, and `team_APPROVAL_POLICY.md` are ignored. The closest applicable `APPROVAL_POLICY.md` has the highest priority for files under that directory; ancestor policies still apply unless they conflict with a more specific policy.
- `ROUTING.md` is a YAML list of product entries. If it is missing, directory-based `APPROVAL_POLICY.md` discovery still runs; missing routing does not weaken policy discovery.
- Policy precedence: applicable approval policy prompts override generic approval criteria, risk thresholds, reviewer-selection guidance, custom approval instructions, and the default automated-review posture. If policies conflict, the agent follows the most specific policy; if specificity is unclear, it follows the stricter instruction and avoids auto-approval. If a PR changes an approval policy, routing file, routed policy file, or reviewer-specific policy file, the agent does not use the changed content to relax review requirements for that same PR; it uses the base-branch version when available, or requires human review when the base version cannot be determined.
- Setup: turn on **Enable PR Routing and Requests for Review** (assigns reviewers) and/or **Automatically Approve PRs** (approves low-risk PRs after you configure approval criteria). Choose the organizations and repositories. Supports GitHub and Origin repositories only; remove any GitLab, Bitbucket, or Azure DevOps repositories before saving. Triggers can be scoped to repositories or organizations; for team-owned repositories, team admins can configure broader team scopes.
- **Custom Prompt** adds approval criteria (local review expectations, examples of safe PRs, cases requiring human review). To have the agent request a specific reviewer, name them as `@login`. Policy files still take precedence over the custom prompt for applicable files. If not set, the agent uses the default Grok Build managed criteria.
- The agent must have at least one primary action enabled: **Request Reviewers** or **Approve PR**. Optional integrations: Slack notifications, Microsoft Teams notifications, MCP servers for additional tool access; use the custom prompt to guide MCP tool use.
- After configuring, save the agent. Existing agents can be enabled or disabled from the detail page. On Team plans, every team member can create and edit PR Routing & Approval. On Enterprise plans, only team admins can edit it; other members can view it.
- Grok Build only; not the same as Claude Code or OpenAI Codex review/approval features (approvals in openai-codex refer to sandbox approvals).
- Source: https://docs.grok.com/build/agents-window/approval-agents (retrieved 2026-12-07)

## Related

- [bugbot-overview.md](./bugbot-overview.md)
- [security-review.md](./security-review.md)
