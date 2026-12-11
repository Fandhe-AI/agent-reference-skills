---
source: https://geminicli.com/docs/changelogs/
---

# Announcements v0.50.0 - v0.61.0 (2026-07-08 to 2026-09-23)

Release announcements for v0.50.0, v0.52.0, v0.53.0, v0.54.0, v0.58.0, v0.59.0, v0.60.0, and v0.61.0: tool registry discovery, caretaker triage, security hardening (workspace trust, Seatbelt, MCP OAuth SSRF, prompt injection).

## Signature / Usage

Example of a trust setting: the Trusted Folders feature, which runs untrusted folders in a restricted "safe mode", is enabled in your user `settings.json`. Snippet taken from https://geminicli.com/docs/cli/trusted-folders:

```json
{
  "security": {
    "folderTrust": {
      "enabled": true
    }
  }
}
```

## Notes

PR/author citations from the source are omitted below; bullet text is taken from the source. The source has no announcement sections for v0.46.0 - v0.49.0, v0.51.0, or v0.55.0 - v0.57.0.

### v0.50.0 - 2026-07-08

- **Tool Registry Discovery:** Introduced tool registry discovery capabilities to automatically detect and register available tools.
- **Release Verification & CI Stability:** Enhanced release verification by ignoring scripts during verification, preventing workspace binary shadowing, and safeguarding against bad NPM releases.

### v0.52.0 - 2026-07-22

- **Caretaker Triage & Egress Services:** Implemented the core triage worker foundational modules, main worker execution loops, and egress action publishers alongside the octokit GitHub Action handler for egress services.
- **Core Tool Enhancements:** Bypassed LLM correction for JSON and IPYNB files in `write_file` and `replace` tools, and simplified plan mode write policy to support relative paths.
- **Auth & Privacy Improvements:** Displayed clear error messages when user account has no Code Assist tier, and bumped `google-auth-library` to version 10.9.0.

### v0.53.0 - 2026-07-28

- **Caretaker Triage Orchestration:** Implemented an LLM triage orchestrator and container build setup.
- **Eval Coverage Reporting:** Introduced a new command for generating evaluation coverage reports.
- **Security & Loop Mitigations:** Enforced workspace trust and task isolation in the A2A server, aligned macOS Seatbelt profiles with the deny-default model, and mitigated infinite ReAct/prompt injection loops.

### v0.54.0 - 2026-08-06

- **PR Automation & Antigravity Agent:** Integrated the Antigravity agent runner with dual-locking Firestore concurrency controls to secure the PR generator.
- **Caretaker Triaging & Security:** Enhanced caretaker triage to post comments prior to auto-closing issues and sanitized issue titles under untrusted context.
- **Security and Session Robustness:** Prevented cleartext credential leakage by enforcing HTTPS, rotated session IDs on model fallbacks, and skipped merged function-response turns in active loops.

### v0.58.0 - 2026-09-01

- **Core Security & Path Handling:** Enforced consistent symlink evaluation in ignore path handling and declared top-level safety checkers in write policy configuration.
- **macOS Seatbelt Sandbox:** Isolated Docker and container runtime sockets and binaries to restrict container runtime access in the macOS sandbox.
- **Session & Recovery Optimizations:** Optimized history rollback mechanics, retry nudge prompts, and resolved stale cancellation errors in the Agent-to-Agent server.

### v0.59.0 - 2026-09-08

- **MCP OAuth SSRF Mitigation:** Prevented Server-Side Request Forgery (SSRF) during Model Context Protocol (MCP) OAuth metadata discovery and authentication.
- **Fail-Closed Workspace Trust:** Enforced a secure, fail-closed workspace trust policy and filtered available `mcpServers` when operating in restricted mode.

### v0.60.0 - 2026-09-15

- **Extension & Tool Safety Hardening:** Prompt for user consent on environment changes and sanitize runtime-altering environment variables, while enforcing envelope metadata provenance for untrusted tool outputs.
- **Sandbox Directory Isolation:** Isolated settings and temporary directories inside sandbox containers, including the macOS Seatbelt sandbox.

### v0.61.0 - 2026-09-23

- **Core Security Hardening:** Prevented indirect prompt injection vulnerabilities via build file modifications and untrusted flags, while hardening filesystem boundaries and isolating runtime state.
- **Agent Loop and Model Stability:** Ensured AgentLoopContext state preservation across spread operations and preserved explicit versioned Flash model IDs.
- The Antigravity agent runner in v0.54.0 is part of the Gemini CLI repository's PR automation; the Antigravity product is covered by the google-antigravity skill.
- The v0.59.0 announcement (fail-closed workspace trust, `mcpServers` filtered in restricted mode) does not name a setting; the source does not state that it is controlled by `security.folderTrust.enabled`, shown above.
- Sandbox, workspace trust, and MCP here are Gemini CLI's own and are distinct from Claude Code, OpenAI Codex, and OpenCode equivalents.
- Source: https://geminicli.com/docs/changelogs/ (v0.72.1, retrieved 2026-12-07)

## Related

- [Announcements v0.38.0 - v0.45.0](./announcements-v0-38-to-v0-45.md)
- [Announcements v0.63.0 - v0.71.0](./announcements-v0-63-to-v0-71.md)
