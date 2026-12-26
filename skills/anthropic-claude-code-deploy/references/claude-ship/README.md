# claude-ship

| Name | Description | Path |
|------|-------------|------|
| Claude Ship | Meet the Claude Ship agents for GitHub pull requests: Code Review, PR Steward, and Claude Approvals | [claude-ship.md](./claude-ship.md) |
| PR Steward | Let PR Steward push fixes to your GitHub pull requests for failing checks, merge conflicts, and review feedback | [pr-steward.md](./pr-steward.md) |
| Set up PR Steward | Turn on PR Steward for your Claude organization: require reviews, add a repository, set spend limits, and choose when it starts and for which authors | [pr-steward-setup.md](./pr-steward-setup.md) |
| Work with PR Steward on a pull request | See what PR Steward adds to your GitHub pull request, give it instructions, start or stop it with a comment or a label, and limit what it does for you | [pr-steward-pull-requests.md](./pr-steward-pull-requests.md) |
| What PR Steward can access | Check which GitHub identity, permissions, and repositories PR Steward uses, where its sessions run, and what limits approvals and merges | [pr-steward-security.md](./pr-steward-security.md) |
| Troubleshoot PR Steward | Fix a PR Steward that didn't start, stopped, or paused on a GitHub pull request, and resolve the messages that you see while setting it up | [pr-steward-troubleshooting.md](./pr-steward-troubleshooting.md) |
| Claude Approvals | Set how many people a path in your GitHub repository needs, and where Claude may approve, with a policy file and a pull request check | [approvals.md](./approvals.md) |
| Set up Claude Approvals | Turn on Claude Approvals in a GitHub repository: start in observe mode, enforce the policy, require the check, limit what it spends, and turn it off | [approvals-setup.md](./approvals-setup.md) |
| Work with Claude Approvals on a pull request | Find what a Claude Approvals check title means and what to do next, use the comment commands, and handle pull requests from Claude and from forks | [approvals-pull-requests.md](./approvals-pull-requests.md) |
| Claude Approvals and your GitHub rules | See how the Claude Approvals check works with required reviews, CODEOWNERS, and merge queues, what can merge without human review, and who can change a policy | [approvals-github-rules.md](./approvals-github-rules.md) |
| Claude Approvals policy file reference | Reference for the Claude Approvals policy file, `.claude/approvals.yml`: its keys, how rules combine, how approvals count, and an example policy. | [approvals-policy.md](./approvals-policy.md) |
| Claude Approvals classifiers | Let a Claude Approvals rule depend on Code Review's answer or on a question you define. Add a classifier, read its answer, and limit what a run costs. | [approvals-classifiers.md](./approvals-classifiers.md) |
| Troubleshoot Claude Approvals | Fix a Claude Approvals check that didn't appear or doesn't pass, a policy file that Approvals refuses, and a classifier that gives no answer | [approvals-troubleshooting.md](./approvals-troubleshooting.md) |
| Get a pull request ready with /ship and /steward | Run `/ship` to open a pull request, get a review, and have Claude work on feedback and failing checks, or `/steward` to skip the review on an open one. | [ship-command.md](./ship-command.md) |
| Troubleshoot /ship and /steward | Look up a message or a symptom from `/ship` or `/steward`: a missing command, nothing committed or pushed, a watch that didn't start, or one that stopped. | [ship-command-troubleshooting.md](./ship-command-troubleshooting.md) |
