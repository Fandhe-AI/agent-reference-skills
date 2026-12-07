---
source: https://geminicli.com/docs/resources/troubleshooting#exit-codes
---

# Exit codes

Gemini CLI uses specific exit codes to indicate the reason for termination, which is especially useful for scripting and automation.

## Signature / Usage

Run Gemini CLI with a prompt and inspect its exit code (non-interactive):

Adapted (not in the official docs): `-p` is added so the prompt runs non-interactively; in v0.72.1 a positional prompt on a TTY starts an interactive session.

```text
gemini -p "Hello"
```

## Options / Props

| Exit Code | Error Type | Description |
| --- | --- | --- |
| 41 | `FatalAuthenticationError` | An error occurred during the authentication process. |
| 42 | `FatalInputError` | Invalid or missing input was provided to the CLI. (non-interactive mode only) |
| 44 | `FatalSandboxError` | An error occurred with the sandboxing environment (for example, Docker, Podman, or Seatbelt). |
| 52 | `FatalConfigError` | A configuration file (`settings.json`) is invalid or contains errors. |
| 53 | `FatalTurnLimitedError` | The maximum number of conversational turns for the session was reached. (non-interactive mode only) |

## Notes

- Adapted from the official docs: `gemini "Hello"` is taken from the v0.5.0 announcement, which describes a positional prompt as non-interactive and synonymous with `-p`; the v0.72.1 CLI cheatsheet and automation tutorial say a positional prompt on a TTY starts an interactive session, so the example passes `-p`. The troubleshooting page itself has no command for this section.
- Source: https://geminicli.com/docs/resources/troubleshooting (v0.72.1, retrieved 2026-12-07)

## Related

- [Troubleshooting guide](./troubleshooting.md)
