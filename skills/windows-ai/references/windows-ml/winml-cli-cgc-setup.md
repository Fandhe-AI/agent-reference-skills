# CGC setup with winml-cli (experimental)

Set up a Python environment for the CGC backend, export a model to CGIR (`.mlir`), and benchmark ONNX, MLIR, GGUF, or safetensors inputs.

## Signature / Usage

Create the environment and install the wheel downloaded from the [v0.5.0 GitHub release](https://github.com/microsoft/winml-cli/releases/tag/v0.5.0):

```powershell
uv venv --python 3.11
uv pip install .\winml_cli-0.5.0-py3-none-any.whl
```

```powershell
.venv\Scripts\Activate.ps1
```

Export a Hugging Face PyTorch model, or an existing ONNX model, to MLIR:

```powershell
winml export -m microsoft/resnet-50 --target cgir -o .\model.mlir
```

```powershell
winml export -m .\model.onnx --target cgir -o .\model.mlir
```

## Options / Props

### `winml perf` paths

| Input | Path | How |
| --- | --- | --- |
| `.mlir` | Windows ML Runtime API | CGC backend; ONNX Runtime can't load it. |
| `.onnx` | ONNX Runtime with the Windows ML CG EP | Converted when the session is created; no reusable CGIR is produced. Keep ONNX and configure the CG EP in the app. |
| `.onnx` | Windows ML Runtime API | Compiled to temporary device-targeted CGC output IR; apps using this path must invoke the compiler API before execution. |
| GGUF / safetensors folder | Windows ML Task API (`--backend cgc`) | No ONNX or MLIR export needed. |

`.mlir`:

```powershell
winml perf -m .\model.mlir --runtime winml-runtime -o .\model-mlir-perf.json
```

ONNX through the Windows ML CG EP:

```powershell
winml perf -m .\model.onnx --runtime winml-ort --ep winmlcg -o .\model-winmlcg-perf.json
```

ONNX through the Runtime API:

```powershell
winml perf -m .\model.onnx --runtime winml-runtime -o .\model-runtime-perf.json
```

Safetensors folder (keep weights, configuration, and tokenizer files together; pass the folder):

```powershell
winml perf -m .\Qwen3-0.6B --backend cgc -o .\checkpoint-perf.json
```

GGUF file:

```powershell
winml perf -m .\Qwen3-0.6B-Q4_0.gguf --backend cgc -o .\gguf-perf.json
```

## Notes

- **Experimental**, not supported for production use. Requires Windows 11 version 24H2 or later, a compatible GPU and driver, and Python 3.11 x64. Windows ML CLI installs its Windows ML Python dependency automatically.
- Use [validated models](./cgc-backend.md). `winml build` can also build with additional configuration.
- Both `winml perf` commands above (checkpoint folder and GGUF file) report time to first token and generation throughput and save JSON.
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/command-line/getting-started/cgc-setup (retrieved 2026-12-23; page updated 2026-11-20)

## Related

- [CGC samples](./winml-cli-cgc-samples.md)
- [CGC text generation](./winml-cli-cgc-text-generation.md)
- [winml export](./winml-cli-cmd-export.md)
- [winml perf](./winml-cli-cmd-perf.md)
