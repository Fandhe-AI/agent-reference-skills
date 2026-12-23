---
source: https://antigravity.google/docs/sdk/local-models
---

# On-device models with LiteRTAgentConfig

`LiteRTAgentConfig` runs `.litertlm` checkpoints (such as Gemma 4 26B A4B) on-device through Google AI Edge's LiteRT-LM runtime, with no cloud API key or internet connection.

## Signature / Usage

```bash
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate
```

```bash
pip install google-antigravity litert-lm
```

```bash
litert-lm import \
  --from-huggingface-repo=litert-community/gemma-4-26B-A4B-it-litert-lm \
  gemma-4-26B-A4B-it-gpu.litertlm \
  gemma4-26b
```

```python
import asyncio
import os
import sys

from google.antigravity import Agent, LiteRTAgentConfig, LiteRTBackend

MODEL_PATH = os.path.expanduser(
    "~/.litert-lm/models/gemma4-26b/model.litertlm"
)


async def main() -> None:
    # .lightweight() presets and 40,960-token compaction are applied automatically
    config = LiteRTAgentConfig(
        model_path=MODEL_PATH,
        backend=LiteRTBackend.GPU,
    )

    async with Agent(config) as agent:
        response = await agent.chat("Summarize README.md in three bullets.")

        async def stream_thoughts() -> None:
            header_printed = False
            async for thought in response.thoughts:
                if not header_printed:
                    print("[thought] ", end="", file=sys.stderr, flush=True)
                    header_printed = True
                print(thought, end="", file=sys.stderr, flush=True)
            if header_printed:
                print(file=sys.stderr, flush=True)

        async def stream_text() -> None:
            async for token in response:
                print(token, end="", flush=True)

        await asyncio.gather(stream_thoughts(), stream_text())
        print()


if __name__ == "__main__":
    asyncio.run(main())
```

### Allow file creation and shell commands in a project folder

```python
config = LiteRTAgentConfig(
    model_path=os.path.expanduser(
        "~/.litert-lm/models/gemma4-26b/model.litertlm"
    ),
    workspaces=[workspace],
    policies=[policy.allow_all(), *policy.workspace_only([workspace])],
)
```

### On-device vision

```python
response = await agent.chat([
    "Inspect this UI screenshot and list any layout issues:",
    from_file("screenshot.png"),
])
```

### Redirect the compilation cache

```python
cache_dir = os.path.expanduser("~/.litert-lm/cache")
os.makedirs(cache_dir, exist_ok=True)

config = LiteRTAgentConfig(
    model_path=MODEL_PATH,
    cache_dir=cache_dir,
)
```

## Options / Props

In addition to the `LocalAgentConfig` runtime fields, `LiteRTAgentConfig` supports:

| Key | Type | Default | Allowed values | Description |
| --- | --- | --- | --- | --- |
| `model_path` | `str` | _Required_ | Expanded `.litertlm` file path | Path to the local `.litertlm` model checkpoint file. Tilde (`~`) is not expanded automatically; use `os.path.expanduser()`. |
| `backend` | `LiteRTBackend` or `str` | `LiteRTBackend.GPU` | `'gpu'`, `'cpu'`, `'npu'` | Hardware backend used for primary model inference (case-insensitive when passed as a string). Use `'npu'` to run [NVIDIA TensorRT-RTX (preview)](./local-models-tensorrt-rtx.md) on supported Linux and Windows RTX GPUs. |
| `vision_backend` | `LiteRTBackend`, `str`, or `None` | `None` (auto-detected) | `'gpu'`, `'cpu'`, `'npu'`, `None` | Hardware backend override for vision processing. When `None`, inspects `litert_lm.ModelInfo` and selects `'gpu'` or `'cpu'` if the checkpoint supports vision. |
| `audio_backend` | `LiteRTBackend`, `str`, or `None` | `None` | `'gpu'`, `'cpu'`, `'npu'`, `None` | Hardware backend override for audio processing. |
| `enable_speculative_decoding` | `bool` | `False` | `True`, `False` | Enables Multi-Token Prediction (MTP) speculative decoding for faster token generation on supported checkpoints (such as `gemma-4-26B-A4B-it.litertlm` with [NVIDIA TensorRT-RTX (preview)](./local-models-tensorrt-rtx.md)). |
| `cache_dir` | `str` or `None` | `None` | Existing expanded directory path or `None` | Overrides the on-disk compilation cache directory (defaults to alongside `model_path`). Must be an expanded path to an existing writable directory. Does not redirect NVIDIA TensorRT-RTX engine caches, which are stored next to `model_path`. |
| `port` | `int` | `0` | `0` or TCP port | Local loopback (`127.0.0.1`) port for the managed LiteRT server (`0` picks an available port automatically). |
| `download_if_missing` | `bool` | `False` | `True`, `False` | Reserved flag for automatic weight downloads (currently no effect in `v0.1.24`; a missing `model_path` always raises `AntigravityValidationError`, so import checkpoints ahead of time with `litert-lm import`). |
| `compaction_config` | `CompactionConfig` or `None` | `token_threshold=40960` | `CompactionConfig` or `None` | Overrides the auto-derived compaction ceiling (`65,536` KV cache minus `16,384` max output minus `8,192` buffer). |

## Notes

- `LiteRTAgentConfig` loads the checkpoint into an in-process `litert_lm.Engine` and binds a managed loopback server (`127.0.0.1`) for the `Agent` session. Default backend is `LiteRTBackend.GPU` (Metal on Apple Silicon, CUDA on Linux and Windows); if neither is detected the SDK logs a startup warning. Pass `backend=LiteRTBackend.CPU` (or `"cpu"`) or export `ANTIGRAVITY_ALLOW_CPU=1` to suppress it.
- Recommended hardware: at least 24 GB of VRAM or unified memory for Gemma 4 26B A4B with a 64k KV cache; importing downloads about 16.8 GB. Import registers the checkpoint at `~/.litert-lm/models/gemma4-26b/model.litertlm`; use the `gemma-4-26B-A4B-it-gpu.litertlm` checkpoint for standard GPU and vision workflows. [NVIDIA TensorRT-RTX (preview)](./local-models-tensorrt-rtx.md) needs the unified `gemma-4-26B-A4B-it.litertlm` checkpoint and an RTX 30 series GPU or newer (16 GB VRAM minimum). On macOS SSL certificate errors during import: `pip install certifi` and export `SSL_CERT_FILE` as `$(python3 -c "import certifi; print(certifi.where())")`.
- Use `litert-lm >= 0.19.1` and `google-antigravity >= 0.1.24` for on-device vision; re-run `litert-lm import` with `gemma-4-26B-A4B-it-gpu.litertlm` (standard GPU) or `gemma-4-26B-A4B-it.litertlm` (unified checkpoint for TensorRT-RTX) if you imported before vision support. `response.thoughts` streaming is available from `v0.1.24+` with an 8,192-token default thinking budget.
- The docs ask for a Python 3.10+ virtual environment, but `litert-lm` 0.21.0 on PyPI requires Python 3.11+ (0.20.1 and 0.19.x accept 3.10; https://pypi.org/project/litert-lm/).
- `LiteRTAgentConfig` does not expand `~` and raises `AntigravityValidationError` if `model_path` does not exist. `cache_dir` must exist before use.
- By default it permits workspace file operations and denies `run_command` through `policy.confirm_run_command()`. Pair `policy.allow_all()` with `policy.workspace_only()` to keep file tools confined.
- Multi-turn KV prefix caching is automatic: when the message prefix, tool schemas, and server settings match the previous turn, the managed server reuses its in-memory KV cache. LiteRT-LM compiles the model graph on first launch (one-time warmup) and stores artifacts next to `model_path` by default.
- The `.lightweight()` preset is applied automatically: `BuiltinTools.minimal()`, `AgentBehavior.MINIMAL`, `enable_subagents=False`, and `CompactionConfig(token_threshold=40960)`. Explicit `capabilities` or `compaction_config` override those defaults.
- Local on-device inference with Gemma 4 here is the Antigravity SDK's own backend; GPU/NPU stack skills (nvidia-cuda, apple-silicon, amd-rocm) cover the underlying hardware stacks, not LiteRT.
- Source: https://antigravity.google/docs/sdk/local-models (retrieved 2026-12-23)

## Related

- [local-models-tensorrt-rtx.md](./local-models-tensorrt-rtx.md)
- [local-models-openai-compatible.md](./local-models-openai-compatible.md)
- [config-presets.md](./config-presets.md)
- [multimodal-inputs.md](./multimodal-inputs.md)
