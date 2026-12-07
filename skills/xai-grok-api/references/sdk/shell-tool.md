---
source: https://docs.grok.com/developers/sdk/typescript/tools
---

# Shell tool

With the `shell` tool, the model generates shell commands and your application executes them.

## Signature / Usage

```typescript
import { execFile } from 'node:child_process';
import { Grok } from '@grok/sdk';

const client = new Grok();
const allowedPrograms = new Set(['df', 'du']);

const stream = await client.responses.create({
  model: 'grok-4.7',
  input: 'How much free disk space does this machine have?',
  tools: [{ type: 'shell', environment: { type: 'local' } }],
  stream: true,
});

await stream
  .on('client_tool_call', call => {
    if (call.type === 'shell_call') {
      for (const command of call.action.commands) {
        const [program, ...args] = command.trim().split(/\s+/);
        if (!program || !allowedPrograms.has(program)) {
          console.warn(`Skipped command: ${command}`);
          continue;
        }
        execFile(program, args, (_error, stdout, stderr) => console.log(stdout || stderr));
      }
    }
  })
  .done();
```

```typescript
const shell: Tool = {
  type: 'shell',
  environment: {
    type: 'local',
    skills: [
      {
        name: 'release-notes',
        description: "Write release notes from this repo's git log in our house style.",
        path: './skills/release-notes',
      },
    ],
  },
};
```

```typescript
{ type: 'shell_call_output', call_id: call.call_id, output: [{ stdout, stderr, outcome: { type: 'exit', exit_code: 0 } }] }
```

## Notes

- Each call arrives via the `'client_tool_call'` listener as a `shell_call` with commands in `action.commands`. Because the model writes these commands, run them in a sandbox or container, or validate every command before execution.
- To feed command results back, include a `shell_call_output` item (last snippet) in the next request.
- A skill attached in the tool's `environment` is a directory containing a `SKILL.md` file of instructions; the model reads it through your shell tool when relevant. If your runner restricts allowed commands, permit reading the skill directory. These are xAI SDK skills, distinct from Claude Code Agent Skills (anthropic-claude-code-extend), OpenAI Codex skills (openai-codex), and OpenCode skills (opencode-usage).
- Source: https://docs.grok.com/developers/sdk/typescript/tools (retrieved 2026-12-07)

## Related

- [Function calling](./function-calling.md)
- [Built-in tools](./built-in-tools.md)
