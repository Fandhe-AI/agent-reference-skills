---
source: https://docs.grok.com/build/agents-window/security-review
---

# Security review custom threat models

Check in `.grok_build/SECURITY_REVIEW.md` files to describe the threat model for parts of your repository, such as trust boundaries, which inputs are untrusted, or behavior that's safe by design.

## Signature / Usage

```text
.grok_build/SECURITY_REVIEW.md          # Always included
services/
  payments/
    .grok_build/SECURITY_REVIEW.md      # Included when reviewing payments files
```

## Notes

- A file covers the directory that holds it. Security Reviewer always includes the root file, plus any file in a directory above a changed file.
- Security Reviewer reads these files from the pull request's base commit, so a pull request can't change the threat model it's reviewed under. Edits to a `SECURITY_REVIEW.md` file apply to reviews after they merge.
- Each file is truncated at 30,000 characters, and a review includes at most 100,000 characters across all files. Files load from the root down, and a file that would push the review past that cap is skipped.
- Compare Bugbot's `.cursor/BUGBOT.md` rules (which read from the PR head commit for linked files); the threat model files here are read from the base commit.
- Grok Build specific; unrelated to Claude Code or OpenAI Codex configuration files.
- Source: https://docs.grok.com/build/agents-window/security-review (retrieved 2026-12-07)

## Related

- [security-review.md](./security-review.md)
- [bugbot-rules.md](./bugbot-rules.md)
