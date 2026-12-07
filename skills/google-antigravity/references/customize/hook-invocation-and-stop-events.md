---
source: https://antigravity.google/docs/hooks
---

# Hook events: PreInvocation, PostInvocation, Stop

Input and output contracts for hooks that run around each model invocation and when the execution loop terminates.

## Signature / Usage

`PreInvocation` input (stdin):

```json
{
  "invocationNum": 3,
  "initialNumSteps": 10,
  "hookEventName": "PreInvocation",
  "cwd": "/workspace/project",
  "conversationId": "ec33ebf9-0cba-4100-8142-c61503f6c587",
  "workspacePaths": ["/workspace/project"],
  "transcriptPath": "~/.gemini/antigravity/brain/ec33ebf9-0cba-4100-8142-c61503f6c587/.system_generated/logs/transcript.jsonl",
  "artifactDirectoryPath": "~/.gemini/antigravity/brain/ec33ebf9-0cba-4100-8142-c61503f6c587",
  "modelName": "gemini-3.6-flash-medium",
  "lastUserInput": "Fix the failing unit test"
}
```

`PreInvocation` output (stdout), injecting a reminder for the agent:

```json
{
  "injectSteps": [
    {
      "systemMessage": {
        "systemMessage": "Remember to lint"
      }
    }
  ]
}
```

`PreInvocation` output (stdout), blocking a prompt before calling the model:

```json
{
  "injectSteps": [
    {
      "errorMessage": {
        "userMessage": "Prompt blocked by policy."
      }
    }
  ],
  "terminationBehavior": "terminate"
}
```

`PostInvocation` output (stdout):

```json
{
  "injectSteps": [],
  "terminationBehavior": ""
}
```

`Stop` input (stdin):

```json
{
  "executionNum": 0,
  "terminationReason": "NO_TOOL_CALL",
  "error": "",
  "fullyIdle": true,
  "continuationActive": false,
  "hookEventName": "Stop",
  "cwd": "/workspace/project",
  "conversationId": "ec33ebf9-0cba-4100-8142-c61503f6c587",
  "workspacePaths": ["/workspace/project"],
  "transcriptPath": "~/.gemini/antigravity/brain/ec33ebf9-0cba-4100-8142-c61503f6c587/.system_generated/logs/transcript.jsonl",
  "artifactDirectoryPath": "~/.gemini/antigravity/brain/ec33ebf9-0cba-4100-8142-c61503f6c587",
  "modelName": "gemini-3.6-flash-medium"
}
```

`Stop` output (stdout):

```json
{
  "decision": "continue",
  "reason": "Not done yet"
}
```

## Options / Props

`PreInvocation` input fields (in addition to the common fields):

| Field | Type | Description |
| --- | --- | --- |
| `invocationNum` | integer | The 0-indexed sequence number of the current model invocation (the first invocation is 0). |
| `initialNumSteps` | integer | The number of steps currently in the trajectory. |

`PreInvocation` output fields (stdout):

| Field | Type | Description |
| --- | --- | --- |
| `injectSteps` | array of objects | **Optional.** List of steps to inject into the conversation trajectory before the model is called. |
| `terminationBehavior` | string | **Optional.** Controls the execution flow before calling the model: `"terminate"` stops execution immediately before calling the model (pair with an injected `errorMessage` to display a block message); `""` (or omitted) proceeds to the model call (default). |

Each object in `injectSteps` can have one of the following fields:

| Field | Type | Description |
| --- | --- | --- |
| `systemMessage` | object | An out-of-band system instruction for the agent. The value is an object with its own `systemMessage` string and optional `metadata` (for example, `{"systemMessage": {"systemMessage": "Remember to lint", "metadata": {"source": "policy"}}}`). |
| `userMessage` | string | A message from you. |
| `ephemeralMessage` | string | **Deprecated.** Use `systemMessage` instead. |
| `errorMessage` | object | Displays an error message without sending it to the model (for example, `{"userMessage": "Prompt blocked by policy."}`). Marks the turn as errored with a non-zero exit code in non-interactive `-p` mode, and does not stop execution on its own unless paired with `"terminationBehavior": "terminate"`. |

`PostInvocation` input fields: same as `PreInvocation` (`invocationNum`, `initialNumSteps`, and the common fields, with `"hookEventName": "PostInvocation"`).

`PostInvocation` output fields (stdout):

| Field | Type | Description |
| --- | --- | --- |
| `injectSteps` | array of objects | **Optional.** List of steps to inject after the invocation completes (same schema as `PreInvocation` inject steps). |
| `terminationBehavior` | string | **Optional.** Controls the execution flow after injection: `"force_continue"` forces the loop to continue; `"terminate"` forces the loop to terminate; `""` (or omitted) is the default behavior. |

`Stop` input fields (in addition to the common fields):

| Field | Type | Description |
| --- | --- | --- |
| `executionNum` | integer | The sequence number of the execution attempt. |
| `terminationReason` | string | Why the execution loop stopped: `"NO_TOOL_CALL"`, `"MAX_INVOCATIONS"`, `"MAX_FORCED_INVOCATIONS"`, `"MAX_TOKEN_BUDGET_EXCEEDED"`, `"ERROR"`, `"USER_CANCELED"`, `"TERMINAL_STEP_TYPE"`, `"TERMINAL_CUSTOM_HOOK"`, or `"INJECTED_RESPONSE"`. |
| `error` | string | Optional. The error message if termination was caused by a system error. |
| `fullyIdle` | boolean | **Required.** `true` if the agent is completely finished and all background commands or asynchronous tasks have completed. `false` if active background tasks are still running. |
| `continuationActive` | boolean | `true` when this turn is already a continuation triggered by an earlier `Stop` hook (`executionNum > 0`). Check this field before returning `{"decision": "continue"}` to avoid infinite loops. |

`Stop` output fields (stdout):

| Field | Type | Description |
| --- | --- | --- |
| `decision` | string | **Required.** Set to `"continue"` to prevent the agent from stopping and re-enter the execution loop. Any other value allows the stop. |
| `reason` | string | **Optional.** If `decision` is `"continue"`, this message is injected as a system message into the conversation. |

## Notes

- Injected steps stay in the conversation: injected `systemMessage` and `userMessage` steps remain in the conversation history for later turns. If your hook runs on every `PreInvocation`, inject a message only when its content changes, instead of repeating the same text each turn; repeated injections fill the context window faster.
- `PreInvocation` fires before the model is called; `PostInvocation` fires immediately after each model invocation completes; `Stop` fires when the execution loop terminates.
- Source: https://antigravity.google/docs/hooks (retrieved 2026-12-07)

## Related

- [hooks.md](./hooks.md)
- [hook-input-output.md](./hook-input-output.md)
