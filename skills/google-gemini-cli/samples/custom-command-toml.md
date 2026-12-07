---
source: https://geminicli.com/docs/cli/custom-commands
---

# Custom Commands (TOML)

Save reusable prompts as `/commands` with shell (`!{...}`), file (`@{...}`) and argument (`{{args}}`) injection.

## Signature / Usage

`<project>/.gemini/commands/git/commit.toml` becomes `/git:commit`:

````toml
# In: <project>/.gemini/commands/git/commit.toml
# Invoked via: /git:commit

description = "Generates a Git commit message based on staged changes."

# The prompt uses !{...} to execute the command and inject its output.
prompt = """
Please generate a Conventional Commit message based on the following git diff:

```diff
!{git diff --staged}
```

"""

````

Arguments with shell escaping inside `!{...}`:

```toml
prompt = """
Please summarize the findings for the pattern `{{args}}`.

Search Results:
!{grep -r {{args}} .}
"""
```

File injection plus arguments:

```toml
# In: <project>/.gemini/commands/review.toml
# Invoked via: /review FileCommandLoader.ts

description = "Reviews the provided context using a best practice guide."
prompt = """
You are an expert code reviewer.

Your task is to review {{args}}.

Use the following best practices when providing your review:

@{docs/best-practices.md}
"""
```

Pick up new files without restarting:

```text
/commands reload
```

## Notes

- `prompt` is required; `description` is optional. Global commands live in `~/.gemini/commands/`; project commands override them on name clash.
- Subdirectories namespace commands (`git/commit.toml` is `/git:commit`).
- Without `{{args}}`, the typed command is appended to the prompt after two newlines.
- Shell injections ask for confirmation showing the exact resolved command. `{{args}}` inside `!{...}` is shell-escaped.
- `@{...}` is processed before `!{...}` and `{{args}}`.
- These are Gemini CLI TOML commands, not Claude Code Markdown slash commands.
- Source: https://geminicli.com/docs/cli/custom-commands (v0.72.1)

## Related

- [Custom commands](../references/configuration/custom-commands.md)
- [Custom command arguments](../references/configuration/custom-command-arguments.md)
- [Custom command injection](../references/configuration/custom-command-injection.md)
