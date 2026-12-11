# Recognize speech with your own model using Windows ML (experimental)

The Speech Recognition API (one of the Windows ML Task APIs) runs the transcription loop, streaming and cancellation over your own speech model, on top of the Windows ML Runtime API. In Windows ML 2.9 you can load a checkpoint folder (Whisper, Nemotron) or compose Whisper encoder/decoder pipelines yourself.

## Signature / Usage

Checkpoint folder (Windows ML 2.9), C#:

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
using Model model = runtime.LoadModelFromPath(@"C:\models\whisper-tiny");
using Tokenizer tokenizer = Tokenizer.CreateFromFile(@"C:\models\whisper-tiny\tokenizer.json");

using WinMLTasks tasks = WinMLTasks.Create(runtime);
using AutomaticSpeechRecognitionTask task =
    tasks.AutomaticSpeechRecognition.CreateAutomaticSpeechRecognitionTask(tokenizer);

// Bind the model to the configuration on the GPU target.
using SpeechRecognitionConfiguration configuration = task.CreateConfiguration();
using (ModelSpeechRecognitionConfiguration modelConfiguration =
    configuration.As<ModelSpeechRecognitionConfiguration>())
{
    modelConfiguration.SetModel(target, model);
}

// Without a language, the model's default applies.
configuration.Language = "en";
configuration.Mode = SpeechRecognitionMode.Transcribe;
configuration.Validate();

// A SpeechRecognizer keeps the session on a thread of its own and streams the transcript.
await using SpeechRecognizer recognizer =
    await SpeechRecognizer.CreateAsync(tasks, task, configuration);
```

Checkpoint folder (Windows ML 2.9), C++:

```cpp
ComPtr<IWinMLRuntime> runtime;
THROW_IF_FAILED(WinMLCreateRuntime(IID_PPV_ARGS(runtime.GetAddressOf())));
ComPtr<IWinMLExecutionTarget> target;
THROW_IF_FAILED(runtime->CreateExecutionTarget(
    WINML_EXECUTION_TARGET_KIND_GPU,
    WINML_EXECUTION_TARGET_PREFERENCE_PERFORMANCE,
    target.GetAddressOf()));

ComPtr<IWinMLModel> model;
THROW_IF_FAILED(runtime->LoadModelFromPath(
    L"C:\\models\\whisper-tiny", nullptr, model.GetAddressOf()));
ComPtr<IWinMLTokenizer> tokenizer;
THROW_IF_FAILED(WinMLCreateTokenizerFromFile(
    L"C:\\models\\whisper-tiny\\tokenizer.json", tokenizer.GetAddressOf()));

ComPtr<IWinMLTasks> tasks;
THROW_IF_FAILED(WinMLCreateTasks(runtime.Get(), IID_PPV_ARGS(tasks.GetAddressOf())));
ComPtr<IWinMLAutomaticSpeechRecognitionTaskFactory> factory;
THROW_IF_FAILED(tasks.As(&factory));
ComPtr<IWinMLAutomaticSpeechRecognitionTask> task;
THROW_IF_FAILED(factory->CreateAutomaticSpeechRecognitionTask(
    tokenizer.Get(), task.GetAddressOf()));

// Bind the model to the configuration on the GPU target.
ComPtr<IWinMLAutomaticSpeechRecognitionConfiguration> configuration;
THROW_IF_FAILED(task->CreateConfiguration(configuration.GetAddressOf()));
ComPtr<IWinMLModelAutomaticSpeechRecognitionConfiguration> modelConfiguration;
THROW_IF_FAILED(configuration.As(&modelConfiguration));
THROW_IF_FAILED(modelConfiguration->SetModel(target.Get(), model.Get(), nullptr));

// Without a language, the model's default applies.
THROW_IF_FAILED(configuration->SetLanguage(L"en"));
THROW_IF_FAILED(configuration->SetMode(WINML_AUTOMATIC_SPEECH_RECOGNITION_MODE_TRANSCRIBE));
THROW_IF_FAILED(configuration->Validate());

ComPtr<IWinMLAutomaticSpeechRecognitionSession> session;
THROW_IF_FAILED(task->CreateSession(configuration.Get(), session.GetAddressOf()));
```

Whisper encoder/decoder pipelines, C#:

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

// Load the Whisper encoder as its own single-stage pipeline.
using Model encoderModel = runtime.LoadModelFromFile(@"C:\models\whisper\encoder_model.onnx");
using PipelineBuilder encoderBuilder = runtime.CreatePipelineBuilder();
using Stage encoderStage = encoderBuilder.AddModelStage(encoderModel, target, "whisper-encoder");
using Pipeline encoderPipeline = encoderBuilder.Build();

// Load the Whisper decoder the same way.
using Model decoderModel = runtime.LoadModelFromFile(@"C:\models\whisper\decoder_model.onnx");
using PipelineBuilder decoderBuilder = runtime.CreatePipelineBuilder();
using Stage decoderStage = decoderBuilder.AddModelStage(decoderModel, target, "whisper-decoder");
using Pipeline decoderPipeline = decoderBuilder.Build();

using Tokenizer tokenizer = Tokenizer.CreateFromFile(@"C:\models\whisper\tokenizer.json");

// Compose the encoder/decoder pipelines and tokenizer into a session.
using WinMLTasks tasks = WinMLTasks.Create(runtime);
using AutomaticSpeechRecognitionTask task =
    tasks.AutomaticSpeechRecognition.CreateAutomaticSpeechRecognitionTask(tokenizer);
using SpeechRecognitionConfiguration configuration = task.CreateConfiguration();
using (EncoderDecoderSpeechRecognitionConfiguration whisper =
    configuration.As<EncoderDecoderSpeechRecognitionConfiguration>())
{
    whisper.SetBindings(new EncoderDecoderSpeechRecognitionBindings
    {
        EncoderPipeline = encoderPipeline,
        EncoderStage = encoderStage,
        DecoderPipeline = decoderPipeline,
        DecoderStage = decoderStage,
        TensorTarget = target,
    });
}

configuration.Validate();

// A SpeechRecognizer keeps the session on a thread of its own and streams the transcript.
await using SpeechRecognizer recognizer =
    await SpeechRecognizer.CreateAsync(tasks, task, configuration);
```

Whisper encoder/decoder pipelines, C++:

```cpp
// Create the runtime and an execution target (CPU here; GPU/NPU also available).
ComPtr<IWinMLRuntime> runtime;
THROW_IF_FAILED(WinMLCreateRuntime(IID_PPV_ARGS(runtime.GetAddressOf())));
ComPtr<IWinMLExecutionTarget> target;
THROW_IF_FAILED(runtime->CreateCpuExecutionTarget(target.GetAddressOf()));

// Load the Whisper encoder as its own single-stage pipeline.
ComPtr<IWinMLModel> encoderModel;
THROW_IF_FAILED(runtime->LoadModelFromFile(
    L"C:\\models\\whisper\\encoder_model.onnx", nullptr, encoderModel.GetAddressOf()));
ComPtr<IWinMLPipelineBuilder> encoderBuilder;
THROW_IF_FAILED(runtime->CreatePipelineBuilder(encoderBuilder.GetAddressOf()));
ComPtr<IWinMLStage> encoderStage;
THROW_IF_FAILED(encoderBuilder->AddModelStage(
    encoderModel.Get(), target.Get(), L"whisper-encoder", encoderStage.GetAddressOf()));
ComPtr<IWinMLPipeline> encoderPipeline;
THROW_IF_FAILED(encoderBuilder->Build(encoderPipeline.GetAddressOf()));

// Load the Whisper decoder the same way.
ComPtr<IWinMLModel> decoderModel;
THROW_IF_FAILED(runtime->LoadModelFromFile(
    L"C:\\models\\whisper\\decoder_model.onnx", nullptr, decoderModel.GetAddressOf()));
ComPtr<IWinMLPipelineBuilder> decoderBuilder;
THROW_IF_FAILED(runtime->CreatePipelineBuilder(decoderBuilder.GetAddressOf()));
ComPtr<IWinMLStage> decoderStage;
THROW_IF_FAILED(decoderBuilder->AddModelStage(
    decoderModel.Get(), target.Get(), L"whisper-decoder", decoderStage.GetAddressOf()));
ComPtr<IWinMLPipeline> decoderPipeline;
THROW_IF_FAILED(decoderBuilder->Build(decoderPipeline.GetAddressOf()));

ComPtr<IWinMLTokenizer> tokenizer;
THROW_IF_FAILED(WinMLCreateTokenizerFromFile(
    L"C:\\models\\whisper\\tokenizer.json", tokenizer.GetAddressOf()));

// Compose the encoder/decoder pipelines and tokenizer into a session.
const winml::tasks::speech::asr::AutomaticSpeechRecognitionArguments arguments{
    runtime.Get(),
    tokenizer.Get(),
    {
        encoderPipeline.Get(),
        encoderStage.Get(),
        decoderPipeline.Get(),
        decoderStage.Get(),
        target.Get(),
    },
};
winml::tasks::speech::asr::AutomaticSpeechRecognition speechRecognition;
THROW_IF_FAILED(winml::tasks::speech::asr::BuildAutomaticSpeechRecognition(
    arguments, speechRecognition));
```

Transcribe (call `TranscribeWaveform`, then pull fragments until the stream completes), C#:

```csharp
// Cancelling the token stops transcription in the Runtime.
CancellationTokenSource cancellation = new();

// Read transcript text one fragment at a time until the stream completes.
await foreach (SpeechRecognitionUpdate update in
    recognizer.TranscribeWaveformAsync(waveform, waveformMetadata, cancellation.Token))
{
    Console.Write(update.Text);
}

// The outcome is the authoritative transcript and finish reason.
SpeechRecognitionOutcome outcome = recognizer.LastOutcome!;
Console.WriteLine($"\nFinished because: {outcome.FinishReason}");

// Closing the session reports a failure that disposing it would not.
await recognizer.CloseAsync();
```

Transcribe, C++:

```cpp
ComPtr<IWinMLCancellationSource> cancellation;
THROW_IF_FAILED(speechRecognition.tasks->CreateCancellationSource(
    cancellation.GetAddressOf()));

ComPtr<IWinMLAutomaticSpeechRecognitionPullStream> stream;
THROW_IF_FAILED(speechRecognition.session->TranscribeWaveform(
    waveform.Get(),
    &waveformMetadata,
    cancellation.Get(),
    stream.GetAddressOf()));

// Pull transcript text one fragment at a time until the stream completes.
WINML_AUTOMATIC_SPEECH_RECOGNITION_READ_STATUS status{};
LPCWSTR fragment = nullptr;
while (SUCCEEDED(stream->ReadNext(&status, &fragment)) &&
    status == WINML_AUTOMATIC_SPEECH_RECOGNITION_READ_STATUS_UPDATE)
{
    std::wprintf(L"%ls", fragment);
}

// The terminal result is the authoritative transcript and finish reason.
ComPtr<IWinMLAutomaticSpeechRecognitionResult> result;
THROW_IF_FAILED(stream->GetResult(result.GetAddressOf()));
```

## Options / Props

| Model path | Requirements |
| --- | --- |
| Checkpoint folder (Windows ML 2.9) | Published speech model folder (such as Whisper or Nemotron) loaded with `LoadModelFromPath` and `SetModel` with a GPU execution target; compiled with the CGC backend. Needs `config.json`, weights in `model.safetensors` (or `model.safetensors.index.json` with every shard it names), and tokenizer files such as `tokenizer.json` and `tokenizer_config.json`; a Whisper folder also needs `generation_config.json` unless `config.json` holds `no_timestamps_token_id`. Pass the tokenizer explicitly. |
| Whisper pipelines you build | Whisper encoder/decoder architecture: ONNX `encoder_model.onnx` and `decoder_model.onnx` (run through ONNX Runtime) plus a tokenizer file. |

Recommended speech models for the CGC backend: Whisper Medium, Whisper tiny (the samples' model), and Nemotron 3.5 ASR Streaming 0.6B. Other speech models aren't validated yet.

Configuration: language (model-dependent; without one the model's default applies), mode (`TRANSCRIBE` default, writes text in the spoken language; `TRANSLATE` writes English text), and predictions (opt-in provisional text that later recognition might revise; off by default).

## Notes

- Experimental and **not supported** for production use; apps trying it should not be published to the Microsoft Store. Available in C++ and Python; C# is supported through a temporary wrapper copied into your project (see [Set up a project](./runtime-get-started.md)).
- Windows doesn't ship a model for this API; you choose, package, and distribute the model with your app. For on-device speech-to-text with a Microsoft-managed model, use the ready-to-use Speech Recognition API instead ([speech-recognition-model](../ai-apis/speech-recognition-model.md)).
- A model that Windows ML doesn't support fails with `HRESULT_FROM_WIN32(ERROR_NOT_SUPPORTED)`. Unlike text generation, speech recognition takes the tokenizer explicitly.
- Checkpoint-folder sessions accept mono waveforms at the model's sample rate, or at a rate from 8,000 through 48,000 Hz when the model converts its input. The input tensor holds mono floating-point PCM samples plus sample-rate and valid-length metadata (`waveform` / `waveformMetadata` come from your own audio-loading code; in C#, `target.AudioTensorFactory` creates audio tensors).
- Live input: a model that accepts audio as your app records it, such as a streaming model like Nemotron, exposes a live session (`IWinMLAutomaticSpeechRecognitionLiveSession`). Start live input, write audio chunks with `WriteChunk` (it reports whether the Task accepted the chunk; bounded backpressure), and read transcript fragments as the model commits them. Query the session for the live interface to test support; a fixed-window model such as Whisper doesn't expose it.
- In Windows ML 2.9, sessions created from a checkpoint folder transcribe only, so `TRANSLATE` fails `CreateSession` with `HRESULT_FROM_WIN32(ERROR_NOT_SUPPORTED)`. The encoder-decoder composition translates when its tokenizer maps `<|translate|>` to identifier 50358. Fixed-window models and the encoder-decoder composition report no predictions; without predictions each update delivers a segment's text as the model commits it and every segment after the first starts with one space, so fragments concatenate into the transcript.
- Migration (Windows ML 2.7 to 2.9): the Whisper-specific speech recognition names (the Whisper configuration and input interfaces) are now encoder-decoder names with the same interface IDs. The Python projection no longer includes `whisper_bindings`, `transcribe_whisper_log_mel`, or `WhisperAutomaticSpeechRecognitionBindings`. Code that implements `IWinMLAutomaticSpeechRecognitionConfiguration` must be rebuilt because the interface gained language, mode, and prediction methods.
- The completed result reports the full transcript and a finish reason (end-of-transcript token, cancellation, or error).
- Native API: `WinMLTasks.h` and `winml/tasks/speech/asr/WhisperAutomaticSpeechRecognition.hpp`; Python: `windowsml.tasks` with `windowsml.runtime`; C#: CsWin32 bindings via the copied wrapper. The Windows ML samples include C++, C#, and Python speech recognition samples. Task model-path page (https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/tasks/choose-model-path) is not distilled in this skill.
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/runtime/speech-recognition (retrieved 2026-12-10; page updated 2026-11-18)

## Related

- [Windows ML Runtime API overview](./runtime-overview.md)
- [Generate text with your own language model](./runtime-text-generation.md)
