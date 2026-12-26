<!-- source: https://code.claude.com/docs/en/approvals-policy.md / last verified: 2026-12-26 -->

# Claude Approvals policy file reference

`.claude/approvals.yml` (or `.yaml` if absent) tells Claude Approvals who has to approve and when Claude may approve. It is read from the default branch.

## Signature / Usage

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

Reuse approvals and keep closing rights:

```yaml
# in .claude/approvals.yml, on a rule
    reuse:
      seats: "claude/diff <= same_intent AND claude/code_review = pass"
```

```yaml
# in .claude/approvals.yml, on a rule with no if, beside verdict
    findings:
      resolution:
        claude/code_review: [acme/leads, "!pr/authors"]
```

## Options / Props

Top-level keys:

| Key | Required | Values / default |
|-----|----------|------------------|
| `version` | Yes | `1` |
| `rules` | Yes | List of rules (order doesn't matter) |
| `mode` | No | `enforce` (default) / `observe` |
| `nested` | No | `overwrite` (default) / `inherit` / `bypass` |
| `run` | No | `sequential` (default) / `parallel` |
| `locals` | No | Named values reused with `"@name"` / `use` |

Rule keys (need `purpose`, `paths`, and one of `verdict`, `advisory`, `findings`):

| Key | Description |
|-----|-------------|
| `paths` | Glob patterns relative to the directory holding `.claude`; `*`, `**` (whole segment), `{a,b}`, `[ab]`, `?`, `"!x/**"` excludes; `infra/` is refused, bare `infra` matches nothing in it |
| `verdict` | `claude`: `approves` / `comments` / `blocks`; `seats`: `0` to `16` or up to 8 sets `{count, from}` (omit for `blocks`); `max_age` (`1m` to `83d`) |
| `if` | `true`, `false`, or a quoted condition (`=`, `!=`, `<`, `<=`, `>`, `>=`, `AND`, `OR`; `ANY`/`ALL` before `pr/authors`, `pr/approved_by`) |
| `override` | Top-down list; first true `if` replaces `verdict` fields (`seats` as a whole), `reuse`, or `findings` |
| `advisory` | Classifiers that run and decide nothing (billed) |
| `reuse` | What still counts after a diff-changing push: `seats: <condition>`, `<classifier>: <condition>`, a condition, `false`, or `unset` (in an override) |
| `findings` | `resolution:` people list, map per classifier, list of `{if, from}` sets (`finding/severity`), or `nobody` |
| `use`, `mode`, `nested`, `run` | Copy locals; override file defaults |

Facts for `if`: `pr/files_changed`, `pr/files_added`, `pr/files_removed`, `pr/diff_lines`, `rule/files_changed` (`_added`, `_removed`), `pr/authors`, `pr/opened_by`, `pr/approved_by` (accounts with write access, except authors and Claude; bots only if listed; also `= empty`), `pr/base`, `settings/repo_visibility`.

People lists (only write-access accounts count): `humans` (includes machine users, not the `claude` user), `bots`, `everyone`, `nobody` (findings only), a login, `org/team`, `bot:name` (`bot:claude` is Claude's apps), `pr/authors`, `pr/opened_by`, `"!..."` to exclude.

Limits: file 448 KiB; 512 rules and locals; 256 patterns per rule; 16 overrides per rule, 128 per file; 1,024 list entries; `purpose` 1,000 chars; condition 4,096 chars; 8 `seats` sets; 10 teams per list; 16 custom classifiers; 32 classifier runs.

## Notes

- Syntax: lowercase keys and fixed values; unknown keys refuse the file; double-quote purposes, patterns, conditions, and `"!"` items (single quotes for `!` inside a condition); one YAML document, spaces only.
- Combining: per changed file the nearest enforcing policy file that covers it decides; applicable rules plus `nested: inherit` rules from parents; `nested: bypass` replaces the `overwrite` rules; the strictest verdict (`blocks` > `comments` > `approves`) applies and all seats must be filled; shortest `max_age` applies. A rule *matches* by paths, *applies* when enforced and `if` true, *covers* when it has a `verdict`.
- Give every `if` rule a companion rule without `if`, and cover every path with root rules. If no rule covers any file, normally no check (or neutral); `if` false in every covering rule fails with **No rule applies to ...** (except protected files).
- Classifier with no answer in an override: the rule's `verdict` applies (keep it strict); in a rule's own `if`, the check fails. A pull request's author can force `error` or `incomplete`.
- Subdirectory files: `paths` start at the directory, `locals` reach down, each has its own `mode`. Classifiers with `reviewers`/`labels` tools or an input without `merge` belong only under `advisory` (in a rule with no `if`).
- Authors: a writer who opened the pull request can fill one seat without approving (not on fork/outside-contributor pull requests), so `seats: 1` can be the author alone; after a later push it is normally whoever wrote and pushed the latest commit. Exclude with `"!pr/authors"` (known authors; `Co-authored-by` isn't read). `bot:claude` can match cloud-session commits from any writer.
- After a push: identical diff text keeps undismissed approvals; a changed diff drops them unless `reuse` keeps them. `reuse` risks: authors counted without approving can persist, and a protected-file edit can merge without review (add a rule without `reuse` for those paths with `nested: inherit`).
- Protected files (built in): policy and `.claude/classifiers/` files, root `REVIEW.md`, `.gitmodules`, `.gitattributes`, symlinks, submodule pointers, any `CODEOWNERS`; normally need at least one writer (may be the author). Write rules for `.github/`, `CLAUDE.md`, `AGENTS.md`, `.mcp.json`, and the rest of `.claude/` yourself. Claude never approves a change to `.gitattributes`, symlinks, or submodule pointers, and approves other protected files only if every applying rule says `approves`.
- Organization policy: `.claude/approvals.yml` in a `claude-config` repository with `org:` patterns (`"org:**"`, `"org:web-*/src/**"`, `"!org:sandbox/**"`); protect its default branch; an invalid file fails the check in other repositories even in observe mode. Its rules are parents of repository root files: `overwrite` lets a repository rule replace it, `inherit` requires both, `bypass` ignores repository rules. Reference its classifiers as `org/<name>`. For multiple GitHub hosts, prefix names `github:` or `<hostname>:`.
- Size limits: too many changed files (**Change too large to evaluate**), over 250 commits with `"!pr/authors"` rules, or over 64 policy files / 1 MiB across parent directories require splitting.

## Related

- [Set up Claude Approvals](./approvals-setup.md)
- [Claude Approvals classifiers](./approvals-classifiers.md)
- [Troubleshoot Claude Approvals](./approvals-troubleshooting.md)
