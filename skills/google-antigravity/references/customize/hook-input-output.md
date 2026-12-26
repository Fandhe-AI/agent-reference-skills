---
source: https://antigravity.google/docs/hooks
---

# Hook input/output contract: SessionStart, PreToolUse, PostToolUse

Hooks receive JSON on stdin and return JSON on stdout (camelCase fields). Covers the common input fields and the `SessionStart`, `PreToolUse`, and `PostToolUse` events.

## Signature / Usage

`PreToolUse` input (stdin):

```json
{
  "toolCall": {
    "id": "toolu_01",
    "name": "run_command",
    "args": {
      "CommandLine": "npm test",
      "WaitMsBeforeAsync": 5000
    }
  },
  "stepIdx": 19,
  "hookEventName": "PreToolUse",
  "cwd": "/workspace/project",
  "conversationId": "ec33ebf9-0cba-4100-8142-c61503f6c587",
  "workspacePaths": ["/workspace/project"],
  "transcriptPath": "~/.gemini/antigravity/brain/ec33ebf9-0cba-4100-8142-c61503f6c587/.system_generated/logs/transcript.jsonl",
  "artifactDirectoryPath": "~/.gemini/antigravity/brain/ec33ebf9-0cba-4100-8142-c61503f6c587",
  "modelName": "gemini-3.6-flash-medium"
}
```

`PreToolUse` output (stdout):

```json
{
  "decision": "ask",
  "reason": "Requires confirmation for test execution.",
  "permissionOverrides": ["command(npm test)"]
}
```

`SessionStart` input (stdin):

```json
{
  "hookEventName": "SessionStart",
  "cwd": "/workspace/project",
  "conversationId": "ec33ebf9-0cba-4100-8142-c61503f6c587",
  "workspacePaths": ["/workspace/project"],
  "transcriptPath": "~/.gemini/antigravity/brain/ec33ebf9-0cba-4100-8142-c61503f6c587/.system_generated/logs/transcript.jsonl",
  "artifactDirectoryPath": "~/.gemini/antigravity/brain/ec33ebf9-0cba-4100-8142-c61503f6c587",
  "modelName": "gemini-3.6-flash-medium"
}
```

`SessionStart` output (stdout):

```json
{
  "injectSteps": [
    {
      "systemMessage": {
        "systemMessage": "Environment initialized for workspace /workspace/project"
      }
    }
  ]
}
```

`PostToolUse` input (stdin):

```json
{
  "toolCall": {
    "id": "toolu_01",
    "name": "run_command",
    "args": {
      "CommandLine": "printenv API_TOKEN",
      "WaitMsBeforeAsync": 5000
    }
  },
  "stepIdx": 5,
  "result": "Command exited with code 0.\n\nCommand output:\nexample-token-123\n",
  "error": "",
  "hookEventName": "PostToolUse",
  "cwd": "/workspace/project",
  "conversationId": "ec33ebf9-0cba-4100-8142-c61503f6c587",
  "rootConversationId": "ec33ebf9-0cba-4100-8142-c61503f6c587",
  "workspacePaths": ["/workspace/project"],
  "transcriptPath": "~/.gemini/antigravity/brain/ec33ebf9-0cba-4100-8142-c61503f6c587/.system_generated/logs/transcript.jsonl",
  "artifactDirectoryPath": "~/.gemini/antigravity/brain/ec33ebf9-0cba-4100-8142-c61503f6c587",
  "modelName": "gemini-3.6-flash-medium"
}
```

`PostToolUse` output (stdout): `{}` to keep the output as is, or replace it:

```json
{
  "overwriteResult": "[API token redacted by hook]"
}
```

## Options / Props

Common input fields (all hooks, on `stdin`):

| Field | Type | Description |
| --- | --- | --- |
| `conversationId` | string | The unique UUID of the active agent conversation. |
| `workspacePaths` | array of strings | Absolute directory paths representing your mounted workspaces. |
| `transcriptPath` | string | The absolute path to the persistent `transcript.jsonl` conversation logs. This file lives in `<app_data_dir>/brain/<conversationId>/.system_generated/logs/transcript.jsonl` where `<app_data_dir>` is `~/.gemini/antigravity` for the Antigravity App, `~/.gemini/antigravity-cli` for Antigravity CLI, and `~/.gemini/antigravity-ide` for Antigravity IDE. |
| `artifactDirectoryPath` | string | The absolute path to the directory containing all conversation artifacts and screenshots. |
| `modelName` | string | The name or identifier of the model handling the invocation (for example, `gemini-3.6-flash-medium`). |
| `lastUserInput` | string | The most recent user prompt in the conversation. |
| `hookEventName` | string | The hook event being run, as written in `hooks.json` (for example, `"PreToolUse"`). |
| `cwd` | string | The agent's default working directory for commands (not the hook process's working directory). Empty when the conversation has no workspace. |
| `rootConversationId` | string | The ID of the top-level conversation that a subagent belongs to. Equal to `conversationId` in a top-level conversation. App `v2.38.0+`, CLI `v1.5.22+`. |

`SessionStart` output fields (stdout):

| Field | Type | Description |
| --- | --- | --- |
| `injectSteps` | array of objects | **Optional.** List of steps to inject into the conversation trajectory at the start of the session (same schema as `PreInvocation` inject steps). |

`PreToolUse` input fields (in addition to the common fields):

| Field | Type | Description |
| --- | --- | --- |
| `toolCall` | object | Details of the proposed tool call. |
| `toolCall.id` | string | The tool call ID, matching the `id` sent to `PostToolUse` for the same call. |
| `toolCall.name` | string | The name of the tool being executed (for example, `run_command`). |
| `toolCall.args` | object | Arguments passed to the tool call. |
| `stepIdx` | integer | The 0-based index of the current step in the trajectory. |

`PreToolUse` output fields (stdout):

| Field | Type | Description |
| --- | --- | --- |
| `decision` | string | **Optional.** Defaults to `"allow"` when omitted. Controls how the tool call is gated: `"allow"` allows the tool call to proceed, delegating to remaining hooks and normal permission checks; `"auto_approve"` automatically approves the tool call when the default policy would otherwise prompt, while honoring explicit user-configured rules; `"deny"` hard blocks execution immediately; `"ask"` prompts you for approval, but respects "Always Allow" settings; `"force_ask"` always prompts you for approval, ignoring cached permissions; `"deny_unless_prior_grant"` denies execution unless the resource was previously approved in a prior grant. |
| `reason` | string | **Optional.** The explanation shown to the agent or to you for the decision. |
| `overwrite` | object | **Optional.** Replacement arguments merged (shallow top-level merge) into `toolCall.args` before execution. When arguments are modified, a notice naming the changed keys is prepended to the tool result. |
| `permissionOverrides` | array of strings | **Optional.** A list of resource strings (for example, `["read_file(/path)", "command(args)"]`) to override default tool permissions. |

`PostToolUse` input fields (in addition to the common fields):

| Field | Type | Description |
| --- | --- | --- |
| `toolCall` | object | Details of the executed tool call (`id`, `name`, and `args`). |
| `stepIdx` | integer | The 0-based index of the completed step. |
| `result` | string | The text output of the tool call, or empty for tools that return no text. If an earlier `PostToolUse` hook replaced the output, this is the replaced text. App `v2.38.0+`, CLI `v1.5.22+`. |
| `error` | string | Optional. The detailed runtime error message if the tool call failed. Empty if successful. |

`PostToolUse` output fields (stdout):

| Field | Type | Description |
| --- | --- | --- |
| `overwriteResult` | string | **Optional.** Replaces the tool output before the agent sees it, for example to redact a secret. Set it to `""` to remove the output entirely. If several `PostToolUse` hooks match the same tool call, each one receives the current output and the last hook that sets this field wins. App `v2.38.0+`, CLI `v1.5.21+`. |

## Notes

- `SessionStart` fires once when a new conversation session starts, before the first model invocation. `PreToolUse` fires before a tool is executed. `PostToolUse` fires after a tool completes; return an empty JSON object `{}` to leave the tool output unchanged.
- Hook definitions are documented in hooks.md; the `PreToolUse` / `PostToolUse` matcher and tool list is in hook-matchers-and-tools.md.
- Source: https://antigravity.google/docs/hooks (retrieved 2026-12-26)

## Related

- [hooks.md](./hooks.md)
- [hook-invocation-and-stop-events.md](./hook-invocation-and-stop-events.md)
- [hook-matchers-and-tools.md](./hook-matchers-and-tools.md)
