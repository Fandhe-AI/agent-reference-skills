---
source: https://geminicli.com/docs/cli/custom-commands
---

# Custom command arguments

Custom commands handle arguments in two ways, chosen automatically from the content of the command's `prompt`: context-aware injection with `{{args}}`, or default argument handling.

## Signature / Usage

```toml
# Invoked via: /git:fix "Button is misaligned"

description = "Generates a fix for a given issue."
prompt = "Please provide a code fix for the issue described here: {{args}}."
```

The model receives:

`Please provide a code fix for the issue described here: "Button is misaligned".`

## Options / Props

| Prompt contains | Behavior |
| --- | --- |
| `{{args}}` outside `!{...}` | Raw injection: arguments are injected exactly as the user typed them. |
| `{{args}}` inside `!{...}` | Arguments are automatically shell-escaped before replacement, preventing command injection. |
| No `{{args}}` and arguments given (for example, `/mycommand arg1`) | The full typed command is appended to the end of the prompt, separated by two newlines. |
| No `{{args}}` and no arguments (for example, `/mycommand`) | The prompt is sent exactly as it is, with nothing appended. |

## Notes

### Shell-escaped arguments

Example (`/grep-code.toml`):

```toml
prompt = """
Please summarize the findings for the pattern `{{args}}`.

Search Results:
!{grep -r {{args}} .}
"""
```

When you run `/grep-code It's complicated`:

1. The CLI sees `{{args}}` used both outside and inside `!{...}`.
2. Outside: The first `{{args}}` is replaced raw with `It's complicated`.
3. Inside: The second `{{args}}` is replaced with the escaped version (for example, on Linux: `"It\'s complicated"`).
4. The command executed is `grep -r "It's complicated" .`.
5. The CLI prompts you to confirm this exact, secure command before execution.
6. The final prompt is sent.

### Default argument handling

Example (`changelog.toml`), showing a robust command that defines a role, explains where the user's input is, and specifies the expected format and behavior:

```toml
# In: <project>/.gemini/commands/changelog.toml
# Invoked via: /changelog 1.2.0 added "Support for default argument parsing."

description = "Adds a new entry to the project's CHANGELOG.md file."
prompt = """
# Task: Update Changelog

You are an expert maintainer of this software project. A user has invoked a command to add a new entry to the changelog.

**The user's raw command is appended below your instructions.**

Your task is to parse the `<version>`, `<change_type>`, and `<message>` from their input and use the `write_file` tool to correctly update the `CHANGELOG.md` file.

## Expected Format
The command follows this format: `/changelog <version> <type> <message>`
- `<type>` must be one of: "added", "changed", "fixed", "removed".

## Behavior
1. Read the `CHANGELOG.md` file.
2. Find the section for the specified `<version>`.
3. Add the `<message>` under the correct `<type>` heading.
4. If the version or type section doesn't exist, create it.
5. Adhere strictly to the "Keep a Changelog" format.
"""
```

When you run `/changelog 1.2.0 added "New feature"`, the final text sent to the model is the original prompt followed by two newlines and the command you typed.

- Source: https://geminicli.com/docs/cli/custom-commands (v0.72.1)

## Related

- [Custom commands](./custom-commands.md)
- [Custom command shell and file injection](./custom-command-injection.md)
