# sessions

| Name | Description | Path |
|------|-------------|------|
| LanguageModelSession.ContextOptions | Options that configure details that should appear in the prompt. | [context-options.md](./context-options.md) |
| GenerationOptions | Options that control how the model generates its response to a prompt. | [generation-options.md](./generation-options.md) |
| Instructions | Details you provide that define the model's intended behavior on prompts. | [instructions.md](./instructions.md) |
| LanguageModelFeedback | Feedback appropriate for logging or attaching to Feedback Assistant. | [language-model-feedback.md](./language-model-feedback.md) |
| LanguageModelSession | An object that represents a session that interacts with a language model. | [languagemodelsession.md](./languagemodelsession.md) |
| Prompt | A prompt from a person to the model. | [prompt.md](./prompt.md) |
| LanguageModelSession.ResponseStream | An async sequence of snapshots of partially generated content. | [response-stream.md](./response-stream.md) |
| LanguageModelSession.Response | A structure that stores the output of a response call. | [response.md](./response.md) |
| LanguageModelSession.Error / GenerationError | A failure caused by incorrect use of a language model session, and the deprecated iOS 26 error enum it replaces. | [session-errors.md](./session-errors.md) |
| SessionPropertyKey / SessionPropertyValues / SessionPropertyEntry() | Custom session properties: a protocol for defining a key, a container for the values, and a macro to declare entries. | [session-property-key.md](./session-property-key.md) |
| LanguageModelSession.SessionProperty | A property wrapper that provides access to properties from within profiles, dynamic instructions, and tools. | [session-property.md](./session-property.md) |
| LanguageModelSession.SessionState / SessionBinding | Property wrappers that store mutable session state and pass a binding to it to child components. | [session-state.md](./session-state.md) |
| TranscriptErrorHandlingPolicy | Options for controlling how a language model session manages the transcript when errors occur. | [transcript-error-handling-policy.md](./transcript-error-handling-policy.md) |
| LanguageModelSession.Usage | Information about how many tokens were used by a response. | [usage.md](./usage.md) |
