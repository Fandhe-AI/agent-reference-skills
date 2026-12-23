# Choose how a Task runs your model (experimental)

The call that loads the model decides which engine runs it. Windows ML never moves a model between paths, so a model that a path doesn't support fails instead of falling back.

## Signature / Usage

Run published weights (C#, then C++):

```csharp
// Temporary: WinMLRuntime and the other wrapper types in the WinMLSamples.Runtime
// namespaces aren't in the Windows ML package yet. Copy the wrapper files from
// https://github.com/microsoft/WindowsML/tree/main/Samples/Runtime/shared/csharp
// into your project. A future update will include the C# APIs natively.
using WinMLSamples.Runtime;
using WinMLSamples.Runtime.Tasks;

using WinMLRuntime runtime = WinMLRuntime.Create();
using ExecutionTarget target = runtime.CreateExecutionTarget(
    ExecutionTargetKind.Gpu, ExecutionTargetPreference.Performance);

// A checkpoint folder loads with LoadModelFromPath; a single GGUF file
// loads with LoadModelFromFile.
using Model model = runtime.LoadModelFromPath(@"C:\models\qwen2.5-0.5b-instruct");

using WinMLTasks tasks = WinMLTasks.Create(runtime);
using TextGenerationConfiguration configuration =
    tasks.TextGeneration.CreateTextGenerationConfiguration();

// No SetTokenizer: SetModel creates the model's own tokenizer from its files.
using (ModelTextGenerationConfiguration modelConfiguration =
    configuration.As<ModelTextGenerationConfiguration>())
{
    modelConfiguration.SetModel(target, model, new TextGenerationModelOptions());
}

// The Task must use the configuration's tokenizer.
using Tokenizer tokenizer = configuration.GetTokenizer();
using TextGenerationTask task = tasks.TextGeneration.CreateTextGenerationTask(tokenizer);

// A TextGenerator keeps the session on a thread of its own and streams tokens.
await using TextGenerator generator = await TextGenerator.CreateAsync(tasks, task, configuration);

// Stream a reply from the generator.
```

```cpp
ComPtr<IWinMLRuntime> runtime;
THROW_IF_FAILED(WinMLCreateRuntime(IID_PPV_ARGS(runtime.GetAddressOf())));
ComPtr<IWinMLExecutionTarget> target;
THROW_IF_FAILED(runtime->CreateExecutionTarget(
    WINML_EXECUTION_TARGET_KIND_GPU,
    WINML_EXECUTION_TARGET_PREFERENCE_PERFORMANCE,
    target.GetAddressOf()));

// A checkpoint folder loads with LoadModelFromPath; a single GGUF file
// loads with LoadModelFromFile.
ComPtr<IWinMLModel> model;
THROW_IF_FAILED(runtime->LoadModelFromPath(
    L"C:\\models\\qwen2.5-0.5b-instruct", nullptr, model.GetAddressOf()));

ComPtr<IWinMLTasks> tasks;
THROW_IF_FAILED(WinMLCreateTasks(runtime.Get(), IID_PPV_ARGS(tasks.GetAddressOf())));
ComPtr<IWinMLTextGenerationTaskFactory> factory;
THROW_IF_FAILED(tasks.As(&factory));
ComPtr<IWinMLTextGenerationConfiguration> configuration;
THROW_IF_FAILED(factory->CreateTextGenerationConfiguration(configuration.GetAddressOf()));

// No SetTokenizer: SetModel creates the model's own tokenizer from its files.
ComPtr<IWinMLModelTextGenerationConfiguration> modelConfiguration;
THROW_IF_FAILED(configuration.As(&modelConfiguration));
// SetModel takes model options; zero-initialized options select the defaults.
WINML_TEXT_GENERATION_MODEL_OPTIONS modelOptions{};
THROW_IF_FAILED(modelConfiguration->SetModel(target.Get(), model.Get(), &modelOptions));

// The Task must use the configuration's tokenizer.
ComPtr<IWinMLTokenizer> tokenizer;
THROW_IF_FAILED(configuration->GetTokenizer(tokenizer.GetAddressOf()));
ComPtr<IWinMLTextGenerationTask> task;
THROW_IF_FAILED(factory->CreateTextGenerationTask(
    tokenizer.Get(), WINML_TEXT_GENERATION_EOS_POLICY_TOKENIZER_DEFAULT, 0, nullptr,
    task.GetAddressOf()));
ComPtr<IWinMLTextGenerationSession> session;
THROW_IF_FAILED(task->CreateSession(configuration.Get(), session.GetAddressOf()));

// Stream a reply from the session.
```

Python:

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

### Load call to execution path

| Load call | Model | How the Task runs it |
| --- | --- | --- |
| `LoadModelFromPath` | Checkpoint folder with `config.json` (such as Hugging Face safetensors) | Compiled into programs for the [CGC backend](./cgc-backend.md) on the picked GPU target. |
| `LoadModelFromFile` or `LoadModelFromPath` | GGUF file | CGC backend, not llama.cpp. Unsupported architecture or weight types fail with `HRESULT_FROM_WIN32(ERROR_NOT_SUPPORTED)`. |
| `IWinMLLlamaModelLoader::LoadModelFromFile` | GGUF file | llama.cpp, text generation only. |
| `LoadModelFromFile` per exported graph, then `SetComposition` | Exported `.onnx` graphs, CGC artifacts, or a GGUF decoder | Each graph runs on its pipeline backend as described. |

This table is about passing a model to a Task; a Runtime pipeline built with `AddModelStage` doesn't take GGUF models.

### Speculative decoding (text generation from published weights)

| Method | Draft model | Behavior |
| --- | --- | --- |
| `NONE` | None | Sequential decoding. |
| `MODEL` | Optional | Drafts with a companion drafter (such as a DFlash 2 checkpoint) loaded as the draft model; without one, uses the model's multi-token prediction layers. |
| `PROMPT_LOOKUP` | None | Drafts tokens that followed an earlier occurrence of the end of the sequence. |
| `DRAFT_MODEL` | Required for llama.cpp | A separate smaller model. Published weights don't support it. |

With greedy decoding the text stays the same apart from a rare near tie between two tokens. Windows ML never looks for a draft model on its own; a configuration can report whether a method is supported before a session, and the terminal result reports drafted and accepted token counts.

## Notes

- **Experimental**, not supported for production use; requires Windows ML 2.9 experimental or later.
- Text generation from published weights supports dense decoder models as unquantized safetensors folders or GGUF files; models outside the [validated list](./cgc-backend.md) aren't validated yet.
- Binding: in C++ query the configuration for `IWinMLModelTextGenerationConfiguration` and call `SetModel`. Call `SetLogicalCapacity` after `SetModel` to bound the sequence length (smaller uses less GPU memory; without it the model default applies).
- Exported graphs: load each with `LoadModelFromFile`, set the tokenizer with `SetTokenizer`, and describe inputs, outputs, and state with `SetComposition`.

### Cache compiled programs

- Set `compiledProgramDirectory` in the model options (`--program-cache` in the samples) to reuse compiled programs in later processes.
- By default only the programs are kept (a few MB per model). `WINML_COMPILED_PROGRAM_STORAGE_PROGRAMS_AND_WEIGHTS` (`--cache-weights`) also keeps prepared weights: faster warm start, but each program keeps its own copy, so the cache can take several times the model size.
- A model that can't reuse compiled programs (such as a Whisper checkpoint) refuses the directory with `ERROR_NOT_SUPPORTED`.

### llama.cpp engine

- Query the runtime for `IWinMLLlamaModelLoader` (`Runtime.load_llama_model` in Python), load the model and optionally a smaller draft model (same tokenizer, same loader), then call `SetModel`, passing the draft model in the model options and selecting the `DRAFT_MODEL` speculative method (the tokenizer is read from the GGUF file).
- The backend is app-local. Without the payload `SetModel` succeeds but the first `CreateSession` fails with `HRESULT_FROM_WIN32(ERROR_FILE_NOT_FOUND)`. C++: reference NuGet `Microsoft.Windows.AI.MachineLearning.LibLlama.Core` (experimental channel in 2.9, llama.cpp build 11847). Python: install `windowsml-llama-core` `2.9.42a0`, matching the `windowsml` wheel.
- The package has only a CPU backend. For GPU, build a ggml backend (such as CUDA or Vulkan) for the same llama.cpp build and backend API version and place it next to the app; without it `CreateSession` for a GPU target fails with `HRESULT_FROM_WIN32(ERROR_NOT_SUPPORTED)`. Rebuild it after updating the package.
- GGUF files using the `W3_G32` tensor type of earlier Windows ML releases no longer load; requantize with a standard llama.cpp type.
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/tasks/choose-model-path (retrieved 2026-12-23; page updated 2026-11-20)

## Related

- [Task APIs overview](./tasks-overview.md)
- [CGC backend](./cgc-backend.md)
- [Text generation](./runtime-text-generation.md)
