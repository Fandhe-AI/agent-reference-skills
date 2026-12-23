# ai-logic

| Name | Description | Path |
| --- | --- | --- |
| overview | What AI Logic is, providers, proxy service, reference docs, data governance terms | [overview.md](./overview.md) |
| get-started | Console setup, SDK install, App Check debug provider, first `generateContent` request | [get-started.md](./get-started.md) |
| app-check | Protect AI Logic with App Check: enforcement, debug provider, replay protection, deadlines | [app-check.md](./app-check.md) |
| error-codes | 400 / 403 / 404 / 429 errors and timeouts | [error-codes.md](./error-codes.md) |
| generate-text | `generateContent`, `generateContentStream`, text and multimodal prompts | [generate-text.md](./generate-text.md) |
| generate-structured-output | JSON and enum output with `responseSchema`, `responseMimeType`, `optionalProperties` | [generate-structured-output.md](./generate-structured-output.md) |
| generate-images-gemini | Generate and edit images with Nano Banana models, `responseModalities`, `imageConfig` (Preview) | [generate-images-gemini.md](./generate-images-gemini.md) |
| chat | `startChat`, `sendMessage`, streaming, iterative image editing | [chat.md](./chat.md) |
| function-calling | `FunctionDeclarationsTool`, `functionCalls()`, `functionResponse`, modes | [function-calling.md](./function-calling.md) |
| url-context | URL context tool: read the URLs in a prompt, limits, content types | [url-context.md](./url-context.md) |
| grounding-google-search | `googleSearch` tool, `groundingMetadata`, required display rules | [grounding-google-search.md](./grounding-google-search.md) |
| code-execution | `codeExecution` tool: the model runs Python, limits, libraries | [code-execution.md](./code-execution.md) |
| control-content-gen | Ways to control output, prompt design | [control-content-gen.md](./control-content-gen.md) |
| model-parameters | `generationConfig`: token limits, modalities, parameters by model | [model-parameters.md](./model-parameters.md) |
| safety-settings | `safetySettings`, `HarmCategory`, `HarmBlockThreshold`, blocked responses | [safety-settings.md](./safety-settings.md) |
| system-instructions | `systemInstruction` | [system-instructions.md](./system-instructions.md) |
| thinking | Thinking levels, thinking budgets (Gemini 2.5), thought summaries, thought signatures | [thinking.md](./thinking.md) |
| count-tokens | `countTokens`, `usageMetadata`, token rates by input type | [count-tokens.md](./count-tokens.md) |
| context-caching | Implicit and explicit context caching, TTL, pricing | [context-caching.md](./context-caching.md) |
| input-file-requirements | MIME types, size and count limits, URL types | [input-file-requirements.md](./input-file-requirements.md) |
| analyze-images | Text from images, streaming, bounding boxes | [analyze-images.md](./analyze-images.md) |
| analyze-audio | Text from audio input | [analyze-audio.md](./analyze-audio.md) |
| analyze-documents | Text from PDF and text documents | [analyze-documents.md](./analyze-documents.md) |
| analyze-video | Text from video input | [analyze-video.md](./analyze-video.md) |
| hybrid | Hybrid and on-device inference overview | [hybrid.md](./hybrid.md) |
| hybrid-web-get-started | On-device and hybrid inference with `InferenceMode` | [hybrid-web-get-started.md](./hybrid-web-get-started.md) |
| hybrid-web-generate-structured-output | JSON and enum output in hybrid inference | [hybrid-web-generate-structured-output.md](./hybrid-web-generate-structured-output.md) |
| live-api | Bidirectional audio streaming (Preview) | [live-api.md](./live-api.md) |
| live-api-limits-and-specs | Session limits, media formats, voices, languages | [live-api-limits-and-specs.md](./live-api-limits-and-specs.md) |
| generate-audio | Text-to-speech versus Live API | [generate-audio.md](./generate-audio.md) |
| server-prompt-templates-get-started | Create, test and call server prompt templates, `getTemplateGenerativeModel` (Preview) | [server-prompt-templates-get-started.md](./server-prompt-templates-get-started.md) |
| server-prompt-templates-manage-templates | Edit, lock, delete, version templates | [server-prompt-templates-manage-templates.md](./server-prompt-templates-manage-templates.md) |
| server-prompt-templates-advanced-workflows | REST API, template locations | [server-prompt-templates-advanced-workflows.md](./server-prompt-templates-advanced-workflows.md) |
| solutions-overview | Index of solutions: App Check, Remote Config, Cloud Storage | [solutions-overview.md](./solutions-overview.md) |
| solutions-remote-config | Control request parameters with Remote Config | [solutions-remote-config.md](./solutions-remote-config.md) |
| change-model-name-remotely | Minimal Remote Config setup for the model name | [change-model-name-remotely.md](./change-model-name-remotely.md) |
| imagen-models-migration | Move from shut down Imagen models to Nano Banana | [imagen-models-migration.md](./imagen-models-migration.md) |
| migrate-from-google-ai-client-sdks | Move from `@google/generative-ai` to `firebase/ai` | [migrate-from-google-ai-client-sdks.md](./migrate-from-google-ai-client-sdks.md) |
| migrate-to-latest-sdk | Move from "Vertex AI in Firebase" to `firebase/ai` | [migrate-to-latest-sdk.md](./migrate-to-latest-sdk.md) |
| faq-and-troubleshooting-1 | Status dashboards, provider differences, required APIs and permissions, rate limits, monitoring | [faq-and-troubleshooting-1.md](./faq-and-troubleshooting-1.md) |
| faq-and-troubleshooting-2 | Model shutdowns and replacements, rebranding, App Check enforcement, Gemini API keys, feedback | [faq-and-troubleshooting-2.md](./faq-and-troubleshooting-2.md) |
