<!-- source: https://code.claude.com/docs/en/eval-builder.md / last verified: 2026-12-23 -->

# Test and tune code review with /eval-builder

`/eval-builder` (public beta) shows which of your repository's past bugs `/code-review` misses and helps you write `REVIEW.md` rules so it catches more. It runs `/code-review` on old pull requests from your Git history. It can also test a custom classifier for Claude Approvals.

## Signature / Usage

```text
/eval-builder
```

```text
/eval-builder classifier change_risk
```

Shortened example of eval scores:

```text
Recall      3 of 4 findings caught
Noise       4.1 comments per review of a healthy PR, 0.3 of them important
```

## Options / Props

| Name | Description |
| --- | --- |
| Test set | Past pull requests: some introduced a bug you later fixed, others are healthy. Saved to `.claude/code-review/eval/`; commit the folder to share it |
| Eval run | Runs `/code-review` on each pull request, by default three times each at `high` effort |
| Recall | Known bugs caught. A bug counts when more than half of its pull request's reviews give it a severity of important |
| Noise | Average comments on a healthy pull request, including nits and pre-existing bugs a review can hide |
| `classifier <name>` | Tests a custom Approvals classifier; its `outputs` key has to use `criteria` or `ordinal` types |

## Notes

- Requirements: a Claude subscription (API keys are not supported, so remove `ANTHROPIC_API_KEY`), Claude Code v2.1.346+ (the changelog lists `/eval-builder` under v2.1.347), telemetry left on (`DISABLE_TELEMETRY` and `CLAUDE_CODE_DISABLE_NONESSENTIAL_TRAFFIC` turn it off), a full clone whose history includes bug fixes or reverts, a session model other than Claude Opus 5 for code review evals, and Git Bash on native Windows. Not available on a subscription to organizations with HIPAA enabled.
- Building the test set and running the eval count toward usage; before each run Claude shows the number of reviews and the run's cost limit, and the total can exceed that limit.
- Grow the set to at least 20 bug-introducing and as many healthy pull requests. Once it has 20 bug-introducing ones, about a third is held out as a final check.
- To test a `REVIEW.md` rule: disable auto-updates and keep the same model and test set, run the eval twice to see the variance, add the rule at the repository root, run again (Claude says whether the change is more than chance), then merge it into the default branch. The managed Code Review service reads the same file, so its reviews can change too.
- Scores are for the `/code-review` command; the managed Code Review service runs its own review and can differ.
- Sources: https://code.claude.com/docs/en/eval-builder.md and https://code.claude.com/docs/en/changelog.md, fetched 2026-12-23

## Related

- [Review locally with /code-review](./code-review-local.md)
- [Customize Code Review](./code-review-customize.md)
