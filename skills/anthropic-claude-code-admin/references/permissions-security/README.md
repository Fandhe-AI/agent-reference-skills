# Permissions and security

| Name | Description | Path |
|------|-------------|------|
| Auto mode classifier request charges | Explains the Claude Code notice saying a session isn't eligible for auto mode's no-charge classifier requests: what it means, why it appears, and what to do. | [auto-mode-classifier-billing.md](./auto-mode-classifier-billing.md) |
| Claude Security plugin | Official plugin that runs a multi-agent vulnerability scan of a codebase inside a Claude Code session — maps architecture, builds a threat model, hunts for vulnerabilities, and independently reviews every finding before turning it into a reviewable patch. | [claude-security.md](./claude-security.md) |
| Data usage | Anthropic's data usage, training, and retention policies for Claude Code. | [data-usage.md](./data-usage.md) |
| Set up Claude Code (local mode) for a HIPAA-ready organization | Prepare developers' computers to run Claude Code (local mode) under the HIPAA configuration, an organization setting on Claude Enterprise plans for organizations that handle PHI and have a Business Associate Agreement (BAA) with Anthropic. It applies to Claude Code (local mode) and Cowork (local mode). | [hipaa-setup.md](./hipaa-setup.md) |
| Legal and compliance | Legal agreements, compliance certifications, and security-reporting information for Claude Code. | [legal-and-compliance.md](./legal-and-compliance.md) |
| Choose a permission mode | Permission modes control how often Claude Code pauses to ask before editing files, running commands, or making network requests. | [permission-modes.md](./permission-modes.md) |
| Configure permissions | Fine-grained permission rules, modes, and managed policies that control what Claude Code can access and do. | [permissions.md](./permissions.md) |
| Choose a sandbox environment | Compares Claude Code isolation options — from the built-in per-command Bash sandbox to a fully separate virtual machine — and how to pick one for a threat model. | [sandbox-environments.md](./sandbox-environments.md) |
| Bash sandboxing overview | What Bash sandboxing is, which commands it limits, how it works with permissions, and why it is not a security boundary. | [sandboxing.md](./sandboxing.md) |
| Set up Bash sandboxing | Choose a sandbox mode, turn it on, check that it works, and change which folders, hosts and credentials sandboxed commands can reach. | [sandbox-setup.md](./sandbox-setup.md) |
| Bash sandboxing reference | Default access, hidden credentials, what runs outside the sandbox, new hosts by permission mode, and sandbox settings files. | [sandbox-reference.md](./sandbox-reference.md) |
| Require Bash sandboxing for your organization | Managed settings policy, locking developer and repository overrides, corporate proxy and test steps. | [sandbox-admin-config.md](./sandbox-admin-config.md) |
| Troubleshoot Bash sandboxing | Fixes by error message: blocked hosts, git, credentials, AppArmor and startup errors. | [sandbox-troubleshooting.md](./sandbox-troubleshooting.md) |
| security-guidance plugin | Official plugin that has Claude review its own code changes for common vulnerabilities while it works, and fix what it finds in the same session. | [security-guidance.md](./security-guidance.md) |
| Security | Claude Code's overall security safeguards and best practices. | [security.md](./security.md) |
| Zero data retention (ZDR) | ZDR for Claude Code is available to qualified accounts on Claude for Enterprise; when enabled, prompts and model responses generated during Claude Code sessions are processed in real time and not stored by Anthropic after the response is returned, except where required by law or to combat misuse. | [zero-data-retention.md](./zero-data-retention.md) |
