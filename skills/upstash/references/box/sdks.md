# Develop with Box: TypeScript and Python SDKs

Create and control boxes from your own code. Both SDKs cover the same features: TypeScript uses camelCase names, Python snake_case.

## Signature / Usage

```bash npm
npm install @upstash/box
```

```bash pip
pip install upstash-box
```

```bash .env
UPSTASH_BOX_API_KEY=box_xxxxxxxxxxxxxxxxxxxxxxxx
```

```typescript box.ts
import { Agent, Box } from "@upstash/box"

const box = await Box.create({
  runtime: "node",
  agent: {
    harness: Agent.ClaudeCode,
    model: "anthropic/claude-opus-5-5",
    apiKey: process.env.ANTHROPIC_API_KEY,
  },
})
```

```python box.py
import os
from upstash_box import Agent, Box

box = Box.create(
    runtime="node",
    agent={
        "harness": Agent.CLAUDE_CODE,
        "model": "anthropic/claude-opus-5-5",
        "api_key": os.environ["ANTHROPIC_API_KEY"],
    },
)
```

Use an existing box by ID:

```typescript box.ts
const box = await Box.get("<box-id>")
```

```python box.py
box = Box.get("<box-id>")
```

### Commands, code, and files

```typescript box.ts
const version = await box.exec.command("node --version")
console.log(version.result) // v25.9.0

const run = await box.exec.code({
  lang: "js",
  code: "console.log(6 * 7)",
})
console.log(run.result) // 42
```

```python box.py
version = box.exec.command("node --version")
print(version.result)  # v25.9.0

run = box.exec.code(lang="js", code="console.log(6 * 7)")
print(run.result)  # 42
```

```typescript box.ts
await box.files.write({
  path: "config.json",
  content: JSON.stringify({ maxFiles: 10 }, null, 2),
})

const content = await box.files.read("config.json")
const files = await box.files.list()
console.log(files.map((file) => file.name))
```

```python box.py
import json

box.files.write(path="config.json", content=json.dumps({"maxFiles": 10}, indent=2))

content = box.files.read("config.json")
files = box.files.list()
print([file.name for file in files])
```

### Typed agent output

```typescript box.ts
import { z } from "zod/v3"

const run = await box.agent.run({
  prompt: "Give me 5 random city names",
  responseSchema: z.object({
    cities: z.array(z.string()),
  }),
})

console.log(run.result) // { cities: ["Lisbon", "Kyoto", ...] }
```

```python box.py
from pydantic import BaseModel

class Cities(BaseModel):
    cities: list[str]

run = box.agent.run(
    prompt="Give me 5 random city names",
    response_schema=Cities,
)

print(run.result)  # cities=['Lisbon', 'Kyoto', ...]
```

### Track tool use and cost

`onToolUse` is called for every tool the agent uses; `run.cost` has the tokens and the price of the run.

```typescript box.ts
const run = await box.agent.run({
  prompt: "Create a Markdown to HTML converter with tests",
  onToolUse: (tool) => {
    console.log(tool.name, JSON.stringify(tool.input).slice(0, 100))
  },
})

const { inputTokens, outputTokens, totalUsd } = run.cost
console.log(`Tokens: ${inputTokens + outputTokens}, cost: $${totalUsd.toFixed(4)}`)
```

```python box.py
import json

def on_tool_use(tool):
    print(tool["name"], json.dumps(tool["input"])[:100])

run = box.agent.run(
    prompt="Create a Markdown to HTML converter with tests",
    on_tool_use=on_tool_use,
)

cost = run.cost
print(f"Tokens: {cost.input_tokens + cost.output_tokens}, cost: ${cost.total_usd:.4f}")
```

### Streaming and git

```typescript box.ts
const stream = await box.agent.stream({
  prompt: "Write a function that finds duplicate files by content hash",
})

for await (const part of stream) {
  if (part.type === "text-delta") process.stdout.write(part.text)
}
```

```python box.py
for part in box.agent.stream(
    prompt="Write a function that finds duplicate files by content hash",
):
    if part.type == "text-delta":
        print(part.text, end="")
```

```typescript box.ts
await box.git.clone({ repo: "https://github.com/owner/repo" })
await box.cd("repo")

await box.agent.run({
  prompt: "Fix the bug where users can't reset their password",
})

await box.git.commit({ message: "fix: password reset flow" })
await box.git.push({ branch: "fix/password-reset" })

const pr = await box.git.createPR({
  title: "Fix password reset flow",
  base: "main",
})
console.log(pr.url)
```

```python box.py
box.git.clone(repo="https://github.com/owner/repo")
box.cd("repo")

box.agent.run(
    prompt="Fix the bug where users can't reset their password",
)

box.git.commit(message="fix: password reset flow")
box.git.push(branch="fix/password-reset")

pr = box.git.create_pr(
    title="Fix password reset flow",
    base="main",
)
print(pr.url)
```

### Snapshot, then clean up

```typescript box.ts
const snapshot = await box.snapshot({ name: "checkpoint" })

// 👇 later: a new box with the same files
const restored = await Box.fromSnapshot(snapshot.id)

// 👇 delete the restored box and the snapshot when you are done
await restored.delete()
await box.deleteSnapshot(snapshot.id)
```

```python box.py
snapshot = box.snapshot(name="checkpoint")

# 👇 later: a new box with the same files
restored = Box.from_snapshot(snapshot.id)

# 👇 delete the restored box and the snapshot when you are done
restored.delete()
box.delete_snapshot(snapshot.id)
```

```typescript box.ts
await box.delete()
```

```python box.py
box.delete()
```

## Options / Props

| Operation | TypeScript | Python |
| --- | --- | --- |
| Create / fetch | `Box.create()` / `Box.get(id)` | `Box.create()` / `Box.get(id)` |
| Run command / code | `box.exec.command` / `box.exec.code` | `box.exec.command` / `box.exec.code` |
| Agent run / stream | `box.agent.run` / `box.agent.stream` | `box.agent.run` / `box.agent.stream` |
| Structured output | `responseSchema` (Zod) | `response_schema` (Pydantic) |
| Tool callback | `onToolUse` | `on_tool_use` |
| Restore / delete snapshot | `Box.fromSnapshot` / `box.deleteSnapshot` | `Box.from_snapshot` / `box.delete_snapshot` |

## Notes

- The SDKs read the API key from `UPSTASH_BOX_API_KEY` (console: **Box > Settings > Box API Keys**)
- A box without a harness runs commands and code and has files, git, and snapshots; add `agent` with a harness, model, and provider key to run an agent
- Typed agent output needs the schema library: `npm install zod` (TypeScript) or `pip install pydantic` (Python)
- Import Zod from `zod/v3`: the SDK's types do not accept Zod 4 schemas yet
- `run.cost` carries token counts and the price of a run
- Pushing and opening a pull request need a GitHub token on the box
- A paused box is still billed for its disk: delete boxes (and snapshots) you no longer need
- Source: https://upstash.com/docs/box/overall/sdks (fetched 2026-12-24 from upstash/docs `1edb649b`)

## Related

- [Quickstart](./quickstart.md)
- [Agent](./agent.md)
- [Git](./git.md)
- [Snapshots](./snapshots.md)
