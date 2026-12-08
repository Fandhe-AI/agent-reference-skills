---
source: https://docs.grok.com/build/agents-window/reference/permissions
---

# permissions.json Reference

Configure MCP tool and terminal command allowlists, and steer the Auto-review mode classifier, so tools run without approval. This page covers the Agents Window; the Terminal UI uses the `[permission]` section of `config.toml`.

## Signature / Usage

```text
~/.cursor/permissions.json              # per-user (applies everywhere)
<workspace>/.cursor/permissions.json    # per-repo (applies in this workspace)
```

```json
{
  "mcpAllowlist": [
    "github:*",
    "linear:*",
    "notion:search"
  ],
  "terminalAllowlist": [
    "git",
    "npm",
    "cargo build",
    "cargo test"
  ]
}
```

```json
{
  "autoRun": {
    "allow_instructions": [
      "Read-only inspections of build artifacts under ./dist are fine."
    ],
    "block_instructions": [
      "Especially for delete operations, I like for the classifier to reject so I can have a chance to review the operation."
    ]
  }
}
```

Effective config when combining a per-user and a per-repo file:

```json
{
  "terminalAllowlist": ["git", "npm", "pnpm", "cargo build", "cargo test"],
  "autoRun": {
    "block_instructions": [
      "Anything that touches my SSH config or shell rc files.",
      "Never run database migrations against the production schema in this repo."
    ]
  }
}
```

## Options / Props

| Field | Type | Default | Description |
| --- | --- | --- | --- |
| `mcpAllowlist` | `string[]` | not set | MCP tools that can run without approval. When set, overrides the in-app MCP allowlist. |
| `terminalAllowlist` | `string[]` | not set | Terminal commands that can run without approval. When set, overrides the in-app terminal allowlist. |
| `autoRun` | `object` | not set | Natural-language guidance for the Auto-review mode classifier. |
| `autoRun.allow_instructions` | `string[]` | — | Hints describing call shapes the classifier should lean toward allowing. |
| `autoRun.block_instructions` | `string[]` | — | Hints describing call shapes the classifier should lean toward blocking, surfacing an approval prompt instead. |

### MCP allowlist format

Each entry is a `server:tool` string, matched case-insensitively; `*` matches any value for that part.

| Pattern | Matches |
| --- | --- |
| `my-server:my_tool` | Exactly the tool `my_tool` from the server named `my-server` |
| `my-server:*` | All tools from `my-server` |
| `*:my_tool` | The tool `my_tool` from any server |
| `*:*` | All tools from all servers |

### Terminal allowlist format

| Pattern | Matches |
| --- | --- |
| `git` | Any command starting with `git` (e.g. `git status`, `git diff`) |
| `git status` | Only `git status` (and anything starting with `git status `) |
| `npm:install*` | `npm install`, `npm install express`, etc. The `:` separates the base command from an args glob. |

## Notes

- Files are optional, read on startup and re-read on change; JSONC is supported; unknown keys are ignored; non-string array entries are silently dropped. When both files exist, arrays in every field are concatenated.
- Precedence: team admin (dashboard) > `permissions.json` (per-user plus per-repo) > IDE settings UI. A key defined in the file replaces the in-app allowlist for that type (the editor becomes read-only; "Add to allowlist" is hidden). MCP, terminal and `autoRun` are independent. If a key is present but evaluates to an empty array, the effective allowlist is empty with no fallback to the IDE.
- MCP server names are the keys used in `mcp.json`; glob-style `*` also works inside names (`my-server:list_*`). Entries without `:` are ignored. Terminal matching is case-sensitive with prefix semantics (`git` matches `git status` but not `gitk`).
- `autoRun` only applies in Auto-review mode, not Allowlist or Run Everything. `allow_instructions` / `block_instructions` are steering, not enforcement; per-user and per-repo entries are concatenated.
- `permissions.json` takes effect only when Run Mode is enabled (Auto-review, Allowlist, or Run Everything). Before Grok Build 3.5, allowlists were not consulted in the deprecated Ask Every Time mode.
- Not a security boundary: allowlists and `autoRun` instructions are best-effort convenience. The Grok Build TUI has its own permissions system (Permissions in the Terminal UI).
- These are Grok Build's own permission files (`.cursor/permissions.json`), distinct from Claude Code settings permissions (anthropic-claude-code-admin), OpenAI Codex approvals (openai-codex) and OpenCode permissions (opencode-usage).
- Source: https://docs.grok.com/build/agents-window/reference/permissions (retrieved 2026-12-07)

## Related

- [sandbox.json reference](./reference-sandbox.md)
- [Third-party hooks](./reference-third-party-hooks.md)
