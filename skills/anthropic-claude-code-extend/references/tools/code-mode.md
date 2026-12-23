<!-- source: https://code.claude.com/docs/en/code-mode / last verified: 2026-12-23 -->

# Code Mode

Experimental and off by default; it may change or be removed in any release. Instead of asking for Bash, Read or Edit calls one at a time, Claude writes JavaScript that makes several tool calls in one step (parallel commands, one result feeding the next, only the needed output returned), and Claude Code runs it in your session through the `REPL` tool. Suited to tasks with many related tool calls.

## Signature / Usage

Start a session with Code Mode on (macOS, Linux, WSL):

```bash
CLAUDE_CODE_EXPERIMENTAL_CODE_MODE=1 claude
```

Windows PowerShell:

```powershell
$env:CLAUDE_CODE_EXPERIMENTAL_CODE_MODE = "1"
claude
```

For every new session, in `~/.claude/settings.json` (the variable is ignored in a project's settings files):

```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_CODE_MODE": "1"
  }
}
```

Claude Code asks you to confirm before the first Code Mode session. An example of code Claude might write:

```javascript
const files = await $`rg -l "function retryPolicy" src`.text();
const target = files.trim().split("\n")[0];
await edit(target, "maxAttempts: 3", "maxAttempts: 5");
({ edited: target, tests: $`npm test -- retryPolicy`.nothrow() });
```

A subagent with a `tools` list needs `REPL` in the list to use Code Mode:

```yaml
tools: Read, Bash, REPL
```

Block Code Mode for an organization in managed settings:

```json
{
  "env": {
    "CLAUDE_CODE_EXPERIMENTAL_CODE_MODE": "0"
  }
}
```

## Options / Props

| Requirement | Value |
| --- | --- |
| Version | v2.1.323+ (v2.1.331+ on a cloud provider) |
| Account | Claude subscription, Console account, or a cloud provider such as Amazon Bedrock, Google Cloud's Agent Platform or Microsoft Foundry; not through a gateway or Claude for Government; organizations with the HIPAA configuration can't use it; doesn't start with an API key helper on a direct connection to Anthropic (see Notes) |
| Model | Claude Opus 5.5, Sonnet 5.5, Haiku 5.5, Fable 5.2 or later |
| Surface | Interactive terminal `claude` session (not the VS Code panel, Desktop app or cloud sessions); native build; Git for Windows on Windows |
| Agent teams / mods / telemetry | Agent teams v2.1.326+; a mod that hooks tool calls v2.1.327+; feature-flag fetching off or OpenTelemetry events and metrics v2.1.329+; tracing v2.1.333+ |

| Check | How it applies to tool calls made by code |
| --- | --- |
| Auto and `bypassPermissions` modes | Code can run from start to finish without a prompt; some calls still prompt |
| Auto mode classifier | Reviews each piece of code before it runs, not each tool call, and doesn't see values computed at run time; keep rules or hooks for calls you must control |
| Other modes | You're prompted for each call that would prompt in that mode |
| `deny` / `ask` rules, `PreToolUse` hooks | Written under the tool's usual name (`Bash`, an MCP tool name). A hook matching `REPL` reads the JavaScript from `tool_input.code`; an `ask` rule for `REPL` makes you approve code first |
| Searches | Code can search with `Grep` / `Glob` without running `Bash`, so cover those tools too |
| Sandbox | Applies to shell commands that code runs; the JavaScript and its file, web and MCP calls run outside it |

## Notes

- Security: auto mode doesn't review each call, and Bash rules match command text, so a denied command can run in a form the rule doesn't match. Use sandboxing, or a container or VM, for limits that don't depend on command text. A compound command can reach a hook as `cd 'app' && git push`, so check each part.
- A `PreToolUse` `command` / `http` hook that fails: with `onFailure` unset a timeout refuses the call, while other failures (such as a missing script) usually let it go on to permission checks; `"block"` refuses in both cases, `"continue"` lets it go on (outcomes from v2.1.329).
- Check or redact what code returns with a `PostToolUse` hook matching `REPL`: return a changed copy of `tool_response` as `updatedToolOutput`, keeping `code`, `stdout` and `stderr` as strings, even when the hook blocks or errors. If the hook crashes, times out or prints invalid JSON, Claude gets the original output. Don't rely on it to hide values in a refused call's input. From v2.1.328 `UserPromptSubmit` hooks don't receive code output.
- Limitations: a Code Mode session resumes only with Code Mode on (keep the variable set for `claude --continue` / `--resume`); after running with a subscription or Console account it can't resume on a cloud provider; no connector file transfers, Remote Control, Claude in Chrome, computer use or MCP events; it can't move to the Desktop app or become a background session, and `/fork` can't start a background copy.
- Code you wait for stops after ten minutes; background code (start in auto or `bypassPermissions` mode) can run up to two hours. `Esc` stops it while Claude responds or waits; stop background code with `/tasks` and `x`, and check `/tasks` for subagents, shell commands and MCP calls the code started.
- Turn off: remove `CLAUDE_CODE_EXPERIMENTAL_CODE_MODE` from your shell, `~/.claude/settings.json` and any `--settings` file, or set `0` (a `0` in one place wins over `1` elsewhere). Managed settings can block it but can't turn it on. With a cloud provider, deploy the block through MDM or a managed settings file.
- A higher-ranked managed source added only for this variable makes Claude Code ignore an existing policy's permission rules and most other settings by default; add the variable to the existing policy's `env` block (and to server-managed settings that already deliver a policy).
- Code can read values such as a token in a file and pass it on: with OpenTelemetry, leave `OTEL_LOG_TOOL_DETAILS` / `OTEL_LOG_TOOL_CONTENT` unset if the backend shouldn't receive them. Calls from code have `tool_use_id` values starting `repl_` or `toolu_cc_`.
- If `Code Mode (experimental) isn't available` shows at the start, the line and `/status` give the reason. For `it doesn't work with an API key helper`, remove `apiKeyHelper`, `ANTHROPIC_AUTH_TOKEN` and any `Authorization` or `X-Api-Key` header in `ANTHROPIC_CUSTOM_HEADERS`, then sign in or set `ANTHROPIC_API_KEY`. For `this launch's tool options`, start without `--restricted`, add `REPL` to `--tools`, and remove `REPL` from `--disallowedTools` and your `deny` rules.
- Source: https://code.claude.com/docs/en/code-mode.md (retrieved 2026-12-23)

## Related

- [tools-reference.md](./tools-reference.md)
- [hooks.md](../hooks/hooks.md)
- [sub-agents.md](../subagents/sub-agents.md)
- [mcp.md](../mcp/mcp.md)
