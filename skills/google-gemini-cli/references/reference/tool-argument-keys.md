---
source: https://geminicli.com/docs/reference/tools
---

# Tool argument keys

JSON argument keys of each built-in tool, needed when writing `argsPattern` rules for the policy engine.

## Signature / Usage

To write a policy rule that blocks any `write_file` call targeting a `.env` file, match against the `file_path` key:

```toml
[[rule]]
toolName = "write_file"
argsPattern = '"file_path":".*\.env"'
decision = "deny"
priority = 100
denyMessage = "Writing to .env files is not allowed."
```

## Options / Props

| Tool | JSON argument keys |
| --- | --- |
| `run_shell_command` | `command`, `description`, `dir_path`, `is_background` |
| `glob` | `pattern`, `dir_path`, `case_sensitive`, `respect_git_ignore`, `respect_gemini_ignore` |
| `grep_search` | `pattern`, `dir_path`, `include_pattern`, `exclude_pattern`, `names_only`, `case_sensitive`, `fixed_strings`, `context`, `after`, `before`, `no_ignore`, `max_matches_per_file`, `total_max_matches` |
| `list_directory` | `dir_path`, `ignore`, `file_filtering_options` |
| `read_file` | `file_path`, `start_line`, `end_line` |
| `read_many_files` | `include`, `exclude`, `recursive`, `useDefaultExcludes` |
| `write_file` | `file_path`, `content` |
| `replace` | `file_path`, `old_string`, `new_string`, `instruction`, `allow_multiple` |
| `ask_user` | `questions` (array of `question`, `header`, `type`, `options`) |
| `write_todos` | `todos` (array of `description`, `status`) |
| `activate_skill` | `name` |
| `get_internal_docs` | `path` |
| `enter_plan_mode` | `reason` |
| `exit_plan_mode` | `plan_path` |
| `tracker_create_task` | `title`, `description`, `type` |
| `tracker_update_task` | `id`, `title`, `description`, `status`, `dependencies` |
| `tracker_get_task` | `id` |
| `tracker_list_tasks` | `status`, `type`, `parentId` |
| `tracker_add_dependency` | `taskId`, `dependencyId` |
| `tracker_visualize` | _(none)_ |
| `update_topic` | `title`, `summary`, `strategic_intent` |
| `google_web_search` | `query` |
| `web_fetch` | `prompt` |

## Notes

- The table lists the keys that appear in the JSON representation of each tool's arguments. For full argument descriptions and types, see the individual tool pages.
- Some key names here (for example `dir_path`, `include_pattern`, `start_line`) differ from the parameter names shown on the individual tool pages (for example `path`, `include`, `offset`); both are reproduced as written in the source. The policy engine matches against the JSON keys in this table.
- Gemini CLI policy rules are distinct from the permission rules of Claude Code (anthropic-claude-code-* skills), OpenAI Codex (openai-codex) and OpenCode (opencode-usage).
- Source: https://geminicli.com/docs/reference/tools (v0.72.1, retrieved 2026-12-07)

## Related

- [policy-toml-schema.md](./policy-toml-schema.md)
- [tools-reference.md](./tools-reference.md)
- [file-system-tools.md](./file-system-tools.md)
