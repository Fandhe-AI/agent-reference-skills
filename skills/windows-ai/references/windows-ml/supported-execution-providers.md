# Windows ML execution providers

The set of execution providers included with, or dynamically downloadable for, the ONNX Runtime shipped in Windows ML.

## Signature / Usage

```text
Included with Windows ML's ONNX Runtime:
- CPU
- DirectML (legacy)
- Windows ML CG EP (experimental, Windows ML 2.9 experimental or later; deployed beside the app, not downloaded via ExecutionProviderCatalog)

Dynamically downloadable via ExecutionProviderCatalog (Windows 11 24H2 / build 26100+):
Windows ML 2.x:
- AMD GPU (AMD)
- NvTensorRtRtx (NVIDIA)
- OpenVINO (Intel)
- QNN (Qualcomm)
- VitisAI (AMD)
- WebGPU (Microsoft)
- MIGraphX (Deprecated) (AMD)
Windows ML 1.8.x:
- MIGraphX (AMD)
- NvTensorRtRtx (NVIDIA)
- OpenVINO (Intel)
- QNN (Qualcomm)
- VitisAI (AMD)
```

## Options / Props

### Execution providers

Windows ML 2.x (`Microsoft.WindowsAppSDK.ML` or `Microsoft.Windows.AI.MachineLearning` version `2.x`):

| Execution provider | EpName | Vendor |
|------|-------------|------|
| AMD GPU | `AMDGPUExecutionProvider` | AMD |
| NvTensorRtRtx | `NvTensorRtRtxExecutionProvider` | NVIDIA |
| OpenVINO | `OpenVINOExecutionProvider` | Intel |
| QNN | `QNNExecutionProvider` | Qualcomm |
| VitisAI | `VitisAIExecutionProvider` | AMD |
| WebGPU | `WebGpuExecutionProvider` | Microsoft |
| MIGraphX (Deprecated) | `MIGraphXExecutionProvider` | AMD |

Windows ML 1.8.x (`Microsoft.WindowsAppSDK.ML` version `1.8.x`):

| Execution provider | EpName | Vendor |
|------|-------------|------|
| MIGraphX | `MIGraphXExecutionProvider` | AMD |
| NvTensorRtRtx | `NvTensorRtRtxExecutionProvider` | NVIDIA |
| OpenVINO | `OpenVINOExecutionProvider` | Intel |
| QNN | `QNNExecutionProvider` | Qualcomm |
| VitisAI | `VitisAIExecutionProvider` | AMD |

### Per-EP requirements

| Execution provider | Requirements |
|------|-------------|
| AMD GPU | Minimum `Microsoft.Windows.AI.MachineLearning` version `2.5.96`; Adrenalin Edition 24.12.1 or later |
| NvTensorRtRtx | NVIDIA GeForce RTX 30XX and above with minimum recommended driver version 32.0.15.5585 + Cuda version 12.5 |
| OpenVINO | See [Intel Windows ML support](https://www.intel.com/content/www/us/en/developer/articles/guide/windows-ml-support.html) |
| QNN | Snapdragon(R) X Elite - X1Exxxxx and Snapdragon(R) X Plus - X1Pxxxxx: Qualcomm(R) Hexagon(TM) NPU with driver version 30.0.140.0 or later |
| VitisAI | Adrenalin Edition 25.6.3 or later with NPU driver version 32.00.0203.280 or later |
| WebGPU | Any DirectX 12-capable GPU with up-to-date drivers (roughly 11th-gen Intel integrated graphics or NVIDIA Turing-class and newer recommended) |
| MIGraphX (Deprecated) | AMD RDNA 3 or later GPU; AMD GPU driver version 25.10.13.09 or later; not supported for GenAI scenarios today |

### WebGPU EP detail

| Item | Value |
|------|-------------|
| EpName | `WebGpuExecutionProvider` |
| Package family name | `Microsoft.WinML.ONNX.WebGPU.EP.2` |
| Minimum `Microsoft.Windows.AI.MachineLearning` | `2.5.96` |
| Availability | Not available in Windows ML 1.8.x; included when you call `EnsureAndRegisterCertifiedAsync()` (Windows ML 2.5.96 and greater) |

| MSIX version | WebGPU EP release notes |
|------|-------------|
| 0.4.0.0 | `0.4.0` |
| 0.3.0.0 | `0.3.0` |
| 0.2.1.0 | `0.2.1` |
| 0.1.0.0 | `0.1.0` |

## Notes

- Windows ML CG EP (`WinMLCGExecutionProvider`, experimental, not supported for production): runs ONNX models on the GPU with the CGC backend while inference code stays on the ONNX Runtime API. Available in Windows ML 2.9 experimental or later (minimum `Microsoft.Windows.AI.MachineLearning` `2.9.42-experimental`), not in Windows ML 1.8.x. It needs a physical Direct3D 12 GPU (no software adapter) and a file-backed ONNX model. The package deploys `WinMLCGEp.dll` beside the app; register it with the snippet below. The docs recommend the Windows ML Runtime APIs with the CGC backend for most apps and suggest measuring both paths. CGC backend page: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/runtime/model-compilation-execution (not distilled in this skill). Sample: https://github.com/microsoft/WindowsML/tree/main/Samples/Runtime/interop/onnx-runtime-winmlcgep

```csharp
// Register the CG EP that the package deployed beside your app.
OrtEnv.Instance().RegisterExecutionProviderLibrary(
    "WinMLCGExecutionProvider", "WinMLCGEp.dll");
```

- Included providers: CPU and DirectML (legacy). All other providers are not included with Windows ML and are downloaded on demand.
- Source inconsistency: the sentence above says every provider other than CPU and DirectML is downloaded on demand, but the same official page states for the CG EP that "you don't download this provider through the `ExecutionProviderCatalog` APIs"; the `Microsoft.Windows.AI.MachineLearning` package deploys `WinMLCGEp.dll` beside your app. Treat the CG EP as the exception: it is not downloaded on demand (Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/supported-execution-providers, retrieved 2026-12-10).
- Dynamic download via `ExecutionProviderCatalog` is available on Windows 11 version 24H2 (build 26100) or greater, depending on device and driver compatibility.
- `MIGraphXExecutionProvider` is deprecated in Windows ML 2.x. AMD recommends transitioning to `AMDGPUExecutionProvider` for all AMD GPU devices. `MIGraphXExecutionProvider` will be retired from the Windows ML API interface with a new Windows ML major release.
- Starting with Windows ML 2.5.96, WebGPU EP is no longer experimental and is included when you call `EnsureAndRegisterCertifiedAsync()`; it is not available in Windows ML 1.8.x. See [WebGPU EP](./webgpu-ep.md).
- Per-EP documentation: AMD GPU https://github.com/onnxruntime/onnxruntime-ep-amdgpu; NvTensorRtRtx https://onnxruntime.ai/docs/execution-providers/TensorRTRTX-ExecutionProvider.html; OpenVINO https://onnxruntime.ai/docs/execution-providers/OpenVINO-ExecutionProvider.html; QNN https://onnxruntime.ai/docs/execution-providers/QNN-ExecutionProvider.html; VitisAI https://onnxruntime.ai/docs/execution-providers/Vitis-AI-ExecutionProvider.html; MIGraphX https://onnxruntime.ai/docs/execution-providers/MIGraphX-ExecutionProvider.html.
- Version and release history of every EP: [Windows ML Execution Provider Releases](https://github.com/microsoft/WindowsML/wiki/Windows-ML-Execution-Provider-Releases).
- Before your app uses an execution provider, read the corresponding license terms; see [Windows ML third-party notices](./third-party-notices.md).
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/supported-execution-providers (retrieved 2026-12-10; page updated 2026-12-08)

## Related

- [Accelerate AI models with Windows ML](./execution-providers-overview.md)
- [Windows ML third-party notices](./third-party-notices.md)
- [Accelerate AI models with Windows ML](./execution-providers-overview.md)
- [Install execution providers](./install-execution-providers.md)
- [Register execution providers](./register-execution-providers.md)
- [Bring your own execution providers](./bring-your-own-eps.md)
