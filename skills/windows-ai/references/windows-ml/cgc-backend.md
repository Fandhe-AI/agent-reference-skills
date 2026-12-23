# CGC backend (experimental)

The Windows-native backend that compiles a model into programs for a Direct3D 12 device and runs them on the GPU target the app picked. GPU only, with no CPU fallback.

## Signature / Usage

Load published weights on a GPU target so that a Task runs them on CGC:

Snippet taken from https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/tasks/choose-model-path

```python
from windowsml.runtime import ExecutionTargetKind, Runtime
from windowsml.tasks import Tasks

with (
    Runtime() as runtime,
    runtime.create_target(ExecutionTargetKind.GPU) as target,
    runtime.load_model(r"C:\models\qwen2.5-0.5b-instruct") as model,
    Tasks(runtime) as tasks,
    tasks.create_text_generation_configuration() as configuration,
):
    # No tokenizer: set_model creates the model's own from its files.
    configuration.set_model(target, model)

    # The task must use the configuration's tokenizer.
    tokenizer = configuration.tokenizer
    with (
        tasks.create_text_generation_task(tokenizer) as task,
        task.create_session(configuration) as session,
    ):
        ...  # Stream a reply from the session.
```

## Options / Props

### Validated models

Other models might load but are likely to fail with `HRESULT_FROM_WIN32(ERROR_NOT_SUPPORTED)`, run slowly, or give different results.

| Kind | Models |
| --- | --- |
| Non-LLM | YOLO11 (`yolo11n`, `yolo11s`, `yolo11m`, `yolo11l`, `yolo11x`), YOLOv8 (`yolov8n`, `yolov8s`, `yolov8m`, `yolov8l`, `yolov8x`), CLIP text, CLIP vision, ResNet-50, `whisper-encoder`, `whisper-decoder`, `whisper-decoder-with-past` |
| LLM (GGUF or SafeTensors, through the Task APIs) | Llama-3.2-1B-Instruct, Qwen 3.0 0.6B, Gemma 3 1B It, Phi-3.5-mini-instruct, Phi4-14B-instruct, Qwen2.5-0.5B-Instruct, Qwen3.5-0.8B, Qwen3.5-9B, Qwen3.8-27B (NVIDIA GPUs only) |
| Speech recognition (SafeTensors through the Task APIs, or ONNX) | Whisper Medium, Whisper tiny, Nemotron 3.5 ASR Streaming 0.6B |
| Decision (SafeTensors, through the Task APIs) | Laya |

### Ways to use the backend

| Input format | How to use |
| --- | --- |
| Published weights (SafeTensors checkpoint folder or GGUF file) for a Task | Task APIs only: call `SetModel` or `CreateDecisionTaskFromModel` with a model loaded by `LoadModelFromPath` or `LoadModelFromFile`. The first session compiles the programs. A Runtime pipeline can't take these models and get CGC. |
| CGC artifact (`.oir`, `.mlirbc`, `.mlir`) in a pipeline or composition | Runtime APIs: `LoadModelFromFile` or `LoadModelFromBuffer`, then `AddModelStage` or `SetComposition` runs it as a CGC stage. |
| ONNX model run with ONNX Runtime | ONNX Runtime APIs with the Windows ML CG EP (`WinMLCGExecutionProvider`). See [Supported execution providers](./supported-execution-providers.md). |

The official page recommends the Runtime APIs (and Task APIs) with CGC over the CG EP. In the short term the CG EP can be faster for some workloads because ONNX Runtime applies graph pre-optimizations first, so measure both paths if performance matters.

### Compiled forms

Use `IWinMLModelCompiler` on a GPU target that isn't pinned to an execution provider. It imports an ONNX model and lowers automatically.

| Form | Extension | Behavior |
| --- | --- | --- |
| Device-targeted (default) | `.oir` | Finishes compilation for the device, driver, and Windows ML version that compiled it. Loads fastest; another device or software version rejects it. |
| Durable | `.mlirbc` | Stops before the hardware-specific work and finishes it at load, so it keeps loading across devices and updates. |

Name the artifact with the matching extension so that `LoadModelFromFile` recognizes it. This differs from [compiling an ONNX model for an execution provider](./model-compilation.md), which produces an EP context model.

## Notes

- **Experimental**, not supported for production use; new in Windows ML 2.9 experimental.
- Finding a GPU doesn't establish that CGC supports its driver or a given model; a model that CGC can't run fails to load with an error.
- Hardware: the official page recommends testing against NVIDIA GPUs with the latest drivers during the experimental release, and lists the NVIDIA GeForce Game Ready 621.47 driver (or the equivalent 621.47 driver for RTX Spark) for NVIDIA GPUs.
- The first session of a Task compiles programs, which can take several seconds; see [Choose how a Task runs your model](./tasks-choose-model-path.md) for the program cache.
- `IWinMLStageExecutionDiagnostics` reports a CGC stage's work as compiled subgraphs grouped by execution technology (such as `D3D12_DRIVER` and `DIRECTML`); use PIX for deeper profiling.
- Deployment: the `Microsoft.Windows.AI.MachineLearning` package depends on `Microsoft.Direct3D.D3D12` 1.620.1 and deploys `D3D12\D3D12Core.dll` beside the app. CGC modules and `DirectML.dll` deploy for x64 and Arm64 (DirectML even when `WinMLCopyDirectML` is `false`). ARM64EC apps get no CGC payload. CGC and direct-load Task modules bring the native payload to about 110 MB per architecture.
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/runtime/model-compilation-execution (retrieved 2026-12-23; page updated 2026-12-07)

## Related

- [Task APIs overview](./tasks-overview.md)
- [Runtime API concepts](./runtime-concepts.md)
- [winml cgc](./winml-cli-cmd-cgc.md)
