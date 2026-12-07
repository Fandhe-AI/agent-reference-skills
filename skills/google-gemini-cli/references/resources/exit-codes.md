---
source: https://geminicli.com/docs/resources/troubleshooting#exit-codes
---

# Exit codes

Gemini CLI uses specific exit codes to indicate the reason for termination, which is especially useful for scripting and automation.

## Signature / Usage

Run Gemini CLI with a prompt and inspect its exit code (non-interactive):

```text
gemini "Hello"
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

- `gemini "Hello"` is taken from the v0.5.0 announcement (positional prompt for non-interactive use; synonymous with passing `-p`); the troubleshooting page itself has no command for this section.
- Source: https://geminicli.com/docs/resources/troubleshooting (v0.72.1, retrieved 2026-12-07)

## Related

- [Troubleshooting guide](./troubleshooting.md)
