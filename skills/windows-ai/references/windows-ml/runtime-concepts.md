# Windows ML Runtime API concepts

Core concepts of the experimental Windows ML Runtime API: runtime, model, execution target, pipeline, stage, tensor, tokenizer, backends and ONNX Runtime compatibility.

## Signature / Usage

```text
IWinMLRuntime
  |-- loads --> IWinMLModel
  |-- creates -> IWinMLExecutionTarget
  `-- creates -> IWinMLPipelineBuilder
                   |-- adds/connects -> IWinMLStage
                   `-- Build() ------> IWinMLPipeline

IWinMLExecutionTarget -- creates --> IWinMLTensor
IWinMLStage ----------- binds -----> IWinMLTensor
IWinMLPipeline -------- Run() -----> stage outputs
```

Choose an adapter of the requested class without enumerating devices (`preference` ranks adapters, for example an integrated and a discrete GPU):

```cpp
ComPtr<IWinMLExecutionTarget> target;
THROW_IF_FAILED(runtime->CreateExecutionTarget(
    WINML_EXECUTION_TARGET_KIND_GPU,
    WINML_EXECUTION_TARGET_PREFERENCE_PERFORMANCE,
    target.GetAddressOf()));
```

Pin an ONNX model stage to an execution provider you have already registered:

```cpp
ComPtr<IWinMLOrtCompatibility> ortCompatibility;
THROW_IF_FAILED(runtime->QueryInterface(IID_PPV_ARGS(ortCompatibility.GetAddressOf())));

ComPtr<IWinMLExecutionTarget> target;
THROW_IF_FAILED(ortCompatibility->CreateExecutionTarget(
    L"MyRegisteredProvider",
    WINML_EXECUTION_TARGET_KIND_GPU,
    /* hardwareTarget */ nullptr,
    target.GetAddressOf()));
```

## Options / Props

### Backends (pipeline models added with `AddModelStage`)

| Model file | Backend in a pipeline | Hardware acceleration |
| --- | --- | --- |
| `.onnx`, `.ort` | ONNX Runtime | Execution providers (EPs) that Windows installs and keeps up to date through the Windows ML EP catalog |
| `.oir`, `.mlirbc`, `.mlir` | CGC | Models compiled for a Direct3D 12 GPU target |

An ONNX Runtime stage can express any ONNX graph, and several stages can be connected in one pipeline. Declare sequence state (a KV cache) with state tensor pairs through `IWinMLStatefulStageOptions`, and set the context length with `SetSequenceCapacityHint` before `Build`. After `Build`, `IWinMLOrtStageDiagnostics` names the requested and selected providers.

### Execution target resolution at `Build` (ONNX Runtime)

| Stage target | ONNX Runtime |
| --- | --- |
| `nullptr` passed to `AddModelStage` | Automatic placement selects a compatible GPU EP when available, with CPU fallback |
| `CreateCpuExecutionTarget` | Compatible CPU EP, ORT CPU provider as baseline |
| `CreateExecutionTarget` (GPU kind), `CreateExecutionTargetFromAdapter`, `CreateExecutionTargetFromD3D12` | Maps adapter identity to a compatible GPU EP device; `Build` fails if none matches |
| `CreateExecutionTarget` (NPU kind) or NPU adapter | Maps to a compatible NPU EP device |
| `IWinMLOrtCompatibility::CreateExecutionTarget(provider, kind, hardwareTarget)` | Pins one registered EP; `nullptr` hardwareTarget pairs the provider with one of its own devices (on a PC with two GPUs this avoids pairing the provider with an adapter it doesn't support) |

### Optional ONNX interfaces in `WinMLRuntimeOrt.h`

| Interface | Purpose |
| --- | --- |
| `IWinMLOrtCompatibility` | Select an already-registered EP |
| `IWinMLOrtModelSchema` | Input/output names |
| `IWinMLOrtNamedBindings` | Bind by name |
| `IWinMLOrtStageDiagnostics` | Requested/selected providers after `Build` |

These interfaces resolve names and provider policy during setup; execution continues to use the same positional pipeline contract.

## Notes

- Experimental and **not supported** for production use; apps trying it should not be published to the Microsoft Store.
- Every method returns `HRESULT`; interface pointers follow COM reference counting. Optional capabilities are discovered with `QueryInterface`; an unavailable capability returns `E_NOINTERFACE`.
- `LoadModelFromFile` accepts any absolute or relative file path your app can read. Loading verifies only that the artifact is recognized and structurally readable; target compatibility is committed when `Build` succeeds. A successful load does not guarantee every target can execute every operator.
- Official pages differ on the `LoadModelFromFile` arity (3 versus 4 arguments across pages); check the header of the installed experimental package.
- The backend table covers models added to a pipeline with `AddModelStage`. A Runtime pipeline doesn't take GGUF or SafeTensors models; those run only through the Task APIs (pass the loaded model to a Task with `SetModel`; see https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/tasks/choose-model-path). Windows ML 2.9 removed the pipeline-level llama.cpp column and example that earlier revisions of this page carried.
- One pipeline can mix backends, for example a Whisper stage on ONNX Runtime feeding a stage that runs a CGC artifact.
- Free dimensions in a declared schema are represented by `UINT64_MAX`; a concrete `IWinMLTensor` always has resolved dimensions. ORT-backed pipelines can bind and run concrete values for a free dimension, but fixed or explicitly bounded shapes remain the optimized design center (`Build` can validate compatibility, allocate stable resources, and decide whether replay or device-resident iteration is legal). Standard ONNX operators improve backend portability; `Build` is the compatibility check.
- `IWinMLPipelineBuilder` is one-shot: add stages, connect ports by ordinal index, call `Build` once. Input bindings persist across runs; call `BindOutput` before execution to supply output storage.
- `IWinMLPipeline::Run` is synchronous; call `ResetExecutionState` between independent sequences. Optional execution interfaces provide device-timeline submission and fixed-count iterative replay when the built graph and backend support them.
- Call `IWinMLTensor::Lock` before accessing tensor bytes on the CPU; the pointer from `GetData` is valid only while the returned `IWinMLTensorDataLock` is alive.
- `CreateExecutionTargetFromD3D12` retains the caller's device and queue (still exposed through `IWinMLD3D12ExecutionTarget` via `QueryInterface`), but ORT execution uses only the adapter identity for EP selection; the caller's command queue isn't used for ORT submission. If no provider device matches an explicit adapter, `Build` fails rather than silently selecting another adapter or CPU.
- Ahead-of-time compilation is exposed through `IWinMLModelCompiler`; external weights through `IWinMLResourceMapReader`. On a GPU target that isn't pinned to an execution provider, the compiler writes a device-targeted or durable artifact for the CGC backend (https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/runtime/model-compilation-execution; not distilled in this skill).
- `IWinMLTokenizer` provides low-level encode/decode; `IWinMLTokenizerDecoder` keeps an incremental-decode cursor per sequence. In Windows ML 2.9, a Task can also take a model instead of a pipeline.
- Windows ML 2.9: a generic GPU target no longer downloads the WebGPU execution provider. It uses WebGPU only when its package is already installed, so on a PC with neither WebGPU nor another GPU provider, `Build` fails with `ERROR_NOT_SUPPORTED`. To use WebGPU, pin it with `IWinMLOrtCompatibility::CreateExecutionTarget`; the Runtime acquires and registers the provider when the pipeline builds. WebGPU runs models but can't compile them. See [WebGPU execution provider](./webgpu-ep.md).
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/runtime/concepts (retrieved 2026-12-10; page updated 2026-11-18)

## Related

- [Windows ML Runtime API overview](./runtime-overview.md)
- [Run a model with the Windows ML Runtime API](./runtime-tutorial.md)
- [Generate text with your own language model](./runtime-text-generation.md)
- [WebGPU execution provider](./webgpu-ep.md)
