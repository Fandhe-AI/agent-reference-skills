---
source: https://geminicli.com/docs/reference/configuration
---

# experimental

Settings under the top-level `experimental` category of `settings.json`: Gemma, voice mode, ADK agent sessions, subagents, worktrees, extension management, Gemma model router, memory and profiles.

## Signature / Usage

Snippet taken from https://geminicli.com/docs/cli/auto-memory (the "How to enable Auto Memory" step that sets `experimental.autoMemory`; Auto Memory is off by default and the flag requires a restart).

```json
{
  "experimental": {
    "autoMemory": true
  }
}
```

## Options / Props

| Name | Type | Default | Description |
| --- | --- | --- | --- |
| `experimental.gemma` | boolean | `true` | Enable access to Gemma 4 models via Gemini API. Requires restart: Yes |
| `experimental.voiceMode` | boolean | `false` | Enable experimental voice dictation and commands (/voice, /voice model). |
| `experimental.voice.activationMode` | enum | `"push-to-talk"` | How to trigger voice recording with the Space key. Values: `"push-to-talk"`, `"toggle"` |
| `experimental.voice.backend` | enum | `"gemini-live"` | The backend to use for voice transcription. Note: When using the Gemini Live backend, voice recordings are sent to Google Cloud for transcription. Values: `"gemini-live"`, `"whisper"` |
| `experimental.voice.whisperModel` | enum | `"ggml-base.en.bin"` | The Whisper model to use for local transcription. Values: `"ggml-tiny.en.bin"`, `"ggml-base.en.bin"`, `"ggml-large-v3-turbo-q5_0.bin"`, `"ggml-large-v3-turbo-q8_0.bin"` |
| `experimental.voice.stopGracePeriodMs` | number | `4000` | How long to wait for final transcription after stopping recording. |
| `experimental.adk.agentSessionNoninteractiveEnabled` | boolean | `false` | Enable non-interactive agent sessions. Requires restart: Yes |
| `experimental.adk.agentSessionInteractiveEnabled` | boolean | `false` | Enable the agent session implementation for the interactive CLI. Requires restart: Yes |
| `experimental.adk.agentSessionSubagentEnabled` | boolean | `false` | Route subagent invocations through the AgentSession protocol instead of legacy executors. Requires restart: Yes |
| `experimental.enableAgents` | boolean | `true` | Enable local and remote subagents. Requires restart: Yes |
| `experimental.worktrees` | boolean | `false` | Enable automated Git worktree management for parallel work. Requires restart: Yes |
| `experimental.extensionManagement` | boolean | `true` | Enable extension management features. Requires restart: Yes |
| `experimental.extensionConfig` | boolean | `true` | Enable requesting and fetching of extension settings. Requires restart: Yes |
| `experimental.extensionRegistry` | boolean | `false` | Enable extension registry explore UI. Requires restart: Yes |
| `experimental.extensionRegistryURI` | string | `"https://geminicli.com/extensions.json"` | The URI (web URL or local file path) of the extension registry. Requires restart: Yes |
| `experimental.extensionReloading` | boolean | `false` | Enables extension loading/unloading within the CLI session. Requires restart: Yes |
| `experimental.useOSC52Paste` | boolean | `false` | Use OSC 52 for pasting. This may be more robust than the default system when using remote terminal sessions (if your terminal is configured to allow it). |
| `experimental.useOSC52Copy` | boolean | `false` | Use OSC 52 for copying. This may be more robust than the default system when using remote terminal sessions (if your terminal is configured to allow it). |
| `experimental.taskTracker` | boolean | `false` | Enable task tracker tools. Requires restart: Yes |
| `experimental.modelSteering` | boolean | `false` | Enable model steering (user hints) to guide the model during tool execution. |
| `experimental.directWebFetch` | boolean | `false` | Enable web fetch behavior that bypasses LLM summarization. Requires restart: Yes |
| `experimental.dynamicModelConfiguration` | boolean | `false` | Enable dynamic model configuration (definitions, resolutions, and chains) via settings. Requires restart: Yes |
| `experimental.gemmaModelRouter.enabled` | boolean | `false` | Enable the Gemma Model Router (experimental). Requires a local endpoint serving Gemma via the Gemini API using LiteRT-LM shim. Requires restart: Yes |
| `experimental.gemmaModelRouter.autoStartServer` | boolean | `false` | Automatically start the LiteRT-LM server when Gemini CLI starts and the Gemma router is enabled. Requires restart: Yes |
| `experimental.gemmaModelRouter.binaryPath` | string | `""` | Custom path to the LiteRT-LM binary. Leave empty to use the default location (~/.gemini/bin/litert/). Requires restart: Yes |
| `experimental.gemmaModelRouter.classifier.host` | string | `"http://localhost:9379"` | The host of the classifier. Requires restart: Yes |
| `experimental.gemmaModelRouter.classifier.model` | string | `"gemma3-1b-gpu-custom"` | The model to use for the classifier. Only tested on `gemma3-1b-gpu-custom`. Requires restart: Yes |
| `experimental.stressTestProfile` | boolean | `false` | Significantly lowers token limits to force early garbage collection and distillation for testing purposes. Requires restart: Yes |
| `experimental.autoMemory` | boolean | `false` | Automatically extract memory patches and skills from past sessions in the background. Every change is written as a unified diff `.patch` file under `<projectMemoryDir>/.inbox/<kind>/` and held for review in /memory inbox; nothing is applied until you approve it. Requires restart: Yes |
| `experimental.generalistProfile` | boolean | `false` | Suitable for general coding and software development tasks. Requires restart: Yes |
| `experimental.powerUserProfile` | boolean | `false` | Less cache friendly version of the generalist profile. Requires restart: Yes |
| `experimental.contextManagement` | boolean | `false` | Enable logic for context management. Requires restart: Yes |
| `experimental.topicUpdateNarration` | boolean | `false` | Deprecated: Use general.topicUpdateNarration instead. |

## Notes

- Gemini CLI subagents and memory are separate from Claude Code subagents / auto memory (anthropic-claude-code-extend skill), OpenAI Codex subagents (openai-codex skill) and OpenCode agents (opencode-usage skill).
- Source: https://geminicli.com/docs/reference/configuration (v0.72.1, retrieved 2026-12-07)
- Source: https://geminicli.com/docs/cli/auto-memory (v0.72.1, retrieved 2026-12-07)

## Related

- [general](./settings-general.md)
- [context-management](./settings-context-management.md)
- [modelConfigs aliases and overrides](./settings-model-configs-aliases.md)
