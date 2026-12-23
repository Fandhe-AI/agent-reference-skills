<!-- source: https://platform.claude.com/docs/en/managed-agents/async-tools-tutorial / last verified: 2026-12-10 (model IDs updated 2026-12-23) -->

# Build a client for async tools

Tutorial that builds one complete client for a session with async tools: it runs a slow custom tool (`deploy`) in the background, messages the agent while the tool runs, and detects when the turn is over. About 10 minutes. Beta header: `managed-agents-2026-04-01`.

## Signature / Usage

Prerequisites: the latest SDK, a credential the SDK can find (such as your CLI sign-in), and an agent environment.

### Create the agent

Create an agent with one custom tool, `deploy`. Async tools need no change to a tool's definition. The cURL request sends the access token from your CLI sign-in; a workload such as a CI job uses a Workload Identity Federation token instead, and a Developer API key can be sent in place of the token.

```bash
curl -fsSL https://api.anthropic.com/v1/agents \
  -H "Authorization: Bearer $(ant auth print-credentials --access-token)" \
  -H "anthropic-version: 2026-10-21" \
  -H "anthropic-beta: managed-agents-2026-04-01" \
  -H "content-type: application/json" \
  -d '{
    "name": "Release Agent",
    "model": "claude-opus-5-6",
    "tools": [
      {
        "type": "custom",
        "name": "deploy",
        "description": "Deploy a Git branch to staging",
        "input_schema": {
          "type": "object",
          "properties": {
            "branch": {"type": "string", "description": "Branch name"}
          },
          "required": ["branch"]
        }
      }
    ]
  }'
```

```bash
ant apply agent.md
```

`agent.md`:

```markdown
---
name: Release Agent
model: claude-opus-5-6
tools:
  - type: custom
    name: deploy
    description: Deploy a Git branch to staging
    input_schema:
      type: object
      properties:
        branch:
          type: string
          description: Branch name
      required:
        - branch
---
```

The agent's ID is in `claude-lock.json`.

```python
from anthropic import Anthropic

client = Anthropic()

agent = client.beta.agents.create(
    name="Release Agent",
    model="claude-opus-5-6",
    tools=[
        {
            "type": "custom",
            "name": "deploy",
            "description": "Deploy a Git branch to staging",
            "input_schema": {
                "type": "object",
                "properties": {
                    "branch": {"type": "string", "description": "Branch name"},
                },
                "required": ["branch"],
            },
        },
    ],
)
print(agent.id)
```

```typescript
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

const agent = await client.beta.agents.create({
  name: "Release Agent",
  model: "claude-opus-5-6",
  tools: [
    {
      type: "custom",
      name: "deploy",
      description: "Deploy a Git branch to staging",
      input_schema: {
        type: "object",
        properties: { branch: { type: "string", description: "Branch name" } },
        required: ["branch"]
      }
    }
  ]
});
console.log(agent.id);
```

Keep the agent's ID, which starts with `agent_`.

### Create the session

Create a session for that agent with `async_tools` set to `{"type": "enabled"}` (see [Run a session with async tools](./async-tools-run.md)). Keep the session's ID, which starts with `sesn_`. A 400 error on create is explained in [Errors in sessions with async tools](./async-tools-errors.md).

### Set up the program

This step and the next two each add one part of a single program. Put the parts for your language in order in one new file. The program prints nothing until you add the last part.

The first part creates the client and defines a stand-in for your deployment code, which sleeps for 2 seconds. Replace `sesn_...` with your session's ID:

```python
import threading
import time

from anthropic import Anthropic

client = Anthropic()

session_id = "sesn_..."


def run_deploy(tool_input: dict[str, object]) -> str:
    time.sleep(2)
    if "branch" not in tool_input:
        raise ValueError("branch is required")
    return "Deployed to staging."
```

```typescript
import Anthropic from "@anthropic-ai/sdk";

const client = new Anthropic();

const sessionId = "sesn_...";

async function runDeploy(input: Record<string, unknown>): Promise<string> {
  await new Promise((resolve) => setTimeout(resolve, 2000));
  if (!("branch" in input)) {
    throw new Error("branch is required");
  }
  return "Deployed to staging.";
}
```

### Run the tool and send its result

Next, add the code that sends a message and the code that runs the tool. If the deploy fails, the program sends an error result, because a call stays open until it has a result:

```python
def send_message(text: str) -> None:
    client.beta.sessions.events.send(
        session_id,
        events=[{"type": "user.message", "content": [{"type": "text", "text": text}]}],
    )


def deploy(call_id: str, tool_input: dict[str, object]) -> None:
    try:
        text, is_error = run_deploy(tool_input), False  # Your own code
    except Exception as error:
        text, is_error = f"Deploy failed: {error}", True
    client.beta.sessions.events.send(
        session_id,
        events=[
            {
                "type": "user.custom_tool_result",
                "custom_tool_use_id": call_id,
                "content": [{"type": "text", "text": text}],
                "is_error": is_error,
            },
        ],
    )
```

```typescript
async function sendMessage(text: string): Promise<void> {
  await client.beta.sessions.events.send(sessionId, {
    events: [{ type: "user.message", content: [{ type: "text", text }] }]
  });
}

async function deploy(callId: string, input: Record<string, unknown>): Promise<void> {
  let text: string;
  let isError = false;
  try {
    text = await runDeploy(input); // Your own code
  } catch (error) {
    text = `Deploy failed: ${error instanceof Error ? error.message : error}`;
    isError = true;
  }
  await client.beta.sessions.events.send(sessionId, {
    events: [
      {
        type: "user.custom_tool_result",
        custom_tool_use_id: callId,
        content: [{ type: "text", text }],
        is_error: isError
      }
    ]
  });
}
```

### Read the event stream

The last part opens the event stream and asks for a deploy. When the call's event arrives, the program starts `deploy` in the background and asks for the release note. It keeps reading at `requires_action`, because the turn isn't over while a call waits on you.

The program doesn't check each call's permission outcome, so use it only with tools on `always_allow`. That's the default for a custom tool that you create through the API.

```python
# Open the stream first, then send the user message
with client.beta.sessions.events.stream(session_id) as stream:
    send_message("Deploy main to staging.")
    for event in stream:
        match event.type:
            case "agent.custom_tool_use" if event.name == "deploy":
                # Run the tool in the background
                threading.Thread(target=deploy, args=(event.id, event.input)).start()
                send_message("While that runs, draft the release note.")
            case "agent.message":
                for block in event.content:
                    if block.type == "text":
                        print(block.text)
            case "session.status_idle":
                # At requires_action, a call waits on you, so keep reading
                if event.stop_reason.type != "requires_action":
                    print(f"Session idle: {event.stop_reason.type}")
                    break
            case "session.status_terminated":
                break
```

```typescript
// Open the stream first, then send the user message
const stream = await client.beta.sessions.events.stream(sessionId);
await sendMessage("Deploy main to staging.");

events: for await (const event of stream) {
  switch (event.type) {
    case "agent.custom_tool_use":
      if (event.name === "deploy") {
        // Run the tool in the background
        deploy(event.id, event.input).catch(console.error);
        await sendMessage("While that runs, draft the release note.");
      }
      break;
    case "agent.message":
      for (const block of event.content) {
        if (block.type === "text") {
          console.log(block.text);
        }
      }
      break;
    case "session.status_idle":
      // At requires_action, a call waits on you, so keep reading
      if (event.stop_reason.type !== "requires_action") {
        console.log(`Session idle: ${event.stop_reason.type}`);
        break events;
      }
      break;
    case "session.status_terminated":
      break events;
  }
}
```

### Run the program

Run the program. It prints the agent's messages, which usually hold the draft and the outcome of the deploy. Their wording and order differ from run to run. The last line shows that the turn is over:

```text Output wrap
Session idle: end_turn
```

The stand-in can finish before the agent writes the draft. To give the draft time to arrive first, make the stand-in sleep for 60 seconds, and run the program again with a new session. If the last line names another stop reason, see "How a thread goes idle after a stop" in [Script and thread rules for async tools](./async-tools-rules.md).

## What you built

A client that starts a tool when its call's event arrives, messages the agent in the meantime, and sends the result when it's ready. The program assumes one `deploy` call, no budget, and no other call that waits on you. To use it in your own application, replace the stand-in with your own code and handle failures such as a stream that ends early (see [Run a session with async tools](./async-tools-run.md)).

## Notes

- The official tutorial also shows C#, Go, Java, PHP, and Ruby versions of every step (PHP runs each call in its own process because it has no built-in threads); they are omitted here. The cURL and CLI variants of the later steps are marked "needs more logic than a single shell command; use the SDK".
- The agent example uses model `claude-opus-5-6`; the agent's `deploy` tool is a custom tool, so your code (not Anthropic's servers) executes it.
- Distinct from the Messages API async tools (`anthropic-api-tools-mcp` skill), which apply when you run your own tool loop.
- Beta header: `managed-agents-2026-04-01`.
- Source: https://platform.claude.com/docs/en/managed-agents/async-tools-tutorial.md (fetched 2026-12-10)

## Related

- [Async tools in Claude Managed Agents](./async-tools.md)
- [Run a session with async tools](./async-tools-run.md)
- [Use async tools safely](./async-tools-safety.md)
- [Manage a session with async tools](./async-tools-manage.md)
