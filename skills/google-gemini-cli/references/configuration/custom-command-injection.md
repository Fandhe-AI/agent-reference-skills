---
source: https://geminicli.com/docs/cli/custom-commands
---

# Custom command shell and file injection

Custom command prompts can execute shell commands with `!{...}` and inject file or directory content with `@{...}`.

## Signature / Usage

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

When you run `/git:commit`, the CLI first executes `git diff --staged`, then replaces `!{git diff --staged}` with the output of that command before sending the final, complete prompt to the model.

File injection example (`review.toml`):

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

## Options / Props

| Syntax | Behavior |
| --- | --- |
| `!{...}` | Executes a shell command and injects its output into the prompt. The CLI prompts for confirmation before running. |
| `@{path/to/file.txt}` | Replaced by the content of `file.txt`. |
| `@{path/to/dir}` | The directory is traversed and each file within it and all subdirectories is inserted into the prompt. Respects `.gitignore` and `.geminiignore` if enabled. |

## Notes

### Executing shell commands with `!{...}`

- When a custom command attempts to execute a shell command, Gemini CLI prompts you for confirmation before proceeding. This is a security measure to ensure that only intended commands can be run.
- **Argument substitution:** If `{{args}}` is present inside the block, it is automatically shell-escaped.
- **Robust parsing:** The parser handles complex shell commands that include nested braces, such as JSON payloads. The content inside `!{...}` must have balanced braces (`{` and `}`). To execute a command containing unbalanced braces, wrap it in an external script file and call the script within the `!{...}` block.
- **Security check and confirmation:** The CLI performs a security check on the final, resolved command (after arguments are escaped and substituted). A dialog shows the exact command(s) to be executed.
- **Execution and error reporting:** If the command fails, the output injected into the prompt includes the error messages (stderr) followed by a status line, for example, `[Shell command exited with code 1]`.

### Injecting file content with `@{...}`

- **Multimodal support**: If the path points to a supported image (for example, PNG, JPEG), PDF, audio, or video file, it is encoded and injected as multimodal input. Other binary files are handled gracefully and skipped.
- **Workspace-aware**: The command searches for the path in the current directory and any other workspace directories. Absolute paths are allowed if they are within the workspace.
- **Processing order**: File content injection with `@{...}` is processed before shell commands (`!{...}`) and argument substitution (`{{args}}`).
- **Parsing**: The parser requires the content inside `@{...}` (the path) to have balanced braces (`{` and `}`).
- When you run `/review FileCommandLoader.ts`, the `@{docs/best-practices.md}` placeholder is replaced by the content of that file, and `{{args}}` is replaced by the text you provided, before the final prompt is sent to the model.
- Source: https://geminicli.com/docs/cli/custom-commands (v0.72.1)

## Related

- [Custom commands](./custom-commands.md)
- [Custom command arguments](./custom-command-arguments.md)
- [Ignoring files (.geminiignore)](./geminiignore.md)
