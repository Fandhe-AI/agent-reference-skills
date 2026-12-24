---
source: https://docs.grok.com/build/agents-window/security-review
---

# Security review custom threat models

Check in threat model files to describe the threat model for parts of your repository, such as trust boundaries, which inputs are untrusted, or behavior that's safe by design. Put them in a `.grok/` folder: a `SECURITY_REVIEW.md` file, Markdown files under `security_review/` at any depth, or both.

## Signature / Usage

```text
.grok/SECURITY_REVIEW.md                # Always included
.grok/security_review/auth.md           # Always included
services/
  payments/
    .grok/SECURITY_REVIEW.md            # Included when reviewing payments files
```

## Notes

- The files cover the directory that holds the `.grok/` folder. Security Reviewer always includes the root's files, plus the files of any directory above a changed file.
- Security Reviewer reads these files from the tip of the pull request's target branch, never from the pull request itself, so a pull request can't change the threat model it's reviewed under. An edit to a threat model file applies to open pull requests once it merges.
- A review includes at most 100,000 characters across all files. Files load from the root down. The file that crosses the cap is cut to fit, and later files are left out.
- Security Reviewer still reads `.grok_build/`, the folder it used before, in a directory whose `.grok/` folder holds no threat model files.
- Compare Bugbot's `.cursor/BUGBOT.md` rules; the threat model files here are a separate Security Review feature.
- Grok Build specific; unrelated to Claude Code or OpenAI Codex configuration files.
- Source: https://docs.grok.com/build/agents-window/security-review (retrieved 2026-12-24)

## Related

- [security-review.md](./security-review.md)
- [bugbot-rules.md](./bugbot-rules.md)
