# Windows ML samples

Samples for using Windows ML across languages/frameworks, plus ready-to-use model samples for common AI scenarios (LLMs, image generation/classification/detection, embeddings, pose/face detection, audio transcription) explorable via the AI Dev Gallery.

## Options / Props

| Language | Framework | Packaging type | Dependency type |
|------|------|------|------|
| C# | Console | Unpackaged | Framework-dependent |
| C# | WPF | Unpackaged | Framework-dependent |
| C# | WinUI | MSIX | Framework-dependent |
| C# | WinForms | Unpackaged | Framework-dependent |
| C++ WinRT | Console | DLL w/ separate EXE | Framework-dependent |
| C++ WinRT | Console | Unpackaged | Self-contained |
| C++ WinRT | Console | MSIX | Framework-dependent |
| C++ CMake | Console | Unpackaged | Self-contained |
| Python | Console | Unpackaged | Framework-dependent |

## Notes

- The AI Dev Gallery is the easiest way to explore samples: interactive demos, full source code per scenario, and one-click export to a Visual Studio project.
- Framework integration samples live in the `WindowsML` folder of the `microsoft/WindowsAppSDK-Samples` GitHub repository.
- Model samples span scenarios: LLM text generation and multi-modal, text embedding, image generation/classification/object detection/segmentation, human pose detection, street segmentation, face detection, and audio transcription — each with CPU/GPU/NPU hardware support and model size noted per model.

- Runtime and Task API samples (experimental, https://github.com/microsoft/WindowsML): native C++, C#, and Python examples for the lower-level Runtime API and the higher-level Task APIs (the C# samples use a wrapper you copy into your project).

| Samples | What they show |
|------|------|
| Runtime | Load ONNX models, choose CPU, GPU, or NPU targets, build pipelines, and compile models, in C++ and Python. C# samples cover image classification and a language model. |
| Tasks that take a model | Load published weights, an exported model described as a composition, or a GGUF file that llama.cpp runs, and use it for text generation, speech recognition, and typed decisions. |
| Tasks | Text generation, chat completion, speech recognition, and task composition over application-built pipelines, including a C# chat completion sample. |
| ONNX Runtime CG EP | Use the ONNX Runtime API directly with the Windows ML CG EP and an application-owned compilation cache; requires a physical Direct3D 12 GPU. |

- Which to use: Runtime samples when you need to control each model stage or tensor operation; Task samples when you want the API to coordinate a supported ML workflow (Task APIs overview: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/tasks/overview, not distilled in this skill).
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/samples (retrieved 2026-12-10; page updated 2026-11-18)

## Related

- [Windows ML walkthrough](./tutorial.md)
- [Get started with Windows ML](./get-started.md)
- [API reference](./api-reference.md)
