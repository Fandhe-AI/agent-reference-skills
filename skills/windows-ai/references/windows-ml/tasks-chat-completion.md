# Chat completion Task (experimental)

Composes a tokenizer with a structured conversation formatter and a text generation session: you send role-tagged messages, the Task applies the model's chat template and streams content, reasoning, and tool-call events. The app owns the conversation and sends the whole history each turn.

## Signature / Usage

C#: create a `ChatGenerator` from an existing text generation Task, configuration, and tokenizer:

```csharp
// Temporary: ChatGenerator and the other wrapper types in the WinMLSamples.Runtime
// namespaces aren't in the Windows ML package yet. Copy the wrapper files from
// https://github.com/microsoft/WindowsML/tree/main/Samples/Runtime/shared/csharp
// into your project. A future update will include the C# APIs natively.
using WinMLSamples.Runtime;
using WinMLSamples.Runtime.Tasks;

// The chat session wraps the text generation session, and the tokens that
// session holds carry over from one turn to the next.
await using ChatGenerator chat = await ChatGenerator.CreateAsync(tasks, task, configuration, tokenizer);
```

Each turn sends the full history:

```csharp
// Send the conversation, stream the reply, and return it so that
// the caller can add it to the history.
static async Task<string> CompleteTurnAsync(
    ChatGenerator chat,
    TextGenerationOptions options,
    List<ConversationMessage> history,
    CancellationToken cancellationToken)
{
    ConversationRequest request = new()
    {
        FormatterMode = ConversationFormatterMode.ModelDefault,
        Messages = [.. history],
        AddGenerationPrompt = true,
    };

    // Content events carry the reply as the model generates it.
    await foreach (ChatCompletionUpdate update in chat.GenerateAsync(request, options, cancellationToken))
    {
        if (update.Type == ConversationOutputEventType.ContentDelta)
        {
            Console.Write(update.Text);
        }
        else if (update.Type == ConversationOutputEventType.Error)
        {
            throw WinMLException.GetExceptionForHResult(update.ErrorCode);
        }
    }

    // The outcome has the reply, the token counts, and how many prompt tokens
    // the session reused from the previous turn.
    ChatCompletionOutcome outcome = chat.LastOutcome!;
    Console.WriteLine(
        $"\n  Tokens: prompt={outcome.PromptTokenCount} " +
        $"(reused={outcome.PromptCacheUse.CachedPromptTokenCount}) " +
        $"completion={outcome.CompletionTokenCount}");

    return outcome.Content;
}
```

```csharp
string[] questions =
[
    "Name three primary colors.",
    "Which of those is the color of the sky?",
];

using TextGenerationOptions options = tasks.TextGeneration.CreateTextGenerationOptions(48);
List<ConversationMessage> history = [];
foreach (string question in questions)
{
    history.Add(new ConversationMessage { Role = "user", Content = question });
    Console.Write($"User: {question}\nAssistant: ");
    string reply = await CompleteTurnAsync(chat, options, history, CancellationToken.None);
    history.Add(new ConversationMessage { Role = "assistant", Content = reply });
}

// Closing the sessions reports a failure that disposing them would not.
await chat.CloseAsync();
```

Python:

```python
from windowsml.runtime import ChatRole
from windowsml.tasks import (
    ChatCompletionEventType,
    ChatCompletionMessage,
    ChatCompletionRequest,
    TextGenerationOptions,
)

# The chat Task runs on a text generation session built with the same tokenizer.
chat = tasks.create_chat_completion_task(
    tokenizer, default_text_generation_session=text_session
)
options = TextGenerationOptions(max_new_tokens=48)

history = []
for question in ("Name three primary colors.", "Which of those is the color of the sky?"):
    history.append(ChatCompletionMessage(role=ChatRole.USER, content=question))
    with chat.stream(ChatCompletionRequest(messages=tuple(history)), options) as stream:
        for event in stream:
            event.raise_for_error()
            if event.type == ChatCompletionEventType.CONTENT_DELTA:
                print(event.text, end="", flush=True)
        print()

        # The result stays readable until the stream closes.
        result = stream.result
        result.raise_for_error()
        reused = result.prompt_cache_use.cached_prompt_token_count
        print(f"Tokens: prompt={result.prompt_token_count} (reused={reused}) "
              f"completion={result.completion_token_count}")
        history.append(ChatCompletionMessage(role=ChatRole.ASSISTANT, content=result.content))
```

## Options / Props

| Item | Behavior |
| --- | --- |
| `ChatGenerator` (C# wrapper) | Creates the text generation session and chat session and keeps both on their own thread; streams `IAsyncEnumerable<T>`. |
| C++ session creation | Chat Task from the tokenizer (`CreateChatCompletionTask`), then `CreateSession` over the text generation session. The session must come from the same Runtime and tokenizer as the Task, or `CreateSession` returns `E_INVALIDARG`. |
| C++ `Generate` | Takes a complete `WINML_CONVERSATION_REQUEST` plus optional options and cancellation source; read events from the pull stream before the terminal result. Messages point at their strings, so keep each reply alive while sending the history. |
| Terminal result | Final content, reasoning, tool calls, prompt and completion token counts, finish reason, underlying text generation result. |
| Cancellation | C#: cancel the `CancellationToken`. C++: pass an `IWinMLCancellationSource` to `Generate` and call `Cancel` from any thread. |
| Image input | For models that support it: set a media encoder with `SetMediaEncoder`, then call `GenerateWithMedia` with bindings matching each image content part to a tensor. |

## Notes

- **Experimental**, not supported for production use.
- Prefix reuse: when the formatted prompt starts with the token sequence the session retained, generation continues with the new suffix; the content is the same either way. The result reports the full prompt count, the retained-prefix count, and the tokens evaluated.
- Adapted: the official Python example prints the token counts and appends `result.content` to the history after the `with` block; here both are inside it, because the example's own comment says the result stays readable only until the stream closes.
- Sessions and streams belong to the thread that created them; calls from another thread return `RPC_E_WRONG_THREAD`.
- Any way of [choosing how a Task runs your model](./tasks-choose-model-path.md) yields a session the chat Task can use.
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/tasks/chat-completion (retrieved 2026-12-23; page updated 2026-11-18)

## Related

- [Task APIs overview](./tasks-overview.md)
- [Text generation](./runtime-text-generation.md)
