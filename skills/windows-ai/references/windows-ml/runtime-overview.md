# Windows ML Runtime API overview (experimental)

The Windows ML Runtime API is a native C/C++ local AI inferencing framework for Windows: load a model, choose a CPU/GPU/NPU execution target, bind tensors, compose stages into a pipeline, build and run it.

## Signature / Usage

```cpp
ComPtr<IWinMLExecutionTarget> target;
HRESULT hr = runtime->CreateExecutionTarget(
    WINML_EXECUTION_TARGET_KIND_NPU,
    WINML_EXECUTION_TARGET_PREFERENCE_EFFICIENCY,
    target.GetAddressOf());
if (hr == HRESULT_FROM_WIN32(ERROR_NOT_FOUND) ||
    hr == HRESULT_FROM_WIN32(ERROR_NOT_SUPPORTED))
{
    THROW_IF_FAILED(runtime->CreateExecutionTarget(
        WINML_EXECUTION_TARGET_KIND_GPU,
        WINML_EXECUTION_TARGET_PREFERENCE_PERFORMANCE,
        target.GetAddressOf()));
}
else
{
    THROW_IF_FAILED(hr);
}
```

## Options / Props

### Core object model

| Concept | Primary API | Description |
| --- | --- | --- |
| Runtime | `IWinMLRuntime` | Returned by `WinMLCreateRuntime`; loads model files, creates execution targets and pipeline builders. |
| Model | `IWinMLModel` | Immutable, opaque model artifact loaded from a file or buffer. Schema via `IWinMLModelSchema`. |
| Execution target | `IWinMLExecutionTarget` | CPU, GPU, or NPU placement token used to build stages and create tensors. |
| Pipeline builder | `IWinMLPipelineBuilder` | Adds model and processor stages, connects them, builds a prepared pipeline. |
| Pipeline | `IWinMLPipeline` | Prepared, runnable graph that executes bound tensors and produces output tensors. |
| Stage | `IWinMLStage` | Pipeline step owning positional input/output bindings and its resolved execution target. |
| Tensor | `IWinMLTensor` | Typed multi-dimensional data bound to stage inputs and outputs. |
| Task | Task APIs | Higher-level workflow composed over a model or caller-owned Runtime objects, with typed sessions, streams, and results (generate text, chat completion, recognize speech, make decisions). |

### Backend selection by model file extension (`LoadModelFromFile` in a pipeline you build)

| Model file | Backend | Hardware acceleration |
| --- | --- | --- |
| `.onnx`, `.ort` | ONNX Runtime | Execution providers (EPs) that Windows installs and keeps up to date through the Windows ML EP catalog |
| `.oir`, `.mlirbc`, `.mlir` | CGC | Models compiled for a Direct3D 12 GPU target. See the CGC backend page (https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/runtime/model-compilation-execution; not distilled in this skill). |

## Notes

- The Runtime API is experimental and **not supported** for production; apps trying it should not be published to the Microsoft Store.
- Available in C++ and Python. C# is supported through a temporary wrapper that you copy into your project; a future update will include the C# APIs natively (see [Set up a project](./runtime-get-started.md)).
- A Runtime pipeline doesn't take GGUF or SafeTensors models; those run only through the Task APIs (https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/tasks/overview). In Windows ML 2.9 you can specify a model for a Task instead of a pipeline (https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/tasks/choose-model-path). With `SetModel` on a Task, how you loaded the model decides the backend instead of the file extension.
- The optional Task APIs compose the same Runtime objects into higher-level workflows over a model your app supplies: [text generation](./runtime-text-generation.md), chat completion, [speech recognition](./runtime-speech-recognition.md), and decisions. Chat completion and decision pages are not distilled in this skill.
- Treat `ERROR_NOT_FOUND` and `ERROR_NOT_SUPPORTED` from `CreateExecutionTarget` alike and fall back to another hardware class. For ONNX models that depend on an installed EP, an optional ONNX Runtime compatibility surface lets you pin a provider you have already registered.
- Use the Runtime API if the app targets only Windows and accepts experimental APIs (explicit control over hardware selection, tensor residency, pipeline placement, compilation). For cross-platform apps or existing ONNX Runtime session code, use the ONNX Runtime APIs included in Windows ML instead.
- Reusing one execution target expresses same-target affinity; distinct targets make cross-target transfer boundaries explicit. `Build` places each stage on the backend for its target.
- `CreateCpuExecutionTarget` is equivalent to requesting the CPU kind. `CreateExecutionTargetFromAdapter` and `CreateExecutionTargetFromD3D12` bind a target to a specific DXCore adapter or D3D12 device.
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/runtime/overview (retrieved 2026-12-10; page updated 2026-11-18)

## Related

- [Set up a project for the Windows ML Runtime API](./runtime-get-started.md)
- [Windows ML Runtime API concepts](./runtime-concepts.md)
- [Run a model with the Windows ML Runtime API](./runtime-tutorial.md)
- [Generate text with your own language model](./runtime-text-generation.md)
- [Recognize speech with your own Whisper model](./runtime-speech-recognition.md)
