---
source: https://docs.grok.com/build/agents-window/bugbot
---

# Bugbot rules

Guide Bugbot reviews with team rules, repository rules (project `.cursor/BUGBOT.md`, learned, manual), and rule analytics.

## Signature / Usage

```bash
project/
  .cursor/BUGBOT.md          # Always included (project-wide rules)
  backend/
    .cursor/BUGBOT.md        # Included when reviewing backend files
    api/
      .cursor/BUGBOT.md      # Included when reviewing API files
  frontend/
    .cursor/BUGBOT.md        # Included when reviewing frontend files
```

Link other files from `.cursor/BUGBOT.md`:

```text
# Review rules

- [Security](bugbot/security.md)
- [API conventions](bugbot/api.md)
- [Review standards](../docs/review-standards.md)
```

Example rule (Security: Flag any use of eval() or exec()):

```text
If any changed file contains the string pattern /\beval\s*\(|\bexec\s*\(/i, then:
- Add a blocking Bug with title "Dangerous dynamic execution" and body:
  "Usage of eval/exec was found. Replace with safe alternatives or justify with a detailed comment and tests."
- Assign the Bug to the PR author.
- Apply label "security".
```

## Options / Props

### Learned and manual rule fields

| Field | Description |
| :---- | :---------- |
| **Name** | Short title for the rule. |
| **Rule content** | The instructions Bugbot should follow (i.e. style gates, paths, or review expectations). |
| **Scoped paths** | Optional glob patterns such as `src/components/**`. Leave empty to apply the rule across the whole repository. |

### Rule analytics

| Metric | Meaning |
| :----- | :------ |
| **Issues found** | Number of findings Bugbot reported that involve this rule. |
| **PRs reviewed** | Number of pull requests where those findings appeared. |
| **Accepted issues** | Number of findings your team accepted. |
| **Acceptance rate** | Percentage of findings that were accepted. |

## Notes

- Team rules: team admins can create rules in Bugbot Automations that apply to all repositories in the team. When Team Rules, repository rules, and project rule files all apply, Bugbot merges them into one review-rules block. Order of inclusion: **Team Rules → project .cursor/BUGBOT.md (including nested files) → learned rules → manual rules**.
- Rule limits: each rule is truncated at 30,000 characters when included in a review. Every `.md` or `.mdc` file linked from a `.cursor/BUGBOT.md` file counts as its own rule with its own 30,000-character limit, and Bugbot loads each linked path once. The combined rules Bugbot includes for a review are capped at 100,000 characters. If you exceed that combined cap, some rules may be omitted. Required team rules are prioritized over non-required rules.
- See which rules a review used: comment `bugbot run verbose=true` or `cursor review verbose=true` on a pull request. Bugbot posts a table of every rule included in that run and flags any that were truncated or omitted.
- Project rules: Bugbot always includes the root `.cursor/BUGBOT.md` file and any additional files found while traversing upward from changed files. Bugbot doesn't look for `BUGBOT.md` files outside `.cursor/` directories, such as one at the repository root. Grok Build project rules (`*.mdc` files in `.cursor/rules/`) do not apply to Bugbot runs unless a `.cursor/BUGBOT.md` file links to them.
- Linked files: on pull request reviews, Bugbot also loads the `.md` and `.mdc` files that a `.cursor/BUGBOT.md` file links to with Markdown links. A link resolves from the directory of the file that contains it (in `.cursor/BUGBOT.md`, `bugbot/api.md` loads `.cursor/bugbot/api.md`, and `../docs/review-standards.md` loads `docs/review-standards.md`). Linked files can live anywhere in the repository; Bugbot follows their links too, and loads each path once. Bugbot ignores URLs, absolute paths such as `/docs/review-standards.md`, paths that leave the repository, and links to files with other extensions. Bugbot strips the frontmatter from `.mdc` files without reading it, so `globs`, `alwaysApply`, and `description` have no effect. Bugbot reads these files from the pull request's head commit, so a pull request that changes them is reviewed with its own version. Each file is a separate rule; the `verbose=true` table names it by its first `#`, `##`, or `###` heading, or by its first line if it has no heading. Every linked file counts toward the 100,000-character combined cap.
- Learned rules: turn learning on or off per organization with the **Automatically Learn Rules** switch on the organization's page in Bugbot. Where that switch exists, manual rules apply only while learning is on, so turning learning off also stops manual rules from applying. Azure DevOps does not have **Automatically Learn Rules**; repository rules you write by hand still apply there. Rules are generated automatically from your team's activity on GitHub for that repository or by manually backfilling from the history of the repository.
- Bugbot learns from a pull request when it's merged or closed. It posts nothing on the pull request, and each learning run counts toward Bugbot usage like a review. Learning doesn't run on a repository set to manual-only or, on an individual account, when your personal settings run Bugbot **only when mentioned**. A team member's personal **only when mentioned** setting doesn't stop learning on repositories the team owns. `@cursor remember` and a manual backfill also count toward Bugbot usage; manual-only settings don't skip them.
- You can teach Bugbot new rules inline by commenting `@cursor remember [fact]` on any PR. Bugbot saves the fact as a learned rule and applies it to future reviews. On GitHub, `@cursor` becomes `@build` on Dec 7. You don't need to reinstall or reauthorize the app. Grok Build will automatically enable or disable rules as it learns more about your team's activity over time.
- Manual rules: in Bugbot repository rules (https://grok.com/dashboard/bugbot), you can create manual rules for individual repositories. Like learned rules, manual rules apply only when learning is enabled for the organization and the repository.
- The source docs give further examples (OSS licenses, React `componentWillMount`, required backend tests, disallowing TODO comments); only the eval/exec example is reproduced here.
- Bugbot rules files are Grok Build specific and are unrelated to Claude Code rules/memory files or Codex AGENTS.md.
- Source: https://docs.grok.com/build/agents-window/bugbot (retrieved 2026-12-07)

## Related

- [bugbot-overview.md](./bugbot-overview.md)
- [bugbot-configuration.md](./bugbot-configuration.md)
