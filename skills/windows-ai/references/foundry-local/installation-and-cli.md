# Foundry Local CLI

Command-line interface for installing Foundry Local and managing models, the local server (daemon), and the model cache. The CLI is in preview.

## Signature / Usage

```bash
winget install Microsoft.FoundryLocal
```

```bash
foundry --version
```

Run a model interactively (downloads it first if not cached):

```bash
foundry chat qwen2.5-0.5b
```

Start the local server on a fixed port and keep the daemon running:

```bash
foundry server start --port 39839 --idle-timeout 0
```

## Options / Props

### Top-level commands

| Command | Description |
|---|---|
| `foundry model` | Discovers, inspects, downloads, loads, and unloads local models. |
| `foundry chat <model>` | Starts an interactive local chat session. |
| `foundry complete <model> <prompt>` | Generates one stateless text completion. |
| `foundry run <model>` | Runs a model with automatic routing to chat or transcription. |
| `foundry server` | Starts, stops, restarts, inspects, and troubleshoots the local Foundry daemon. |
| `foundry cache` | Inspects and manages downloaded model cache entries. |
| `foundry config` | Views and edits persistent Foundry CLI settings. |
| `foundry status` | Shows system, server, model, and connectivity diagnostics. |
| `foundry report` | Opens a pre-filled GitHub issue with diagnostics. |
| `foundry transcribe` | Starts an interactive local speech transcription session or transcribes a file. |

### Model commands

| Command | Description |
|---|---|
| `foundry model --help` | Displays all model-related commands. |
| `foundry model list` | Lists models available for local use. On first run, downloads execution providers (EPs) for your hardware. |
| `foundry model info <model>` | Displays detailed information about a model. |
| `foundry model download <model>` | Downloads a model to the local cache without running it. |
| `foundry model load <model>` | Loads a model into the local daemon. |
| `foundry model unload <model>` | Unloads a model from the local daemon. |

Filtering options of `foundry model list` are in [Model Catalog and Hardware Variants](./model-catalog.md).

### Server commands

| Command | Description |
|---|---|
| `foundry server --help` | Displays all server-related commands. |
| `foundry server start` | Starts the Foundry Local daemon and OpenAI-compatible local service. |
| `foundry server start --port <port>` | Starts on the specified TCP port (`0` for an OS-assigned port). |
| `foundry server start --idle-timeout <minutes>` | Stops the daemon after the inactive minutes (`0` keeps it running). |
| `foundry server stop` | Stops the daemon. |
| `foundry server restart` | Restarts the daemon and local service. |
| `foundry server status` | Displays daemon state, local service URLs, process ID, uptime, and log location. |
| `foundry server logs` | Displays daemon and SDK logs (`-n`/`--lines <n>`, default `50`; `-f`/`--follow` to stream). |

### Cache commands

| Command | Description |
|---|---|
| `foundry cache --help` | Shows all cache-related commands. |
| `foundry cache location` | Shows the current cache directory. |
| `foundry cache list` | Lists all models stored in the local cache. |
| `foundry cache cd <path>` | Changes the cache directory. |
| `foundry cache remove [<model>]` | Removes a cached model. **If you omit `<model>`, all cached models are removed after confirmation.** `foundry cache remove <model> --force` removes a cached model without confirmation. |

## Notes

- You can pass a model **alias** (selects the best model for your hardware, for example a CUDA build on an NVIDIA GPU or an NPU build on a supported NPU) or a **model ID** (for example `qwen2.5-0.5b-instruct-generic-cpu`) to force a variant.
- Install on macOS (Apple Silicon) with `brew tap microsoft/foundrylocal` then `brew install foundrylocal`. Upgrade with `winget upgrade --id Microsoft.FoundryLocal` (Windows), or `brew update` then `brew upgrade microsoft/foundrylocal/foundrylocal` (macOS, current preview CLI); uninstall with `winget uninstall Microsoft.FoundryLocal`.
- If a command fails with `Request to local service failed`, run `foundry server restart`. `foundry server status` prints the local endpoint; the port is dynamic unless you pass `--port`.
- Older service-based CLI: the preview CLI release notes map `foundry service start` / `stop` / `restart` to `foundry server start` / `stop` / `restart`, `foundry service ps` to `foundry server status`, `foundry service diag` to `foundry report` and `foundry server logs`, and `foundry model run <alias>` to `foundry run <alias>`. No replacement for `foundry service set` was found in the official sources.
- The official reference still shows the old `service` command group once, in its macOS step for upgrading from Foundry Local 0.8.x (stop the old service before upgrading); it applies to that old CLI only.
- Source: https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli (retrieved 2026-12-23; page updated 2026-10-19)
- Source: https://github.com/microsoft/Foundry-Local/releases/tag/cli-preview-0.14.0 (retrieved 2026-12-23)

## Related

- [Foundry Local REST API](./rest-api.md)
- [Cache Management](./cache-management.md)
- [Model Catalog and Hardware Variants](./model-catalog.md)
