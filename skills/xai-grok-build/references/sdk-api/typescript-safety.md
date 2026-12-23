---
source: https://docs.grok.com/build/agents-window/sdk/typescript
---

# TypeScript SDK: Sandbox, Auto-review, Hooks and Artifacts

Controls for gating local agent tool calls (sandbox, auto-review, file-based hooks) and listing or downloading artifacts.

## Signature / Usage

### Sandbox options

```typescript
const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  local: {
    cwd: process.cwd(),
    sandboxOptions: { enabled: true },
  },
});
```

### Auto-review

```typescript
const agent = await Agent.create({
  apiKey: process.env.CURSOR_API_KEY!,
  model: { id: "composer-2.5" },
  local: {
    cwd: process.cwd(),
    autoReview: true,
  },
});
```

### Artifacts

```typescript
interface SDKArtifact {
  path: string;
  sizeBytes: number;
  updatedAt: string;
}
```

```typescript
const artifacts: SDKArtifact[] = await agent.listArtifacts();

for (const artifact of artifacts) {
  console.log(artifact.path, artifact.sizeBytes);
}

const buffer = await agent.downloadArtifact(artifacts[0].path);
```

## Notes

- Local agents run with `local.sandboxOptions.enabled: false` by default: the agent can read and write the working directory, execute shell commands, and reach the network without restriction. There is no human-in-the-loop approval flow in headless SDK runs.
- With the sandbox enabled, every shell tool call and shell-spawned process is constrained. Filesystem: writes are limited to the working directory (`local.cwd`), temp directories, and paths allowed in `sandbox.json`; reads are not restricted to the workspace. Shell: commands run inside a platform sandbox (`bubblewrap` on Linux, `seatbelt` on macOS, the bundled `@cursor/sdk-<os>-<arch>` helper); privileged operations are denied. Network: outbound network is denied by default; to allow hosts, put a `.cursor/sandbox.json` in the workspace listing them (the SDK also reads `~/.cursor/sandbox.json` if present).
- If sandboxing isn't supported on the host (older Linux without `bubblewrap`, missing helper binary), the SDK throws a `ConfigurationError` naming the missing dependency. Disable `sandboxOptions.enabled` or run in cloud mode to recover. Cloud runs always execute inside an isolated VM, so `sandboxOptions` doesn't apply.
- `local.autoReview: true` routes local tool calls through Auto-review, the same classifier the IDE uses to allow or block Shell, MCP, and Fetch calls. It needs the classifier enabled on the connected backend; otherwise runs fall back to the default behavior. A call the classifier blocks is denied rather than escalated, and the agent gets the block reason. Steer the classifier with `permissions.json` `autoRun` instructions or team dashboard Auto-review instructions. Local agents only. The classifier is best-effort convenience, not a security boundary; combine it with `sandboxOptions` or an allowlist for strict control.
- `local.settingSources` defaults to `[]`, so local `permissions.json` files are not loaded unless you opt in: `"project"` loads `autoRun` from `<cwd>/.cursor/permissions.json` and any `local.dirs`, `"user"` loads `~/.cursor/permissions.json`. Only enable `"project"` on trusted checkouts: it loads the whole project `.cursor/` layer, including `.cursor/mcp.json` (launches `stdio` commands on the host at startup, outside Auto-review) and `allow_instructions` that can loosen the review.
- With an API key and Auto-review allowed by the team, non-empty team dashboard Auto-review instructions replace local `autoRun` instructions, regardless of `settingSources`. If the team disables Auto-review, `local.autoReview: true` falls back to the first mode left enabled: Allowlist, then Run Everything, then Ask Every Time. If team settings can't be fetched, Auto-review stays on and only local `block_instructions` are sent (`allow_instructions` are stripped).
- Hooks are file-based only; there is no programmatic hook callback. Local: add `.cursor/hooks.json` to the repo passed as `local.cwd`, or `~/.cursor/hooks.json` for user-level hooks. Cloud: commit `.cursor/hooks.json` and its scripts to the repo passed in `cloud.repos`; SDK-created cloud agents load project hooks automatically, and on Enterprise plans also run team and enterprise-managed hooks. These Grok Build hooks are distinct from hooks in Claude Code (anthropic-claude-code-extend skill), OpenAI Codex (openai-codex skill) and OpenCode (opencode-usage skill).
- Artifact support is runtime-dependent: local SDK agents currently return no artifacts and throw for `downloadArtifact`.
- Source: https://docs.grok.com/build/agents-window/sdk/typescript (retrieved 2026-12-24)

## Related

- [Tools: restricting and custom](./typescript-tools.md)
- [MCP servers and subagents](./typescript-mcp-subagents.md)
- [Permissions reference](./reference-permissions.md)
- [Sandbox reference](./reference-sandbox.md)
