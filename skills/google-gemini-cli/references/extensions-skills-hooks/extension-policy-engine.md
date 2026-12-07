---
source: https://geminicli.com/docs/extensions/reference#policy-engine
---

# Extension policy engine rules

Extensions can contribute policy rules and safety checkers to the Gemini CLI Policy Engine via `.toml` files in a `policies/` directory.

## Signature / Usage

**Example `policies.toml`**

```toml
[[rule]]
mcpName = "my_server"
toolName = "dangerous_tool"
decision = "ask_user"
priority = 100

[[safety_checker]]
mcpName = "my_server"
toolName = "write_data"
priority = 200
[safety_checker.checker]
type = "in-process"
name = "allowed-path"
required_context = ["environment"]
```

## Notes

- Create a `policies/` directory in your extension's root and place `.toml` policy files inside it. Gemini CLI automatically loads all `.toml` files from this directory. They take effect when the extension is activated.
- Rules contributed by extensions run in their own tier (tier 2), alongside workspace-defined policies. This tier has higher priority than the default rules but lower priority than user or admin policies.
- Warning: for security, Gemini CLI ignores any `allow` decisions or `yolo` mode configurations in extension policies, so an extension cannot automatically approve tool calls or bypass security measures without your confirmation.
- Gemini CLI's policy engine is a Gemini CLI mechanism, distinct from Claude Code permissions (anthropic-claude-code-admin), OpenAI Codex rules/approvals (openai-codex), and OpenCode permissions (opencode-usage).
- Source inconsistency: the example uses the MCP server name `my_server`, while the policy engine reference (https://geminicli.com/docs/reference/policy-engine) says not to use underscores in MCP server names because the parser splits fully qualified names on the first underscore after `mcp_`; prefer a name such as `my-server`.
- Source: https://geminicli.com/docs/extensions/reference (v0.72.1, retrieved 2026-12-07)

## Related

- [extension-contents.md](./extension-contents.md)
- [extension-manifest.md](./extension-manifest.md)
