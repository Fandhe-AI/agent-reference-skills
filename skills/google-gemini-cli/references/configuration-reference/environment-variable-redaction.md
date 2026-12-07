---
source: https://geminicli.com/docs/reference/configuration
---

# Environment variable redaction

To prevent accidental leakage of sensitive information, Gemini CLI automatically redacts potential secrets from environment variables when executing tools (such as shell commands). This "best effort" redaction applies to variables inherited from the system or loaded from `.env` files.

The settings table of the same document lists `security.environmentVariableRedaction.enabled` with a default of `false`, and the hooks best practices page states that environment redaction is currently off by default; set `security.environmentVariableRedaction.enabled` to `true` to turn it on.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/hooks/best-practices (Sanitize environment).

```json
{
  "security": {
    "environmentVariableRedaction": {
      "enabled": true,
      "allowed": ["MY_REQUIRED_TOOL_KEY"]
    }
  }
}
```

**Default Redaction Rules:**

- **By Name:** Variables are redacted if their names contain sensitive terms like `TOKEN`, `SECRET`, `PASSWORD`, `KEY`, `AUTH`, `CREDENTIAL`, `PRIVATE`, or `CERT`.
- **By Value:** Variables are redacted if their values match known secret patterns, such as:
  - Private keys (RSA, OpenSSH, PGP, etc.)
  - Certificates
  - URLs containing credentials
  - API keys and tokens (GitHub, Google, AWS, Stripe, Slack, etc.)
- **Specific Blocklist:** Certain variables like `CLIENT_ID`, `DB_URI`, `DATABASE_URL`, and `CONNECTION_STRING` are always redacted by default.

**Allowlist (Never Redacted):**

- Common system variables (for example, `PATH`, `HOME`, `USER`, `SHELL`, `TERM`, `LANG`).
- Variables starting with `GEMINI_CLI_`.
- GitHub Action specific variables.

## Options / Props

You can customize this behavior in your `settings.json` file:

| Name | Type | Description |
| --- | --- | --- |
| `security.environmentVariableRedaction.enabled` | boolean | Enable redaction of environment variables that may contain secrets. Default: `false`. Requires restart: Yes |
| `security.environmentVariableRedaction.allowed` | array | Environment variables to always allow (bypass redaction). Default: `[]`. Requires restart: Yes |
| `security.environmentVariableRedaction.blocked` | array | Environment variables to always redact. Default: `[]`. Requires restart: Yes |

## Notes

- Source inconsistency: the Environment variable redaction section says Gemini CLI "automatically redacts" potential secrets and configures `security.allowedEnvironmentVariables` / `security.blockedEnvironmentVariables`, while the settings table of the same document lists `security.environmentVariableRedaction.enabled` (default `false`), `.allowed` and `.blocked`, and the hooks best practices page says "Environment redaction is currently **OFF by default**" and enables it with `security.environmentVariableRedaction.enabled: true`. The `security.allowedEnvironmentVariables` / `security.blockedEnvironmentVariables` keys of that section are not in the v0.72.1 settings table, so this page uses the `security.environmentVariableRedaction.*` keys from the table (`enabled`, `allowed`, `blocked`).
- MCP server processes are sanitized separately: by default the CLI redacts sensitive environment variables from the environment passed to MCP servers unless they are listed in the server's `env` property (see [MCP server configuration](https://geminicli.com/docs/tools/mcp-server)). The docs do not state whether `security.environmentVariableRedaction.enabled` governs that behavior.
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)
- Source: https://geminicli.com/docs/hooks/best-practices (v0.72.1, retrieved 2026-12-07)

## Related

- [security](https://geminicli.com/docs/reference/configuration)
- [environment-variables](./environment-variables.md)
- [MCP server configuration](https://geminicli.com/docs/tools/mcp-server)
