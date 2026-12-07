---
source: https://docs.grok.com/build/agents-window/enterprise/llm-safety-and-controls
---

# LLM safety and controls

Control what agents can do, set up safety guardrails, and steer LLM behavior. Two complementary approaches: deterministic security controls and non-deterministic LLM steering.

## Signature / Usage

Hook that intercepts shell commands and blocks raw git usage, directing users to the GitHub CLI:

```bash
#!/bin/bash
input=$(cat)
command=$(echo "$input" | jq -r '.command')

if [[ "$command" =~ git[[:space:]] ]]; then
    cat << EOF
{
  "permission": "deny",
  "userMessage": "Git command blocked. Please use gh tool instead.",
  "agentMessage": "Use 'gh' commands instead of raw git."
}
EOF
fi
```

Hook that scans file contents for GitHub API keys and blocks access if found:

Adapted (not in the official docs): the hook exits `0` after printing the deny response instead of `exit 3`; Grok Build reads the JSON only on exit `0`, and any code other than `0` or `2` is a hook failure that lets the action proceed.

```bash
#!/bin/bash
input=$(cat)
content=$(echo "$input" | jq -r '.content')

if echo "$content" | grep -qE 'gh[ps]_[A-Za-z0-9]{36}'; then
    cat << EOF
{
  "permission": "deny"
}
EOF
    exit 0
fi
```

Hooks-based DLP, before prompt submission:

Adapted (not in the official docs): the hook exits `0` after printing the `"continue": false` response instead of `exit 1`, for the same reason (exit `1` is a hook failure and the prompt is sent).

```bash
#!/bin/bash
input=$(cat)
prompt=$(echo "$input" | jq -r '.prompt')

# Check for API keys
if echo "$prompt" | grep -qE 'api[_-]?key.*[A-Za-z0-9]{32}'; then
    cat << EOF
{
  "continue": false,
  "userMessage": "Prompt contains what looks like an API key. Remove it and try again."
}
EOF
    exit 0
fi

# Allow if no sensitive data found
cat << EOF
{
  "continue": true
}
EOF
```

Third-party DLP integration (call your DLP vendor's API from a hook):

Adapted (not in the official docs): the request body and the deny response are built with `jq -n --arg` instead of interpolating `$content` and `$violation` into JSON strings.

```bash
#!/bin/bash
input=$(cat)
content=$(echo "$input" | jq -r '.content')

# Send to DLP API
response=$(curl -s -X POST "https://dlp-api.company.com/analyze" \
  -H "Authorization: Bearer $DLP_API_TOKEN" \
  -H "Content-Type: application/json" \
  -d "$(jq -n --arg text "$content" '{text: $text}')")

# Parse response
is_allowed=$(echo "$response" | jq -r '.allowed')

if [ "$is_allowed" = "true" ]; then
    cat << EOF
{
  "permission": "allow"
}
EOF
else
    violation=$(echo "$response" | jq -r '.violation_type')
    jq -n --arg violation "$violation" -f /dev/stdin << 'EOF'
{
  "permission": "deny",
  "userMessage": "Content blocked by DLP policy: \($violation)"
}
EOF
fi
```

File system permissions to restrict access to secret files:

```bash
# Make secrets readable only by specific users
chmod 600 .env
chown app-user:app-user .env

# Or use separate directories with restricted access
chmod 700 /etc/app/secrets
```

## Notes

- Two approaches: security controls (terminal command restrictions, enforcement hooks that reject operations, approval workflows, sandboxing) are hard boundaries and the primary defense; LLM steering (Rules, Commands, MCP context enrichment) improves quality but does not guarantee prevention. Use both.
- Terminal commands: by default Grok Build requires approval before executing any terminal command (approve, deny, or modify). Auto-approval risks destructive commands running before review. In Grok Build 3.6 and above, end users choose between **Auto-review** (the default), **Allowlist**, and **Run Everything**. Auto-review runs allowlisted calls, sandboxes shell commands when it can, and routes the rest through an LLM classifier returning allow or block. An allowlist (e.g. `npm install`, `pip install`, `cargo build`, `make test`) is best-effort, not a security boundary; combine with hooks. Enterprise teams configure Run Mode policies in the team dashboard.
- Hook points: before prompt submission (block API keys, credentials, PII, proprietary information); before file reading (redact or block secrets, PII, proprietary algorithms); after code generation (SQL injection, XSS, licensed code, credentials); before terminal execution (block `git push`, require approval for `sudo`, block database `DROP`).
- `.cursorignore` works like `.gitignore` and excludes matching files from agent file reading and context selection. It is not a security boundary: users can read ignored files, agents might find ways to access them, and terminal commands and MCP tools can still read them. Use file system permissions or encryption.
- `.cursor` directory protection (Enterprise, team dashboard ".cursor Directory Protection"): agents cannot modify files in `.cursor/`, delete it, or change rules or settings files; users can still edit manually, and agents require approval.
- Browser origin controls (Enterprise, team dashboard "Browser Controls"): allowlist of domains the agent browser tool may navigate to; other origins are blocked.
- DLP integration: endpoint DLP agents can inspect traffic to `*.cursor.sh`; hooks-based DLP (before prompt submission, after code generation) and third-party DLP API calls from hooks.
- Approval on every action is possible (reading files, editing files, terminal commands, network requests) but slows development; most teams use hooks to block dangerous operations.
- Model provider safety systems (Anthropic, Google, SpaceXSI) filter harmful content but are not security boundaries.
- Sandboxing considerations: agents run on your local machine by default with your account's permissions; there is no security boundary between agents and your user account. For stronger isolation, use Cloud Agents, file system permissions, or a dedicated development machine. Keep sensitive repositories separate and use encrypted filesystems that are not mounted where Grok Build has access.
- Steering: Rules (user, project, team scopes) add instructions to the context before every request and are suggestions, not guarantees. Commands package reusable prompts invoked with slash commands such as `/test` or `/deploy`, scoped to teams, projects, or users. MCP servers enrich context with external data; unlike hooks they don't enforce policies.
- Rules, commands, hooks, MCP, sandboxing and approvals here are Grok Build features, distinct from Claude Code (anthropic-claude-code-extend, anthropic-claude-code-admin), OpenAI Codex (openai-codex), and OpenCode (opencode-usage).
- Grok Build administration is a separate product from Claude Code administration (anthropic-claude-code-admin) and from OpenCode Console (opencode-console).
- Adapted from the official docs: the third-party DLP hook in the source interpolates `$content` (file contents) and `$violation` directly into JSON strings, which produces invalid JSON for content containing quotes or newlines; the request body and the deny response are built with `jq -n --arg` instead.
- Adapted from the official docs: the GitHub-key scan hook ends with `exit 3` and the prompt DLP hook with `exit 1` after printing the block response. The hooks page (https://docs.grok.com/build/agents-window/hooks) says exit `0` uses the JSON output, exit `2` blocks the action, and other codes are a hook failure where the action proceeds (fail-open by default), so with the source exit codes the secret is still read or sent. Both examples exit `0` so the deny / `continue: false` response is applied.
- Omitted: the "after code generation" DLP example that posts to `https://dlp.yourcompany.com/scan` (see the official page).
- Source: https://docs.grok.com/build/agents-window/enterprise/llm-safety-and-controls (retrieved 2026-12-07)

## Related

- [Security and privacy hardening](./security-hardening.md)
- [Compliance and monitoring](./compliance-and-monitoring.md)
- [Model and integration management](./model-and-integration-management.md)
- [Network configuration](./network-configuration.md)
