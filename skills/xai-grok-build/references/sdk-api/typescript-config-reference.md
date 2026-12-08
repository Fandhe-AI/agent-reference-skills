---
source: https://docs.grok.com/build/agents-window/sdk/typescript
---

# TypeScript SDK: Configuration Reference

Option tables and types for `AgentOptions`, `LocalAgentOptions`, `CloudAgentOptions`, `ModelSelection`, `SDKUserMessage`, `SDKImage`, `SettingSource` and `ListResult`.

## Signature / Usage

```typescript
interface ModelSelection {
  id: string;
  params?: ModelParameterValue[];
}

interface ModelParameterValue {
  id: string;
  value: string;
}
```

```typescript
interface SDKUserMessage {
  text: string;
  images?: SDKImage[];
}
```

```typescript
type SDKImage =
  | { url: string; dimension?: SDKImageDimension }
  | { data: string; mimeType: string; dimension?: SDKImageDimension };

interface SDKImageDimension {
  width: number;
  height: number;
}
```

```typescript
type SettingSource =
  | "project"
  | "user"
  | "team"
  | "mdm"
  | "plugins"
  | "all";
```

```typescript
interface ListResult<T> {
  items: T[];
  nextCursor?: string;
}
```

## Options / Props

### AgentOptions

| Property | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `model` | `ModelSelection` | Required before the first local `send()`; cloud falls back to the server-resolved default | Model to use. See `ModelSelection`. |
| `apiKey` | `string` | `CURSOR_API_KEY` env | User API key or service account key. Team Admin keys are not yet supported. |
| `name` | `string` | Auto-generated | Human-readable agent name returned as `name` in `Agent.list()` / `Agent.get()`. |
| `local` | `LocalAgentOptions` | | Local agent config. See `LocalAgentOptions`. |
| `cloud` | `CloudAgentOptions` | | Cloud agent config. |
| `mcpServers` | `Record<string, McpServerConfig>` | | Inline MCP server definitions. |
| `agents` | `Record<string, AgentDefinition>` | | Subagent definitions. |
| `tools` | `ToolName[]` | Default toolset | Restrict the toolset: only the listed built-in tools are offered to the model. `[]` means no built-in tools. Local agents only. |
| `disallowedTools` | `ToolName[]` | | Remove tools from the toolset; everything else stays available. Deny wins when combined with `tools`. Local agents only. |
| `systemPrompt` | `string` | Grok Build's built-in prompt | Replace the system prompt for the main agent loop. Must be non-empty. Local agents only, and not persisted across `Agent.resume()`. |
| `agentId` | `string` | Auto-generated | Durable agent ID. Pass to keep a stable ID across invocations. |
| `idempotencyKey` | `string` | Auto-generated for cloud | Optional client-generated idempotency key. |
| `mode` | `"agent" \| "plan"` | `"agent"` | Initial conversation mode for the agent's first run. See Conversation mode. |

### LocalAgentOptions

| Property | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `cwd` | `string` | | Primary working directory for the default shell and agent-store scoping. |
| `dirs` | `string[]` | | Additional workspace folders for multi-root setups. Merged with `cwd` (duplicates dropped) so rules, skills, and workspace context load from every path. |
| `settingSources` | `SettingSource[]` | | Ambient settings layers to load: `"project"`, `"user"`, `"team"`, `"mdm"`, `"plugins"`, or `"all"`. |
| `sandboxOptions` | `{ enabled: boolean }` | `{ enabled: false }` | Sandbox config. |
| `autoReview` | `boolean` | `false` | Route local tool calls through Auto-review. |
| `customTools` | `Record<string, SDKCustomTool>` | | Custom tools exposed as the `custom-user-tools` MCP server. |
| `store` | `LocalAgentStore` | SDK default store | Local agent store backing persistence. |
| `enableAgentRetries` | `boolean` | `true` | Enable transport and stall auto-retry for local agent runs. Set `false` to surface transport errors on the first failure. |

### CloudAgentOptions

| Property | Type | Default | Description |
| :--- | :--- | :--- | :--- |
| `env` | `{ type: "cloud"; name?: string } \| { type: "pool"; name?: string } \| { type: "machine"; name?: string }` | `{ type: "cloud" }` | Execution environment target. `cloud` uses Grok Build-hosted VMs; set `name` to use a saved Grok Build-hosted environment. `pool` and `machine` route to self-hosted workers you run. Omit `repos` and leave `env` at the default for a no-repo agent with an empty workspace. Named Grok Build-hosted environments and explicit `repos` are mutually exclusive. |
| `repos` | `Array<{ url: string; startingRef?: string; prUrl?: string }>` | | Repositories to clone into the VM. Pass one entry for a single-repo agent, or up to 20 for a multi-repo agent. Self-hosted targets take one entry unless `env.name` names an [any-repo pool](https://docs.grok.com/build/agents-window/cloud-agent/self-hosted/pool#any-repo-pools). Omit or pass `[]` for a no-repo agent. Mutually exclusive with a named `env.name` for Grok Build-hosted environments. Pass `prUrl` to attach the agent to an existing PR. |
| `workOnCurrentBranch` | `boolean` | `false` | Push commits to the existing branch instead of a new one. |
| `autoCreatePR` | `boolean` | `false` | Open a PR when the run finishes. |
| `openAsCursorGithubApp` | `boolean` | `true` for service-account keys, `false` for user keys | Open PRs as the Cursor GitHub App instead of the API key's owner. The resolved value is echoed on create, get, and list. |
| `skipReviewerRequest` | `boolean` | `false` | Skip requesting the calling user as a reviewer on the PR. |
| `envVars` | `Record<string, string>` | | Session-scoped environment variables for cloud agents. |
| `metadata` | `Record<string, string>` | | Caller-owned string tags persisted on the cloud agent. See Agent metadata. |

### SettingSource values

| Value | Source |
| :--- | :--- |
| `"project"` | `.cursor/` in the workspace |
| `"user"` | `~/.cursor/` |
| `"team"` | Team settings synced from the dashboard |
| `"mdm"` | MDM-managed enterprise settings |
| `"plugins"` | Plugin-provided settings |
| `"all"` | Shorthand for all of the above |

## Notes

- `LocalAgentOptions` is also exported as a standalone type for `Partial<LocalAgentOptions>`.
- `ModelSelection.id` is the model identifier (for example, `"composer-2.5"` or `"auto-smart"`). `params` carries per-model parameters such as reasoning effort or Router's `optimize_for`; use `Cursor.models.list()` to discover valid values.
- `SDKUserMessage` is the structured form of `agent.send()`'s message argument, for sending images alongside text. For `SDKImage` pass either a remote `url` or base64 `data` with a `mimeType`.
- `SettingSource` controls which on-disk settings layers a local agent loads. Cloud agents always load `project` / `team` / `plugins` and ignore this field.
- `ListResult` is returned by `Agent.list()` and `Agent.listRuns()`; `nextCursor` is absent when there are no more pages.
- Anchor links inside the option tables (for example `#modelselection`) are carried over from the official page and point to sections of other pages in this category.
- Source: https://docs.grok.com/build/agents-window/sdk/typescript (retrieved 2026-12-07)

## Related

- [Creating agents](./typescript-create-agent.md)
- MCP servers and subagents (https://docs.grok.com/build/agents-window/sdk/typescript; added to this skill in a later split PR)
- Tools: restricting and custom (https://docs.grok.com/build/agents-window/sdk/typescript; added to this skill in a later split PR)
- Sandbox, auto-review and hooks (https://docs.grok.com/build/agents-window/sdk/typescript; added to this skill in a later split PR)
- [Resuming and managing agents](./typescript-agent-management.md)
