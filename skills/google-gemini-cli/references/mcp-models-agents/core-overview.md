---
source: https://geminicli.com/docs/core
---

# Gemini CLI core

The core package (`packages/core`) is the backend of Gemini CLI: it handles communication with the Gemini API, manages tools, and processes requests sent from `packages/cli`.

## Signature / Usage

Navigating the core section: sub-agents, the core tools reference, the Memory Import Processor (modular `GEMINI.md` import using `@file.md` syntax), the Policy Engine (fine-grained control over tool execution), and local model routing (experimental) with a local Gemma model.

Snippet taken from https://geminicli.com/docs/core/gemma-setup (automated local model routing setup):

```bash
# One command does everything: downloads runtime, pulls model, configures settings, starts server
gemini gemma setup
```

### Role of the core

- **Gemini API interaction:** Securely communicating with the Google Gemini API, sending user prompts, and receiving model responses.
- **Prompt engineering:** Constructing effective prompts for the Gemini model, potentially incorporating conversation history, tool definitions, and instructional context from `GEMINI.md` files.
- **Tool management and orchestration:** Registering available tools (for example, file system tools, shell command execution), interpreting tool use requests from the Gemini model, executing the requested tools with the provided arguments, and returning tool execution results to the model.
- **Session and state management:** Keeping track of the conversation state, including history and any relevant context required for coherent interactions.
- **Configuration:** Managing core-specific configurations, such as API key access, model selection, and tool settings.

### Chat history compression

When a conversation approaches the token limit for the configured model, the core automatically compresses the conversation history before sending it to the model. This compression is designed to be lossless in terms of the information conveyed, but it reduces the overall number of tokens used. Token limits for each model are in the Google AI documentation (https://ai.google.dev/gemini-api/docs/models).

### Model fallback

If you are using the default "pro" model and the CLI detects that you are being rate-limited, it automatically switches to the "flash" model for the current session. Internal utility calls that use `gemini-2.5-flash-lite` (for example, prompt completion and classification) silently fall back to `gemini-2.5-flash` and `gemini-2.5-pro` when quota is exhausted, without changing the configured model.

### File discovery service

Finds files in the project that are relevant to the current context. It is used by the `@` command and other tools that need to access files.

### Memory discovery service

Finds and loads the `GEMINI.md` files that provide context to the model. It searches hierarchically, starting from the current working directory and moving up to the project root and the user's home directory, and also searches subdirectories. This lets you have global, project-level, and component-level context files, which are all combined. You can use the `/memory` command to `show`, `add`, and `refresh` the content of loaded `GEMINI.md` files.

### Citations

When Gemini finds it is reciting text from a source it appends the citation to the output. It is enabled by default but can be disabled with the ui.showCitations setting.

- When proposing an edit the citations display before giving the user the option to accept.
- Citations are always shown at the end of the model's turn.
- Citations are deduplicated and displayed in alphabetical order.

## Notes

- Security: the core handles the `GEMINI_API_KEY` and ensures it is used securely. When tools interact with the local system (for example, `run_shell_command`), the core and its tool implementations must do so with appropriate caution, often involving sandboxing mechanisms to prevent unintended modifications.
- The Gemini API and Google GenAI SDK themselves are covered by the google-gemini-api skill; this page describes the Gemini CLI core only.
- Source inconsistency: this page says citations are "enabled by default but can be disabled with the ui.showCitations setting", while the settings table in the configuration reference (https://geminicli.com/docs/reference/configuration) gives `ui.showCitations` a default of `false`. Both are reproduced as written in the source.
- Source: https://geminicli.com/docs/core (v0.72.1, retrieved 2026-12-07)
- See also: Subagents (https://geminicli.com/docs/core/subagents)

## Related

- [Model routing](./model-routing.md)
- [Gemma setup](./gemma-setup.md)
