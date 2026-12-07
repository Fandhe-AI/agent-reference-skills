---
source: https://geminicli.com/docs/cli/tutorials/file-management
---

# File management

Explore, analyze, and modify a codebase with Gemini CLI: include files and directories with `@`, find files, edit and create files, review diffs, and hide files with `.geminiignore`.

## Signature / Usage

Include a file directly with `@`:

Adapted (not in the official docs): the fence language is set to `text` and the inline-code backticks around the prompt are removed.

```text
@src/components/UserProfile.tsx Explain how this component handles user data.
```

Chain several `@` references:

Adapted (not in the official docs): the fence language is set to `text` and the inline-code backticks around the prompt are removed.

```text
@src/components/UserProfile.tsx @src/types/User.ts Refactor the component to use the updated User interface.
```

Include an entire directory:

Adapted (not in the official docs): the fence language is set to `text` and the inline-code backticks around the prompt are removed.

```text
@src/utils/ Check these utility functions for any deprecated API usage.
```

Find a file when the path is unknown:

Adapted (not in the official docs): the fence language is set to `text` and the inline-code backticks around the prompt are removed.

```text
Find the file that defines the UserProfile component.
```

Modify code (uses the `replace` tool):

Adapted (not in the official docs): the fence language is set to `text` and the inline-code backticks around the prompt are removed.

```text
Update @src/components/UserProfile.tsx to show a loading spinner if the user data is null.
```

Create a file (uses the `write_file` tool):

Adapted (not in the official docs): the fence language is set to `text` and the inline-code backticks around the prompt are removed.

```text
Create a new file @src/components/LoadingSpinner.tsx with a simple Tailwind CSS spinner.
```

Proposed changes are shown as a unified diff:

```diff
- if (!user) return null;
+ if (!user) return <LoadingSpinner />;
```

Verify the result (uses the `run_shell_command` tool):

Adapted (not in the official docs): the fence language is set to `text` and the inline-code backticks around the prompt are removed.

```text
Run the tests for the UserProfile component.
```

Hide files from the agent with a `.geminiignore` file in the project root:

```text
.env
local-db-dump.sql
private-notes.md
```

## Notes

- Prerequisites: Gemini CLI installed and authenticated; a project directory (for example, a git repository).
- `@` forces the CLI to read the file immediately and inject its content into the prompt. Including whole directories consumes more tokens. Source inconsistency: this tutorial describes a directory reference as reading the whole directory into the prompt, while the `@` command reference ([at-commands.md](../reference/at-commands.md)) says a directory path is passed to the model so it can inspect the directory with its tools without eagerly reading every nested file, and the v0.65.0 announcement records deferred recursive file reads for directory references; for v0.72.1, a file reference injects the file content and a directory reference is read on demand.
- Without a known path, Gemini uses the `glob` or `list_directory` tools to find files.
- Before any file is modified, Gemini CLI presents a unified diff: red lines (-) are removed, green lines (+) are added. Press **y** to apply, **n** to cancel and refine the prompt.
- By default Gemini CLI respects `.gitignore` (for example `node_modules`, build artifacts). Use `.geminiignore` to hide sensitive or large files without ignoring them in Git.
- Gemini CLI is Google's product and is distinct from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage); `.geminiignore` and the `@` syntax are Gemini CLI conventions.
- Adapted from the official docs: the source puts each chat prompt in a `bash` or `none` fence and also wraps it in inline-code backticks; the prompts are typed into the Gemini CLI input box, not a shell, so they are shown in `text` fences without the backticks.
- Source: https://geminicli.com/docs/cli/tutorials/file-management (v0.72.1)

## Related

- [memory-management.md](./memory-management.md)
- [shell-commands.md](./shell-commands.md)
