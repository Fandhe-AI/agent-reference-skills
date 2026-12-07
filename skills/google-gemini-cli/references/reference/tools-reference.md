---
source: https://geminicli.com/docs/reference/tools
---

# Tools reference

Gemini CLI uses tools to interact with your local environment, access information, and perform actions on your behalf. This page lists all built-in tools by category.

## Signature / Usage

Manually triggered tools use shorthand syntax in the prompt:

```text
/tools
/tools desc
```

- File access (`@`): use the `@` symbol followed by a file or directory path to include its content in your prompt. This triggers the `read_many_files` tool.
- Shell commands (`!`): use the `!` symbol followed by a system command to execute it directly. This triggers the `run_shell_command` tool.

## Options / Props

### Execution

| Tool | Kind | Description |
| --- | --- | --- |
| `run_shell_command` | `Execute` | Executes arbitrary shell commands. Supports interactive sessions and background processes. Requires manual confirmation. |

### File System

| Tool | Kind | Description |
| --- | --- | --- |
| `glob` | `Search` | Finds files matching specific glob patterns across the workspace. |
| `grep_search` | `Search` | Searches for a regular expression pattern within file contents. Legacy alias: `search_file_content`. |
| `list_directory` | `Read` | Lists the names of files and subdirectories within a specified path. |
| `read_file` | `Read` | Reads the content of a specific file. Supports text, images, audio, and PDF. |
| `read_many_files` | `Read` | Reads and concatenates content from multiple files. Often triggered by the `@` symbol in your prompt. |
| `replace` | `Edit` | Performs precise text replacement within a file. Requires manual confirmation. |
| `write_file` | `Edit` | Creates or overwrites a file with new content. Requires manual confirmation. |

### Interaction

| Tool | Kind | Description |
| --- | --- | --- |
| `ask_user` | `Communicate` | Requests clarification or missing information via an interactive dialog. |
| `write_todos` | `Other` | Maintains an internal list of subtasks. The model uses this to track its own progress. |

### Task Tracker (Experimental)

Enable via `experimental.taskTracker`.

| Tool | Kind | Description |
| --- | --- | --- |
| `tracker_create_task` | `Other` | Creates a new task in the experimental tracker. |
| `tracker_update_task` | `Other` | Updates an existing task's status, description, or dependencies. |
| `tracker_get_task` | `Other` | Retrieves the full details of a specific task. |
| `tracker_list_tasks` | `Other` | Lists tasks in the tracker, optionally filtered by status, type, or parent. |
| `tracker_add_dependency` | `Other` | Adds a dependency between two tasks, ensuring topological execution. |
| `tracker_visualize` | `Other` | Renders an ASCII tree visualization of the current task graph. |

### MCP

| Tool | Kind | Description |
| --- | --- | --- |
| `list_mcp_resources` | `Search` | Lists all available resources exposed by connected MCP servers. |
| `read_mcp_resource` | `Read` | Reads the content of a specific Model Context Protocol (MCP) resource. |

### Memory

| Tool | Kind | Description |
| --- | --- | --- |
| `activate_skill` | `Other` | Loads specialized procedural expertise from the `.gemini/skills` directory. |
| `get_internal_docs` | `Think` | Accesses Gemini CLI's own documentation for accurate answers about its capabilities. |

### Planning

| Tool | Kind | Description |
| --- | --- | --- |
| `enter_plan_mode` | `Plan` | Switches the CLI to a safe, read-only "Plan Mode" for researching complex changes. |
| `exit_plan_mode` | `Plan` | Finalizes a plan, presents it for review, and requests approval to start implementation. |

### System

| Tool | Kind | Description |
| --- | --- | --- |
| `complete_task` | `Other` | Finalizes a subagent's mission and returns the result to the parent agent. This tool is not available to the user. |

### Task Tracking

| Tool | Kind | Description |
| --- | --- | --- |
| `tracker_add_dependency` | `Think` | Adds a dependency between two existing tasks in the tracker. |
| `tracker_create_task` | `Think` | Creates a new task in the internal tracker to monitor progress. |
| `tracker_get_task` | `Think` | Retrieves the details and current status of a specific tracked task. |
| `tracker_list_tasks` | `Think` | Lists all tasks currently being tracked. |
| `tracker_update_task` | `Think` | Updates the status or details of an existing task. |
| `tracker_visualize` | `Think` | Generates a visual representation of the current task dependency graph. |
| `update_topic` | `Think` | Updates the current topic and status to keep the user informed of progress. |

### Web

| Tool | Kind | Description |
| --- | --- | --- |
| `google_web_search` | `Search` | Performs a Google Search to find up-to-date information. |
| `web_fetch` | `Fetch` | Retrieves and processes content from specific URLs. Outbound requests are validated against private and reserved IP ranges. In Plan Mode, this tool requires explicit user confirmation. |

## Notes

### Automatic execution and security

- **User confirmation:** You must manually approve tools that modify files or execute shell commands (mutators). The CLI shows you a diff or the exact command before you confirm.
- **Sandboxing:** You can run tool executions in secure, containerized environments to isolate changes from your host system (see the Sandboxing guide).
- **Trusted folders:** You can configure which directories allow the model to use system tools (see the Trusted folders guide).
- Review confirmation prompts carefully before allowing a tool to execute.

### Tool discovery and configuration

- `/tools`: lists all registered tools with their display names. `/tools desc`: lists all tools with their full descriptions. Useful for verifying that MCP servers or custom tools are loaded correctly.
- You can enable, disable, or configure specific tools in your settings. For example, you can set a specific pager for shell commands or configure the browser used for web searches.

### Under the hood

- The `ToolRegistry` class manages all available tools. You can extend Gemini CLI with custom tools by configuring `tools.discoveryCommand` in your settings or by connecting to MCP servers. For the internal Tool API, see the `packages/core/src/tools/` directory in GitHub.
- The source lists the `tracker_*` tools in two tables (Task Tracker (Experimental) with Kind `Other`, and Task Tracking with Kind `Think`); both are reproduced as written. Page `file-system-tools.md` documents some parameter names that differ from the argument keys listed in `tool-argument-keys.md`; both are reproduced as written in the source.
- The `activate_skill` tool (Gemini CLI Agent Skills) and MCP tools are Gemini CLI features, distinct from Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage) features of the same names.
- Source: https://geminicli.com/docs/reference/tools (v0.72.1, retrieved 2026-12-07)

### Internal documentation tool (`get_internal_docs`)

- The `get_internal_docs` tool lets Gemini CLI access its own technical documentation to provide more accurate answers about its capabilities and usage.
- `path` (string, optional): the relative path to a specific documentation file (for example, `reference/commands.md`). If omitted, the tool returns a list of all available documentation paths.
- Used when Gemini CLI needs to verify specific details about its internal features, built-in commands, or configuration options. It provides direct access to the Markdown files in the `docs/` directory.
- The tool is used exclusively by Gemini CLI. You cannot invoke this tool manually.
- Behavior: capability discovery (look up how a feature works), reference lookup (verify slash command sub-commands or specific setting names), and self-correction (correct its understanding of Gemini CLI's system logic).
- The official page has no code example and the tool cannot be invoked manually, so it is documented here rather than on its own page.
- Source: https://geminicli.com/docs/tools/internal-docs (v0.72.1, retrieved 2026-12-07)

## Related

- [tool-argument-keys.md](./tool-argument-keys.md)
- [slash-commands-management.md](./slash-commands-management.md)
- [policy-engine.md](./policy-engine.md)
