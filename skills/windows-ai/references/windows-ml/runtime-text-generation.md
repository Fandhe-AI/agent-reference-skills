# Generate text with your own language model using Windows ML (experimental)

The Text Generation API (one of the Windows ML Task APIs) runs tokenization, autoregressive decoding, streaming and cancellation over your own language model, on top of the Windows ML Runtime API. In Windows ML 2.9 you can specify a model for the Task instead of building a pipeline.

## Signature / Usage

C# (set up the session; wrapper types are copied into your project):

```csharp
// Temporary: WinMLRuntime and the other wrapper types in the WinMLSamples.Runtime
// namespaces aren't in the Windows ML package yet. Copy the wrapper files from
// https://github.com/microsoft/WindowsML/tree/main/Samples/Runtime/shared/csharp
// into your project. A future update will include the C# APIs natively.
using WinMLSamples.Runtime;
using WinMLSamples.Runtime.Tasks;

// Create the runtime and an execution target (CPU here; GPU/NPU also available).
using WinMLRuntime runtime = WinMLRuntime.Create();
using ExecutionTarget target = runtime.CreateCpuExecutionTarget();

// Load your ONNX model and its tokenizer.
using Model model = runtime.LoadModelFromFile(@"C:\models\qwen2.5-0.5b-instruct\task_model.onnx");
using Tokenizer tokenizer = Tokenizer.CreateFromFile(@"C:\models\qwen2.5-0.5b-instruct\tokenizer.json");

// Find the model's token input and logits output by name.
uint tokenInputIndex;
uint outputIndex;
using (OrtModelSchema schema = model.As<OrtModelSchema>())
{
    tokenInputIndex = schema.FindInputIndex("input_ids");
    outputIndex = schema.FindOutputIndex("logits");
}

// Describe the model's KV-cache state pair, and build the pipeline.
using PipelineBuilder builder = runtime.CreatePipelineBuilder();
using Stage stage = builder.AddModelStage(model, target, "my-text-generation");
using (StatefulStageOptions stateful = stage.As<StatefulStageOptions>())
{
    stateful.AddStateTensorPair(1, 1);
    stateful.SequenceCapacityHint = 128;
}

stage.RequestOutput(outputIndex);
using Pipeline pipeline = builder.Build();

// Configure the Task with the pipeline, the token input, the logits output,
// and the stage that owns the state.
using WinMLTasks tasks = WinMLTasks.Create(runtime);
using TextGenerationTask task = tasks.TextGeneration.CreateTextGenerationTask(tokenizer);
using TextGenerationOptions options = tasks.TextGeneration.CreateTextGenerationOptions(64);
using TextGenerationConfiguration configuration =
    tasks.TextGeneration.CreateTextGenerationConfiguration();
configuration.Mode = TextGenerationConfigurationMode.Unified;
configuration.SetPipeline(TextGenerationPipelinePhase.Unified, pipeline);
configuration.SetTokenInput(TextGenerationPipelinePhase.Unified, stage, tokenInputIndex);
configuration.SetOutput(
    TextGenerationPipelinePhase.Unified, stage, outputIndex, TextGenerationOutputKind.Logits);
configuration.SetStateOwnerStage(stage);
configuration.SetTokenTarget(target);
configuration.SetTokenizer(tokenizer);
configuration.Validate();

// A TextGenerator keeps the session on a thread of its own, because a session
// belongs to the thread that created it, and streams tokens as IAsyncEnumerable<T>.
await using TextGenerator generator = await TextGenerator.CreateAsync(tasks, task, configuration);
```

C# (stream generated text):

```csharp
// Cancelling the token stops generation in the Runtime.
CancellationTokenSource cancellation = new();

// Read generated text one fragment at a time until the stream completes.
await foreach (TextGenerationUpdate update in
    generator.GenerateTextAsync("The sky is often", options, cancellation.Token))
{
    Console.Write(update.Text);
}

// The result is the authoritative text, token counts, and finish reason.
TextGenerationResult result = generator.LastResult!;
Console.WriteLine($"\nTokens: prompt={result.PromptTokenCount} generated={result.GetTokenIds().Length}");
Console.WriteLine($"Finished because: {result.FinishReason}");

// Closing the session reports a failure that disposing it would not.
await generator.CloseAsync();
```

C++ (set up the session):

```cpp
// Create the runtime and an execution target (CPU here; GPU/NPU also available).
ComPtr<IWinMLRuntime> runtime;
THROW_IF_FAILED(WinMLCreateRuntime(IID_PPV_ARGS(runtime.GetAddressOf())));
ComPtr<IWinMLExecutionTarget> target;
THROW_IF_FAILED(runtime->CreateCpuExecutionTarget(target.GetAddressOf()));

// Load your ONNX model and its tokenizer.
ComPtr<IWinMLModel> model;
THROW_IF_FAILED(runtime->LoadModelFromFile(
    L"C:\\models\\qwen2.5-0.5b-instruct\\task_model.onnx",
    nullptr,
    model.GetAddressOf()));
ComPtr<IWinMLTokenizer> tokenizer;
THROW_IF_FAILED(WinMLCreateTokenizerFromFile(
    L"C:\\models\\qwen2.5-0.5b-instruct\\tokenizer.json",
    tokenizer.GetAddressOf()));

// Describe the model's token input, logits output, and KV-cache state pair.
winml::tasks::text_generation::onnx::StateTensorPair stateTensorPairs[] = {{1, 1}};
winml::tasks::text_generation::Options options;
options.values = winml::tasks::MakeTextGenerationOptions(/* maxNewTokens */ 64);

winml::tasks::text_generation::onnx::BuildTextGenerationArguments arguments;
arguments.runtime = runtime.Get();
arguments.model = model.Get();
arguments.target = target.Get();
arguments.tokenizer = tokenizer.Get();
arguments.tokenInputName = L"input_ids";
arguments.outputName = L"logits";
arguments.debugName = L"my-text-generation";
arguments.stateTensorPairs = stateTensorPairs;
arguments.sequenceCapacityHint = 128;
arguments.outputKind = WINML_TEXT_GENERATION_OUTPUT_KIND_LOGITS;
arguments.eosPolicy = WINML_TEXT_GENERATION_EOS_POLICY_TOKENIZER_DEFAULT;
arguments.options = &options;

winml::tasks::text_generation::TextGeneration textGeneration;
THROW_IF_FAILED(winml::tasks::text_generation::onnx::BuildTextGeneration(
    arguments, textGeneration));
```

C++ (stream generated text):

```cpp
ComPtr<IWinMLCancellationSource> cancellation;
THROW_IF_FAILED(textGeneration.tasks->CreateCancellationSource(
    cancellation.GetAddressOf()));

ComPtr<IWinMLTextGenerationPullStream> stream;
THROW_IF_FAILED(textGeneration.session->GenerateText(
    L"The sky is often",
    textGeneration.options.Get(),
    cancellation.Get(),
    stream.GetAddressOf()));

// Pull generated text one fragment at a time until the stream completes.
WINML_TEXT_GENERATION_READ_STATUS status{};
UINT32 tokenId = 0;
LPCWSTR fragment = nullptr;
while (SUCCEEDED(stream->ReadNext(&status, &tokenId, &fragment)) &&
    status == WINML_TEXT_GENERATION_READ_STATUS_UPDATE)
{
    std::wprintf(L"%ls", fragment);
}

// The terminal result is the authoritative text, token counts, and finish reason.
ComPtr<IWinMLTextGenerationResult> result;
THROW_IF_FAILED(stream->GetResult(result.GetAddressOf()));
```

## Options / Props

| Model format | Requirements |
| --- | --- |
| SafeTensors checkpoint folder or GGUF file | By default Windows ML compiles the model for the GPU with the CGC backend. Start with the recommended models (Llama-3.2-1B-Instruct, Qwen 3.0 0.6B, Gemma 3 1B It, Phi-3.5-mini-instruct, Qwen2.5-0.5B-Instruct (the samples' model), Qwen3.8-27B (NVIDIA GPUs only)); other dense decoder models might work but aren't validated. An unsupported model fails with `HRESULT_FROM_WIN32(ERROR_NOT_SUPPORTED)`. To run a GGUF file on llama.cpp instead, load it with `IWinMLLlamaModelLoader` before you specify it for the Task. The tokenizer comes from the model's files. |
| ONNX (`.onnx`) / ORT (`.ort`) in a pipeline you build | Run through ONNX Runtime. Must expose a token-ID input, a logits output, and one fixed-capacity state tensor pair holding the KV cache and sequence position. Separate tokenizer source required (for example `tokenizer.json`). |

The completed result reports the full generated text and token IDs, prompt and generated-token counts, and a finish reason (end-of-sequence token, stop token, requested token limit, sequence capacity, cancellation, or error).

## Notes

- Experimental and **not supported** for production use; apps trying it should not be published to the Microsoft Store. Available in C++ and Python; C# is supported through a temporary wrapper copied into your project (see [Set up a project](./runtime-get-started.md)).
- Windows doesn't ship a model for this API; you choose, package, and distribute the model with your app.
- In Windows ML 2.9, specifying a model for the Task is the shortest path (no pipeline, no tokenizer; see https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/tasks/choose-model-path, not distilled in this skill). The code above is the alternative: you create the Runtime objects (model, execution target, pipeline) and pass them to the session. That path doesn't hide hardware placement; it only removes the need to write your own token loop.
- Samples validate the ONNX contract against the Qwen2.5-0.5B-Instruct family, exported with a Task-specific graph packing KV cache and sequence position into one state pair. Other decoder-only models with the same token input, logits output, and state contract should also work.
- Speculative decoding is off by default. Select a method in the speculative options before you validate the configuration: `PROMPT_LOOKUP`, `MODEL`, or `DRAFT_MODEL`. Which methods a model supports depends on how you loaded it. The terminal result reports the effective method and the drafted and accepted token counts. With greedy decoding the text stays the same, apart from a rare near tie between two tokens.
- Native API: `WinMLTasks.h` and `winml/tasks/text_generation/TextGeneration.hpp`; Python: `windowsml.tasks` with `windowsml.runtime`; C#: CsWin32 bindings through the copied wrapper. The Windows ML samples include C++, C#, and Python text-generation samples.
- For on-device generation with a Microsoft-managed model, use the ready-to-use local LLMs instead ([local-llms](../ai-apis/local-llms.md)). Chat completion (https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/tasks/chat-completion) is a separate Task API page not distilled in this skill.
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/runtime/text-generation (retrieved 2026-12-10; page updated 2026-11-18)

## Related

- [Windows ML Runtime API overview](./runtime-overview.md)
- [Windows ML Runtime API concepts](./runtime-concepts.md)
- [Recognize speech with your own Whisper model](./runtime-speech-recognition.md)
