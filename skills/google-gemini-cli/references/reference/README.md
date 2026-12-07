# reference

| Name | Description | Path |
| --- | --- | --- |
| Slash commands: session and history | Built-in slash commands for conversation context, checkpoints, resuming, rewinding, statistics, and exiting | [slash-commands-session.md](./slash-commands-session.md) |
| Slash commands: agents, extensions, hooks, MCP, memory, skills, tools | Built-in slash commands that manage subagents, extensions, hooks, MCP servers, memory, skills, policies, and tools | [slash-commands-management.md](./slash-commands-management.md) |
| Slash commands: general, UI and configuration | Built-in slash commands for version info, authentication, models, plan mode, settings, IDE integration, and vim mode | [slash-commands-general.md](./slash-commands-general.md) |
| At commands (@) | Includes file or directory content in a prompt, with git-aware filtering | [at-commands.md](./at-commands.md) |
| Shell mode and passthrough commands (!) | The ! prefix for running shell commands directly from within the CLI | [shell-mode.md](./shell-mode.md) |
| Keyboard shortcuts | Default keyboard shortcuts for editing input, navigating history, and controlling the UI | [keyboard-shortcuts.md](./keyboard-shortcuts.md) |
| Customizing keybindings | keybindings.json to add alternative keybindings or remove default ones | [keyboard-customization.md](./keyboard-customization.md) |
| Vi mode shortcuts | NORMAL and INSERT mode operations when vim mode is enabled | [keyboard-vi-mode.md](./keyboard-vi-mode.md) |
| Memory Import Processor | Modularizing GEMINI.md files by importing content with the @file.md syntax | [memory-import.md](./memory-import.md) |
| Policy engine: quick start and core concepts | Fine-grained rules that allow, deny, or ask for confirmation before tool execution | [policy-engine.md](./policy-engine.md) |
| Policy engine: priority tiers, approval modes and rule matching | How rule conflicts are resolved: tier bases, priority formula, approval modes, and matching order | [policy-priority-and-modes.md](./policy-priority-and-modes.md) |
| Policy engine: locations, admin policies and security requirements | Where policies are defined, admin policies, and security requirements | [policy-configuration.md](./policy-configuration.md) |
| Policy engine: TOML rule schema and special syntax | Fields of a TOML policy rule and shorthands for shell commands, MCP tools, and subagents | [policy-toml-schema.md](./policy-toml-schema.md) |
| Tools reference | All built-in tools listed by category | [tools-reference.md](./tools-reference.md) |
| Tool argument keys | JSON argument keys of each built-in tool, needed for argsPattern rules | [tool-argument-keys.md](./tool-argument-keys.md) |
| Ask User tool (`ask_user`) | Asks one or more questions with multiple-choice, free-form, or Yes/No answers | [ask-user.md](./ask-user.md) |
| File system tools | list_directory, read_file, write_file, glob, grep_search, and replace, scoped to the root directory | [file-system-tools.md](./file-system-tools.md) |
| Internal documentation tool (`get_internal_docs`) | Lets the CLI access its own technical documentation | [get-internal-docs.md](./get-internal-docs.md) |
| Memory files | Persisting durable facts and project details by editing Markdown memory files | [memory-files.md](./memory-files.md) |
| Planning tools (`enter_plan_mode`, `exit_plan_mode`) | Switching into a read-only Plan Mode and signaling plan finalization | [planning-tools.md](./planning-tools.md) |
| Shell tool (`run_shell_command`) | Lets the model execute commands on the system shell | [run-shell-command.md](./run-shell-command.md) |
| Todo tool (`write_todos`) | Maintains an internal list of subtasks for multi-step requests | [write-todos.md](./write-todos.md) |
| Tracker tools (`tracker_*`) | Experimental tools that maintain a persistent graph of tasks and dependencies | [tracker-tools.md](./tracker-tools.md) |
| Web fetch tool (`web_fetch`) | Retrieves and processes content from URLs given in the prompt | [web-fetch.md](./web-fetch.md) |
| Web search tool (`google_web_search`) | Retrieves up-to-date information from the internet via Google Search | [web-search.md](./web-search.md) |
