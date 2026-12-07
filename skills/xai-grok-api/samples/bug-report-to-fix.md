---
source: https://docs.grok.com/cookbook/examples/bug-report-to-fix
---

# Bug Report to Fix

Cookbook coding agent that turns a bug report into a tested fix with the built-in shell tool, a `write_file` function tool, an allowlist, and human approval for other commands.

## Signature / Usage

Run the web app (Node.js 22.13 or later; `XAI_API_KEY` in `.env` at the repo root or exported):

```bash
cd examples/bug-report-to-fix/typescript
npm install
npm run web
```

Fix a bug from the terminal with the number of a sample report or your own description:

```bash
npm start -- 2
npm start -- "A sticker priced at \$0.29 shows up in the cart as \$0.28"
```

## Notes

- Paths are relative to the root of the official cookbook repository, xai-cookbook (https://github.com/xai-org/xai-cookbook); `cd examples/bug-report-to-fix/typescript` assumes you start there.
- Each turn streams a `grok-4.7` request with two tools: the built-in `shell` tool and the function tool `write_file`. The stream's `client_tool_call` event delivers each call; the loop sends outputs back, stops on a turn without calls, and caps at 25 turns.
- A `shell_call` holds commands in `action.commands`; the reply is one `shell_call_output` per call with one entry per command. Commands run in a scratch copy of the repo against an allowlist, without a shell, with a 20-second timeout; anything else waits for approval.
- The repo's skill is listed in the shell tool's `environment.skills`; Grok only sees its name and description until it reads the file. This is the Grok API shell tool, not Claude Code Agent Skills (anthropic-claude-code-extend) or OpenAI Codex skills (openai-codex).
- Every request shares one `prompt_cache_key`; once input passes 20,000 tokens `responses.compact()` is used. Reasoning effort is medium, because low effort skipped the skill's steps.
- The source states this is not a sandbox: Node's permission model does not restrict the network in Node 24, and approved commands run through the shell with your permissions. Run such an agent in a container or virtual machine for code you care about.
- Source: https://docs.grok.com/cookbook/examples/bug-report-to-fix (retrieved 2026-12-07)

## Related

- [Shell tool (SDK)](../references/sdk/shell-tool.md)
- [Function calling](../references/tools/function-calling.md)
- [Context compaction](../references/advanced/context-compaction.md)
