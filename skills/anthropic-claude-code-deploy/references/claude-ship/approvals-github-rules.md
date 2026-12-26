<!-- source: https://code.claude.com/docs/en/approvals-github-rules.md / last verified: 2026-12-26 -->

# Claude Approvals and your GitHub rules

How the check interacts with required reviews, CODEOWNERS, and merge queues, what can merge without a person, and who can change a policy.

## Signature / Usage

Rule that requires one person other than the authors on every path (add to an enforced root policy file):

```yaml
# .claude/approvals.yml
version: 1
rules:
  - purpose: "A change takes one person who isn't an author."
    paths: ["**"]
    nested: inherit
    verdict:
      claude: comments
      seats: [{ count: 1, from: [humans, "!pr/authors"] }]
    advisory: [claude/code_review]
```

## Options / Props

| GitHub setting | Interaction | What to do |
|----------------|-------------|------------|
| Required approvals | GitHub can count Claude's review, not an author's seat or an `@claude approve` comment | With the check required, require at most one approval in GitHub and ask for more people in `seats` |
| CODEOWNERS | A branch rule can require a Code Owner | To name owners in the policy, use a people list in `seats` |
| Stale approvals | Claude's review can keep counting until dismissed; Approvals normally asks GitHub to dismiss it, and GitHub can refuse | Turn on **Dismiss stale pull request approvals when new commits are pushed** or **Require approval of the most recent reviewable push** |

## Notes

- Even when required and enforced, a merge without human review is possible with `seats: 0`, `seats: 1` (author), a `from` list admitting bots, a machine user, a `reuse` that keeps seats, uncovered files (neutral counts as passing), a leftover observe-mode check, or a classifier answer used in `if` or `reuse` (pull request text can steer it). Direct pushes to the default branch get no check: require pull requests in GitHub.
- `humans` includes machine users; exclude one by login, e.g. `[humans, "!pr/authors", "!acme-ci"]`. A parent policy can bypass an `inherit` rule with `nested: bypass`.
- Merge queues: Approvals doesn't evaluate queue commits; it normally marks them **Stamped for merge queue** (observe-mode pull requests end neutral). A pull request can enter the queue while the check is still running; remove it if the check then fails. Rerun open observed pull requests before queuing. A GitHub organization owner must accept the app's **Merge queues** permission, or queue entries wait.
- Who can change or loosen: anyone who can merge to the default branch (policy files are protected files); anyone who can create or push to the `claude-config` organization repository; repository admins (stop requiring the check); Claude Ship admins and Owners (turn off organization policy or Approvals); anyone who can bypass the required-check rules.

## Related

- [Set up Claude Approvals](./approvals-setup.md)
- [Claude Approvals policy file reference](./approvals-policy.md)
- [Claude Approvals classifiers](./approvals-classifiers.md)
