---
source: https://docs.grok.com/build/agents-window/bugbot
---

# Bugbot project rules (.cursor/BUGBOT.md)

Guide Bugbot reviews with nested `.cursor/BUGBOT.md` files that link to per-area rule files.

## Signature / Usage

Layout of project rule files:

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

Keep the root file as a short index that links to other rule files:

```text
# Review rules

- [Security](bugbot/security.md)
- [API conventions](bugbot/api.md)
- [Review standards](../docs/review-standards.md)
```

## Notes

- Bugbot always includes the root `.cursor/BUGBOT.md` and any found while traversing upward from changed files; it ignores `BUGBOT.md` outside `.cursor/` directories.
- Linked `.md` and `.mdc` files resolve relative to the linking file; URLs, absolute paths, and paths leaving the repo are ignored. Linked files are read from the PR head commit.
- Each rule is truncated at 30,000 characters and the combined rules are capped at 100,000 characters.
- Grok Build project rules in `.cursor/rules/` do not apply to Bugbot unless a `.cursor/BUGBOT.md` links to them.
- Inclusion order: Team Rules, project `.cursor/BUGBOT.md`, learned rules, manual rules.
- Source: https://docs.grok.com/build/agents-window/bugbot (retrieved 2026-12-07)

## Related

- [Bugbot repository config](./bugbot-repo-config.md)
- [bugbot-rules reference](../references/code-review/bugbot-rules.md)
