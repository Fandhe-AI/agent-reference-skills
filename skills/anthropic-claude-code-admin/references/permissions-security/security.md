<!-- source: https://code.claude.com/docs/en/security.md / last verified: 2026-12-23 -->

# Security

Claude Code's overall security safeguards and best practices.

## Signature / Usage

- **Permission-based architecture**: the permission mode sets what Claude can do without asking. Manual mode starts read-only and asks before edits, tests and commands, apart from a built-in read-only set (`ls`, `cat`, `git status`, etc.).
- **Permission modes**: auto mode is the built-in starting permission mode for interactive terminal and VS Code sessions (a classifier reviews actions instead of you; your ask/deny rules still apply; organizations can turn it off).
- **Built-in protections**: sandboxed Bash tool (filesystem/network isolation via `/sandbox`), working-directory boundary (in Manual mode, file tools ask before reading or writing outside the start folder; it is a permission prompt, so an approved Bash command can still write anywhere your user account can — use sandboxing for OS-level enforcement), allowlisting for prompt-fatigue mitigation, Accept Edits mode (auto-approves edits and `mkdir`, `touch`, `rm`, `mv`, `cp`, `sed` for paths in the working directory; other Bash commands and out-of-scope paths still prompt).
- **User responsibility**: Claude Code only has the permissions granted; users must review proposed code/commands before approval.

## Options / Props

| Safeguard | Purpose |
|---|---|
| Permission system | In Manual mode, sensitive operations require explicit approval |
| Network command approval | In Manual mode, `curl` / `wget` prompt by default; deny rules match the command as written, so use sandbox network isolation for enforcement independent of the text |
| Web page summaries | For most WebFetch fetches a separate model call reads the page and Claude receives that answer instead of the raw page |
| Trust verification | Interactive sessions show the workspace trust dialog in an untrusted folder; `.mcp.json` servers have their own prompt. A `-p` session shows neither |
| Commands Claude Code can't analyze | In Manual mode it asks first, even with a partial allow rule such as `Bash(git *)`; sandboxed commands in auto-allow mode can run without it |
| Fail-closed matching | In Manual mode, unmatched commands require approval |
| Secure credential storage | macOS Keychain when available; mode `0600` file on Linux; a file with the user profile's access controls on Windows |

## Notes

- The official page contains no code examples; none are added here.
- Start Claude Code from a project subdirectory rather than your home directory: trust accepted in the home directory lasts only for that session.
- Windows: avoid enabling WebDAV or `\\*` paths — deprecated by Microsoft and a known bypass vector for the permission system.
- Project MCP servers live in `.mcp.json`, but user-scope servers, claude.ai connectors and plugins add servers outside the repository; Anthropic reviews connectors against listing criteria for its Directory but does not security-audit third-party MCP servers.
- Cloud sessions add: isolated Anthropic-managed per-session VMs, network access controls (limited by default; can be disabled or restricted to specific domains), credential protection (GitHub credentials stored encrypted on Anthropic's servers and never enter the VM; the VM holds a short-lived credential scoped to the session, and GitHub traffic goes through an Anthropic proxy that attaches the credential server-side), push restrictions (the proxy rejects branch deletions and pushes of anything other than a branch, such as a tag; GitHub applies your repository's branch protection rules and rulesets to the connected access, and a rule that access can bypass doesn't block a session's push), audit logging, automatic VM cleanup after inactivity, and session deletion at any time.
- Sessions routed to a self-hosted environment run on your own infrastructure, where isolation, network egress, and git credentials are your deployment's responsibility.
- Remote Control sessions run locally (code execution and file access stay on the user's machine); while connected, session transcripts are also stored on Anthropic servers to sync across devices.
- Report vulnerabilities via the Anthropic HackerOne program, not public disclosure.
- Source: https://code.claude.com/docs/en/security.md (fetched 2026-12-23)

## Related

- [permissions](./permissions.md)
- [sandboxing](./sandboxing.md)
- [sandbox-environments](./sandbox-environments.md)
- [security-guidance](./security-guidance.md)
- [claude-security](./claude-security.md)
