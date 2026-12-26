<!-- source: https://code.claude.com/docs/en/approvals-setup.md / last verified: 2026-12-26 -->

# Set up Claude Approvals

Commit a policy file at `.claude/approvals.yml` on the default branch; once there, Approvals can start billing. Roll out in observe mode, then enforce and require the check.

## Signature / Usage

Prerequisites: a qualifying organization with usage credits, the Claude GitHub App installed and linked, merge permission on the default branch, repository admin access to require the check (private repositories need a paid GitHub plan), and two people with write access before enforcing either starter policy (both require two for `.claude/` changes).

Starter policy where Claude approves when Code Review passes:

```yaml
# .claude/approvals.yml
version: 1
mode: observe
rules:
  - purpose: "A change takes two people. When Claude's review passes, one is enough and Claude approves."
    paths: ["**"]
    verdict: { claude: comments, seats: 2 }
    override:
      - { if: "claude/code_review = pass", verdict: { claude: approves, seats: 1 } }
  - purpose: "A change in a .claude folder takes two people."
    paths: ["**/.claude/**"]
    nested: inherit
    verdict: { claude: comments, seats: 2 }
```

Starter policy that keeps two people on each change (Claude only comments):

```yaml
# .claude/approvals.yml
version: 1
mode: observe
rules:
  - purpose: "A change takes two people."
    paths: ["**"]
    verdict: { claude: comments, seats: 2 }
    advisory: [claude/code_review]
  - purpose: "A change in a .claude folder takes two people."
    paths: ["**/.claude/**"]
    nested: inherit
    verdict: { claude: comments, seats: 2 }
```

To have Claude write or change a policy file, type `/claude-approvals` followed by what you want (Claude Code v2.1.331+ with feature-flag fetching).

## Options / Props

| `mode` | Behavior |
|--------|----------|
| `observe` | Shows what would be decided, Claude doesn't approve, the check normally counts as passing |
| `enforce` (default) | The check can block a merge; Claude can approve where allowed |

Where to stop billed runs:

| Limit | Where |
|-------|-------|
| Organization usage-credit limit | **Organization settings > Usage** (Owner) |
| Code Review spend limit (covers policy reviews) | **Services > Claude Code Review > Edit spend limit** |
| Classifier runs | **Services > Approvals > Edit spend limit** (no limit when the row appears) |

## Notes

- Observe mode: add the file in its own pull request from a branch in the repository, merge after Claude comments it "found the policy file in this change valid", then open another non-draft pull request into the default branch and look for a **(observe mode)** check.
- Before enforcing: choose files needing a person (use the no-author rule), list each branch whose merges the check should gate (on those, a pull request with no covered file gets no check, so a required check waits), and change GitHub's required approvals last.
- Enforce: (1) delete `mode: observe` and merge; open pull requests can keep a passing neutral check until rerun, so keep them out of the merge queue; (2) after five minutes comment `@claude approvals rerun` on each whose title starts **(observe mode)** or **Observe mode ended** (forks: read the change and add the latest commit's full SHA); (3) require **Claude Approvals** as a status check with the Claude app as source, only where a root policy file or organization rule applies (elsewhere it can block merges); (4) confirm a `.claude/` change is blocked. Later evaluations of not-rerun pull requests can be billed.
- Source the required check to the Claude app (API: app ID `1236702` as `integration_id` in a ruleset, `app_id` in branch protection); **any source** accepts a same-named check from elsewhere.
- Costs: naming `claude/code_review` in `if` or `advisory` can bill a review per opening and push; `claude/diff` and custom classifiers bill each run that calls a model (`budget` limits a custom one). Removing classifiers stops these runs but can change who must approve and normally stops automatic reviews.
- A dash in the Claude Code Review limit means a monthly limit is set when a policy's first billed review starts; Code Review turned on before the policy has none until you set one. At that limit a check needing Claude's review can stop passing.
- Turn off (never suspend/uninstall the app or unlink the organization first, or a required check can block merges and Claude's approvals keep counting): check stale-approval dismissal is on; remove the check from required checks; turn Approvals off; dismiss Claude's reviews. One repository without an admin: delete all policy files (and exclude it from organization rules with `"!org:<repository>/**"`). Organization or repository: **Claude Ship > Edit > Claude Approvals** off. Whole organization: **Block globally** in the **Approve** row. To keep it on but not blocking, stop requiring it on non-default branches, then set `mode: observe` in every policy file.

## Related

- [Claude Approvals](./approvals.md)
- [Claude Approvals policy file reference](./approvals-policy.md)
- [Claude Approvals and your GitHub rules](./approvals-github-rules.md)
- [Troubleshoot Claude Approvals](./approvals-troubleshooting.md)
