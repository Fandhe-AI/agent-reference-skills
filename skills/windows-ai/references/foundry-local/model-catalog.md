# Model Catalog and Hardware Variants

The Foundry Catalog is a cloud-hosted, curated registry of models pre-compiled to ONNX and optimized for on-device use. Each alias (for example `qwen2.5-0.5b`) maps to multiple hardware-specific variants (CPU, GPU, NPU); Foundry Local automatically picks the best one for the current device.

## Signature / Usage

```bash
foundry model list --device gpu
foundry model list --type chat
foundry model list --search qwen
foundry model list --cached
foundry model list --loaded
foundry model list --variants
foundry model list --limit 20
foundry model list --verbose
```

To force a specific CPU variant, pass the model ID, for example `foundry run qwen2.5-0.5b-instruct-generic-cpu`.

## Options / Props

### `foundry model list` options

| Option | Description |
|---|---|
| `--device <kind>` | Filters by device kind: `cpu`, `gpu`, or `npu`. |
| `--type <task>` | Filters by task: `chat`, `speech`, or `embedding`. |
| `--search <query>` | Filters by a search query. |
| `--cached` | Filters to cached models. |
| `--loaded` | Filters to loaded models. |
| `--variants` | Includes model variants. |
| `--limit <n>` | Limits the number of rows. |
| `-v`, `--verbose` | Includes License, Display Name, and Model ID columns. |

### Model metadata fields (`GET /foundry/list`, `FoundryModelInfo`/`ModelInfo`)

| Field | Notes |
|---|---|
| `name` / `id`, `displayName`, `alias` | Identity |
| `providerType` / `publisher` | Provider |
| `uri`, `version`, `parentModelUri` | Location and lineage |
| `modelType` | e.g. ONNX |
| `promptTemplate` | `system` / `user` / `assistant` / `prompt` |
| `task` | Intended task |
| `runtime.deviceType`, `runtime.executionProvider` | Hardware targeting |
| `fileSizeMb`, `supportsToolCalling` | Size and capability |
| `license`, `licenseDescription` | License |

## Notes

- Using a model **alias** selects the best-performing variant for the device automatically (for example a CUDA build when an NVIDIA GPU is present, an NPU build when a supported NPU is present, otherwise CPU). Use a specific **model ID** to pin an exact variant regardless of hardware.
- When an alias has multiple variants, the list shows them in priority order; the first one runs when you specify the alias.
- CLI source: https://learn.microsoft.com/en-us/azure/foundry-local/reference/reference-cli (retrieved 2026-12-23; page updated 2026-10-19)
- On first `foundry model list` run after install, Foundry Local downloads the execution providers matching the local hardware before showing the model list.
- Catalog covers chat completion models (GPT OSS, Qwen, DeepSeek, Mistral, Phi) and audio transcription models (Whisper: `whisper-tiny`, `whisper-base`, `whisper-small`). Models outside the catalog can be compiled to ONNX and used the same way.
- Execution provider hardware requirements (Windows plugin EPs, auto-downloaded on first use): NVIDIA GeForce RTX 30-series+ for `NvTensorRTRTXExecutionProvider`/CUDA; Intel 11th Gen+ CPU / 12th Gen+ GPU / 15th Gen+ NPU for `OpenVINOExecutionProvider`; Qualcomm Snapdragon X Elite/Plus for `QNNExecutionProvider`; supported AMD Adrenalin driver range for `VitisAIExecutionProvider`. CPU (via MLAS) and WebGPU (via Dawn) are always-available fallbacks.

## Related

- [Foundry Local CLI](./installation-and-cli.md)
- [Foundry Local Architecture](./architecture.md)
- [Cache Management](./cache-management.md)
