<!-- source: https://code.claude.com/docs/en/pr-steward-security.md / last verified: 2026-12-26 -->

# What PR Steward can access

PR Steward acts on GitHub as the Claude GitHub App (on GHES, your organization's app) and works on each pull request in a cloud session. The limits here are those of a session in an Anthropic-hosted environment.

## Signature / Usage

Require reviews with branch rules and keep the Claude GitHub App off each ruleset's bypass list (in classic branch protection, off **Allow specified actors to bypass required pull requests**). Stop PR Steward on a pull request with:

Commands as the official page writes them inline:

```text
@claude stop
```

## Options / Props

| Topic | What PR Steward uses |
|-------|----------------------|
| Repositories | The pull request's repository (read and write); GitHub search on github.com can return other repositories your organization added for PR Steward; public github.com repositories can be fetched |
| Permissions | Read/write contents, pull requests, issues; where granted, read checks and statuses and write Actions; on github.com possibly write workflows |
| Token | Kept outside the sandbox; `gh` and `git` requests go through Anthropic's service, which adds it (by default) |
| Permission prompts | Session starts in auto mode; a permission request is denied |
| Comments received | From the pull request's author, people with write access, and bots (reading the pull request directly, it can also see others') |
| Instruction files | Read from the default branch |

## Notes

- Refused by Anthropic's service: approving a pull request; changing branch protection, rulesets, or statuses, or writing check runs; deleting a branch; pushing tags.
- Left to GitHub branch rules: merging, turning on auto-merge, force-pushing (two checks on commands run first: permission rules deny the usual commands, and auto mode's check judges the rest; a differently written command can pass both); pushing to another branch the app may push to; dismissing a review.
- Self-hosted environments have different access (see setup).

## Related

- [Set up PR Steward](./pr-steward-setup.md)
- [PR Steward](./pr-steward.md)
