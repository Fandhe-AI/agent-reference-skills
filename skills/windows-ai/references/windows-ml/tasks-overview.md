# Task APIs overview (experimental)

The Windows ML Task APIs run common AI tasks over a model your app supplies, handling tokenization, decoding, streaming, and cancellation. Windows doesn't ship a model for these APIs; you choose, package, and distribute it.

## Signature / Usage

Specify a model for a Task instead of building a pipeline:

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

| Task | What it does | Page |
| --- | --- | --- |
| Text generation | Token loop over a language model with sampling, streaming, cancellation, optional speculative decoding. | [Text generation](./runtime-text-generation.md) |
| Chat completion | Applies the model's chat template to a list of messages and streams the reply. | [Chat completion](./tasks-chat-completion.md) |
| Speech recognition | Transcribes audio and streams the transcript. | [Speech recognition](./runtime-speech-recognition.md) |
| Decision | Probability for each option of a typed question about a text; generates no text. | [Decision](./tasks-decision.md) |

How the app loads the model decides how Windows ML runs it. Windows ML doesn't choose among engines and never falls back from one to another.

| If you have | Your app | Windows ML |
| --- | --- | --- |
| Published weights (checkpoint folder or GGUF file) | Loads the weights and calls `SetModel`. | Compiles for the GPU with the [CGC backend](./cgc-backend.md) and creates the tokenizer from the model's files. The model must be supported. |
| Graphs you exported yourself | Loads the graphs, sets a tokenizer, calls `SetComposition`. | Runs each graph on its pipeline backend, composed as described. |
| A GGUF file for llama.cpp | Loads it with `IWinMLLlamaModelLoader` and calls `SetModel`. | Runs it on llama.cpp, text generation only (models CGC doesn't support, or speculative decoding with a draft model). |

## Notes

- **Experimental**, not supported for production use; apps using these APIs shouldn't be published to the Microsoft Store.
- Requires Windows ML 2.9 experimental or later to specify a model for a Task; changing only the package version number doesn't enable it.
- CGC models need a GPU with Direct3D 12 and run on the GPU only, with no CPU fallback; use the [validated models](./cgc-backend.md).
- Languages: C++, C#, Python. C# needs a temporary wrapper copied into the project (see [Runtime API get started](./runtime-get-started.md)).
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/tasks/overview (retrieved 2026-12-23; page updated 2026-11-18)

## Related

- [Choose how a Task runs your model](./tasks-choose-model-path.md)
- [Windows ML samples](./samples.md)
