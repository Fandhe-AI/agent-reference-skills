# CGC text generation benchmark (experimental)

`winml perf --backend cgc` benchmarks greedy text generation of a GGUF file or a local Hugging Face safetensors checkpoint folder on the CGC backend through the Windows ML Task APIs.

## Signature / Usage

```powershell
winml perf -m models\qwen2.5-0.5b-instruct-q4_k_m.gguf --backend cgc
winml perf -m models\Qwen2.5-0.5B-Instruct --backend cgc
```

Check that the environment has the model-backed Task API (the first command must print `Model-backed Task API: True`):

```powershell
python -c "import windowsml.runtime, windowsml.tasks as tasks; print('Model-backed Task API:', hasattr(tasks.TextGenerationConfiguration, 'set_model'))"
uv pip show windowsml   # or: python -m pip show windowsml
```

Pin a GPU by the LUID that `winml sys` lists (replace the example value):

```powershell
winml sys
winml perf -m models\qwen2.5-0.5b-instruct-q4_k_m.gguf --backend cgc `
  --device-luid 0x00000000_0x00190171
```

Fixed workload: exact token IDs, pinned capacity, empty end-of-sequence set:

```powershell
winml perf -m models\qwen2.5-0.5b-instruct-q4_k_m.gguf --backend cgc `
  --prompt-ids-file prompt-ids.json --max-new-tokens 64 --context-length 256 --ignore-eos
```

## Options / Props

| Option | Behavior with `--backend cgc` |
| --- | --- |
| `-m` / `--model` | Local `.gguf` file or checkpoint folder. Hugging Face IDs and single `.safetensors` files are rejected. |
| `--runtime` | `auto` (default); a `.gguf` also accepts `winml-runtime`; a checkpoint folder with `winml-runtime` is exported to ONNX instead. |
| `--device` | `auto` or `gpu`, both the GPU; `cpu` / `npu` rejected. |
| `--device-luid` | GPU to pin; without it the first DXCore high-performance GPU is used. Software adapters are never selected. |
| `--prompt`, `--prompt-file` | Prompt for every generation. |
| `--apply-template/--no-apply-template` | Render with the model's chat template; without a usable one the raw prompt is used. |
| `--max-new-tokens` | Upper bound per generation. |
| `--prompt-ids-file` | JSON array of token IDs submitted unchanged; not combinable with the prompt options or `--apply-template`. |
| `--context-length` | Sequence capacity instead of prompt tokens plus `--max-new-tokens`; the run fails unless Windows ML reports exactly that value. |
| `--ignore-eos/--no-ignore-eos` | Empty end-of-sequence set so generations run to `--max-new-tokens` (unless capacity is reached). |
| `--program-cache` | Directory for compiled GPU programs reused by later runs. |
| `--iterations`, `--warmup` | Default `10` and `2`. |
| `--memory/--no-memory` | Process RAM and pinned GPU memory at load and inference. |
| `--output`, `--overwrite`, `--format json` | As other runtimes, but `--output` can't name the model, a shard, or the IDs file, or lie inside a checkpoint folder. |

| Rejected | Ignored with a warning |
| --- | --- |
| `--ep`, `--ep-options`, `--input-data`, `--module`, `--submodel`, `--evidence`, `--memory-backend dxgi`, `--etw-tracing`, `--warmup-seconds` | `--precision`, `--task`, `--compile`, `--op-tracing`, `--duration`, `--batch-size`, `--monitor`, `--config` |

### Checkpoint folder contents

`config.json`, safetensors weights (one `*.safetensors`, or `model.safetensors.index.json` with every shard), `tokenizer.json`, `tokenizer_config.json`. Review a model's license before downloading it.

### Report

JSON goes to `~/.cache/winml/perf/<name>/<timestamp>.json` unless `--output`. `schema_version: 3`; `benchmark_info.runtime` / `backend` = `winml-runtime` / `cgc`, `api` `windowsml.tasks`, `experimental` `true`, `ep` `null`, plus `adapter`, `context_length`, `vocabulary_size`, `program_cache_dir`, `stop_reason`. `load.session_create_duration_ms` is the first session (GPU compile, or cache load). `weight_upload_*` and the GPU memory baseline, peak, and load/total deltas are `null`; `_mb` fields are MiB.

## Notes

- **Experimental**, not supported for production use. Requires Windows 11 version 24H2 or later, x64, Python 3.11, a hardware GPU, winml-cli 0.5.0+, and the compatible experimental `windowsml` package; this path doesn't use a llama.cpp package.
- CGC is opt-in: a `.gguf` without `--backend` runs on llama.cpp, a checkpoint folder is exported to ONNX. Failures exit non-zero with no report and are never retried on llama.cpp or ONNX. To run a `.gguf` on the CPU, omit `--backend cgc`.
- Each run compiles the GPU programs unless `--program-cache` is set; winml-cli never deletes that directory, and in the official sample it was about twice the GGUF file size.
- The Task session is reset before every warmup and timed request. Greedy decoding, batch size 1; sampling options and speculative decoding aren't exposed. LUIDs are local to the current Windows boot.
- The official page's numeric examples were recorded with Windows ML `2.8.183.dev0` and Windows ML CLI `0.4.0` on one machine (RTX 5080) and aren't performance or compatibility guarantees. There a split GGUF model and an encoder-only checkpoint failed with "cannot run this model".
- A run that reports `text generation needs windowsml 2.8.183.dev0 or newer` names a CLI API floor, not the recommended release.
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/command-line/samples/text-generation-gpu (retrieved 2026-12-23; page updated 2026-11-20)

## Related

- [CGC setup](./winml-cli-cgc-setup.md)
- [winml sys](./winml-cli-cmd-sys.md)
- [CGC backend](./cgc-backend.md)
