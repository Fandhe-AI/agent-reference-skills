<!-- source: https://code.claude.com/docs/en/approvals-classifiers.md / last verified: 2026-12-26 -->

# Claude Approvals classifiers

A classifier answers a question about a change so a rule can depend on it. `claude/code_review` and `claude/diff` come built in; custom ones live in `.claude/classifiers/<name>/` on the default branch and are read as `repo/<name>`.

## Signature / Usage

```yaml
# .claude/classifiers/change_risk/def.yml
version: 1
description: "How risky is this change to ship?"
model: opus
prompt: |
  Rate how risky this change is to ship.
  high: it touches sign-in, billing or a data migration.
  medium: it changes behavior a user can see.
  low: anything else.
  When two ratings fit, pick the higher.
outputs:
  risk: { type: ordinal, values: [low, medium, high] }
```

```yaml
# .claude/approvals.yml
version: 1
rules:
  - purpose: "Two people. One is enough when the risk is low."
    paths: ["**"]
    verdict: { claude: comments, seats: 2 }
    override:
      - { if: "repo/change_risk = low", verdict: { claude: comments, seats: 1 } }
```

## Options / Props

Built-in answers:

| Classifier | Answers |
|------------|---------|
| `claude/code_review` | `pass` (no Important finding open) / `fail`; `.severity` is `none`, `minimal`, `high`; `level` input (`quick`, `standard`, `deep`) |
| `claude/diff` | `trivial` / `same_intent` / `different` (change since an approval or answer; read under `reuse`) |

Reading in conditions: name alone (single output), `.output`, `.severity` (needs `findings` tool: `none` to `critical`), `(input=value)`, `= error`, `= incomplete`.

`def.yml` keys (up to 64 KiB):

| Key | Required | Values |
|-----|----------|--------|
| `version` | Yes | `1` |
| `description` | Yes | One line, up to 1,000 chars |
| `model` | Yes | Family (`opus`, `sonnet`) or exact GA model ID; must support auto mode |
| `prompt` | Yes (or `prompt.md`, up to 512 KiB) | The question |
| `outputs` | No | `criteria` (`values`; `=`, `!=`), `ordinal` (`values` least first; all operators), `numeric` (`min`, `max`; all) |
| `inputs` | No | `default` plus `values` or `min`/`max`; `merge`: `left`, `right`, `min`, `max`, `list`, or omitted (a billed run per value) |
| `tools` | No | `findings`, `comment`, `code` (read-only), `labels`, `reviewers` |
| `budget` | No | `{ time, cost }`: whole seconds (default `600`, max `3600`), whole US dollars (default `10`, max `10`) |

## Notes

- Add one: put `def.yml` in the folder (lowercase letters, digits, `_`), list it under `advisory` of a root `.claude/approvals.yml` rule with a `verdict`, merge both, then move it into an `override`. Test on past pull requests with `/eval-builder`. Wait five minutes after merging; answers appear under **Classifier results** in Claude's comment (run up to 10 minutes; shown at the next evaluation).
- Runs happen only if named in a matching rule; default-branch definition is used; a changed definition drops earlier answers at the next evaluation. After three answers on one diff it normally repeats. `run: parallel` can bill unneeded runs. Fork pull requests wait until a maintainer vouches.
- A run is a Claude Code cloud session on Anthropic infrastructure (self-hosted-compute organizations read `error`), with read-only GitHub access; writes it asks for are carried out afterwards. It reads title, description, labels, author, commit messages, diff, approvals, policy and classifier files; `code` adds file copies except e.g. `CLAUDE.md`, `AGENTS.md`, `.claude/`, `.mcp.json`, PDFs.
- Pull request text can steer answers and tool use; don't grant `labels` where labels gate merges, deploys, or workflows. Observe mode keeps only `findings` and `code`.
- No answer: `incomplete` (ended without usable answer, e.g. budget) or `error` (failed to start, broken off, too long). An override falls back to the rule `verdict`; a rule's own `if` fails the check (**A classifier had no result**).
- Cost: every custom run is billed (observe, advisory, no-answer, and automatic retries included); `claude/diff` each model-calling answer; `claude/code_review` as Code Review. Cap with `budget: { cost: 5 }` (bill can be higher; under $5 a large pull request may not finish), a classifier spend limit, a cheaper model, or fewer definition edits.

## Related

- [Claude Approvals policy file reference](./approvals-policy.md)
- [Troubleshoot Claude Approvals](./approvals-troubleshooting.md)
- [Test and tune code review with /eval-builder](../cicd/eval-builder.md)
