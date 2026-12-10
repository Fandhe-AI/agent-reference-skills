# Windows ML WebGPU execution provider

A GPU execution provider that uses the WebGPU standard (via DirectX 12, Chromium Dawn engine) to run ONNX models across a wide range of DirectX 12–capable GPUs. Registered under the name `WebGpuExecutionProvider`.

## Signature / Usage

```csharp
const string WebGpuEpName = "WebGpuExecutionProvider";

// 1. Enumerate providers and find the WebGPU EP by name.
var catalog = ExecutionProviderCatalog.GetDefault();
var webGpuProvider = catalog.FindAllProviders()
    .FirstOrDefault(p => p.Name == WebGpuEpName);

// 2. Install (downloads if needed) and register the EP with ONNX Runtime.
var result = await webGpuProvider.EnsureReadyAsync();
webGpuProvider.TryRegister();

// 3. Select the WebGPU EP device and create a session bound to it.
var env = OrtEnv.Instance();
var webGpuEpDevice = env.GetEpDevices().FirstOrDefault(d => d.EpName == WebGpuEpName);

using (var sessionOptions = new SessionOptions())
{
    sessionOptions.AppendExecutionProvider(env, new[] { webGpuEpDevice }, new Dictionary<string, string>());
    using var session = new InferenceSession("model.onnx", sessionOptions);
    // Run inference...
}

// 4. Unregister the EP library before the environment is torn down.
env.UnregisterExecutionProviderLibrary(WebGpuEpName);
```

## Notes

- Requires Windows 11, version 24H2 (build 26100) or later, plus the `Microsoft.Windows.AI.MachineLearning` NuGet package `2.5.96` or later. Starting with Windows ML 2.5.96, WebGPU EP is no longer experimental; it is not available in Windows ML 1.8.x.
- Starting with Windows ML 2.5.96, `EnsureAndRegisterCertifiedAsync()` downloads, installs, and registers WebGPU EP along with the other certified EPs compatible with the device. The explicit sequence above (enumerate, `EnsureReadyAsync()`, `TryRegister()`, bind to a session, unregister) installs and registers only WebGPU EP.
- Recommended approach remains a vendor-specific EP for premium hardware with DirectML as fallback; WebGPU EP is advised only for special-case scenarios once thoroughly tested (broad cross-hardware coverage, operators not optimized in DirectML, standards-based / web-first workflows). Not recommended for performance-critical workloads.
- DirectML is in maintenance mode (critical bug and security fixes only; no new operator coverage, hardware-specific optimizations, or major performance investments planned).
- Supports FP32/FP16 inferencing and INT4/INT8 quantization for LLMs; quantized non-LLM INT8 models are not supported on the WebGPU path and may run in higher precision or fall back to CPU. Unsupported operators are partitioned to CPU, so check whether the whole graph runs on WebGPU EP with Windows ML logs or profiling tools.
- Uses the Chromium Dawn engine over Direct3D 12. Recommended hardware: roughly 11th-gen Intel integrated graphics or NVIDIA Turing-class and newer (DirectX feature level 12_0+), with up-to-date drivers.
- Governed by the WebGPU EP for Windows App SDK License plus the ONNX Runtime License (both accepted implicitly on install); provider-specific configuration options are documented in the ONNX Runtime WebGPU Execution Provider docs.
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/webgpu-ep (retrieved 2026-12-10; page updated 2026-12-09)

## Related

- [Windows ML execution providers](./supported-execution-providers.md)
- [Select execution providers](./select-execution-providers.md)
- [Windows ML EPs vs. bring your own](./eps-vs-bring-your-own.md)
