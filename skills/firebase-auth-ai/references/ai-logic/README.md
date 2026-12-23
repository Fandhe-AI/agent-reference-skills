# ai-logic

| Name | Description | Path |
| --- | --- | --- |
| overview | What AI Logic is, providers, proxy service, reference docs, data governance terms | [overview.md](./overview.md) |
| get-started | Console setup, SDK install, App Check debug provider, first `generateContent` request | [get-started.md](./get-started.md) |
| models | Supported models: inputs, capabilities, limits, names, release stage, shutdown dates, languages | [models.md](./models.md) |
| locations | Model locations for the Agent Platform Gemini API, `AgentPlatformBackend` location, `global` | [locations.md](./locations.md) |
| pricing | Cost of each provider, billing plan requirements, how to manage costs | [pricing.md](./pricing.md) |
| quotas | Rate limits per provider, dynamic shared quota, "per user" limit | [quotas.md](./quotas.md) |
| app-check | Protect AI Logic with App Check: enforcement, debug provider, replay protection, deadlines | [app-check.md](./app-check.md) |
| error-codes | 400 / 403 / 404 / 429 errors and timeouts | [error-codes.md](./error-codes.md) |
| monitoring | AI monitoring in the console, sampling, stored prompts, API metrics | [monitoring.md](./monitoring.md) |
| cloud-audit-logs | Audit logs of the Firebase AI Logic API: methods, permissions, log types | [cloud-audit-logs.md](./cloud-audit-logs.md) |
| production-checklist | What to review before launch | [production-checklist.md](./production-checklist.md) |
| security-checklist | App Check, API key restrictions, authenticated users, templates, billing protection | [security-checklist.md](./security-checklist.md) |
| auth-mode | Authenticated-users mode: accept only signed-in Firebase Authentication users | [auth-mode.md](./auth-mode.md) |
| pre-and-post-request-scripts | `beforeGenerateContent` and `afterGenerateContent` triggers on Cloud Functions (Preview) | [pre-and-post-request-scripts.md](./pre-and-post-request-scripts.md) |
| generate-text | `generateContent`, `generateContentStream`, text and multimodal prompts | [generate-text.md](./generate-text.md) |
| generate-structured-output | JSON and enum output with `responseSchema`, `responseMimeType`, `optionalProperties` | [generate-structured-output.md](./generate-structured-output.md) |
| generate-images-gemini | Generate and edit images with Nano Banana models, `responseModalities`, `imageConfig` (Preview) | [generate-images-gemini.md](./generate-images-gemini.md) |
| chat | `startChat`, `sendMessage`, streaming, iterative image editing | [chat.md](./chat.md) |
| function-calling | `FunctionDeclarationsTool`, `functionCalls()`, `functionResponse`, modes | [function-calling.md](./function-calling.md) |
| url-context | URL context tool: read the URLs in a prompt, limits, content types | [url-context.md](./url-context.md) |
| grounding-google-search | `googleSearch` tool, `groundingMetadata`, required display rules | [grounding-google-search.md](./grounding-google-search.md) |
| grounding-google-maps | `googleMaps` tool, `groundingMetadata`, required attribution rules | [grounding-google-maps.md](./grounding-google-maps.md) |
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
| hybrid-web-configuration-options | Inference modes, cloud fallback model, on-device options, `inferenceSource` | [hybrid-web-configuration-options.md](./hybrid-web-configuration-options.md) |
| live-api | Bidirectional audio streaming (Preview) | [live-api.md](./live-api.md) |
| live-api-limits-and-specs | Session limits, media formats, voices, languages | [live-api-limits-and-specs.md](./live-api-limits-and-specs.md) |
| live-api-capabilities | Live API input modalities, formats, unsupported features (Preview) | [live-api-capabilities.md](./live-api-capabilities.md) |
| live-api-configuration | Live API voices, language, transcriptions, voice activity detection (Preview) | [live-api-configuration.md](./live-api-configuration.md) |
| live-api-sessions | Live API session limits, compression, resumption (Preview) | [live-api-sessions.md](./live-api-sessions.md) |
| generate-audio | Text-to-speech versus Live API | [generate-audio.md](./generate-audio.md) |
| generate-speech | Text-to-speech: single and two speakers, streaming, styles, tags, voices (Preview) | [generate-speech.md](./generate-speech.md) |
| server-prompt-templates-get-started | Create, test and call server prompt templates, `getTemplateGenerativeModel` (Preview) | [server-prompt-templates-get-started.md](./server-prompt-templates-get-started.md) |
| server-prompt-templates-syntax-and-examples | Template syntax: frontmatter, Handlebars, schemas, media, tools (Preview) | [server-prompt-templates-syntax-and-examples.md](./server-prompt-templates-syntax-and-examples.md) |
| server-prompt-templates-multi-turn-interactions | Chat and function calling with templates, `{{history}}`, `startChat` (Preview) | [server-prompt-templates-multi-turn-interactions.md](./server-prompt-templates-multi-turn-interactions.md) |
| server-prompt-templates-manage-templates | Edit, lock, delete, version templates | [server-prompt-templates-manage-templates.md](./server-prompt-templates-manage-templates.md) |
| server-prompt-templates-advanced-workflows | REST API, template locations | [server-prompt-templates-advanced-workflows.md](./server-prompt-templates-advanced-workflows.md) |
| server-prompt-templates-versioning-with-remote-config | Switch the template ID with Remote Config (Preview) | [server-prompt-templates-versioning-with-remote-config.md](./server-prompt-templates-versioning-with-remote-config.md) |
| server-prompt-templates-template-only-mode | Block requests that do not use a template (Preview) | [server-prompt-templates-template-only-mode.md](./server-prompt-templates-template-only-mode.md) |
| server-prompt-templates-best-practices-and-considerations | Versioning, protection, features not yet supported by templates (Preview) | [server-prompt-templates-best-practices-and-considerations.md](./server-prompt-templates-best-practices-and-considerations.md) |
| solutions-overview | Index of solutions: App Check, Remote Config, Cloud Storage | [solutions-overview.md](./solutions-overview.md) |
| solutions-remote-config | Control request parameters with Remote Config | [solutions-remote-config.md](./solutions-remote-config.md) |
| change-model-name-remotely | Minimal Remote Config setup for the model name | [change-model-name-remotely.md](./change-model-name-remotely.md) |
| solutions-cloud-storage | Send files by `gs://` URL (Agent Platform only) | [solutions-cloud-storage.md](./solutions-cloud-storage.md) |
| imagen-models-migration | Move from shut down Imagen models to Nano Banana | [imagen-models-migration.md](./imagen-models-migration.md) |
| migrate-from-google-ai-client-sdks | Move from `@google/generative-ai` to `firebase/ai` | [migrate-from-google-ai-client-sdks.md](./migrate-from-google-ai-client-sdks.md) |
| migrate-to-latest-sdk | Move from "Vertex AI in Firebase" to `firebase/ai` | [migrate-to-latest-sdk.md](./migrate-to-latest-sdk.md) |
| migrate-from-preview | Move from the Preview "Vertex AI in Firebase" SDKs | [migrate-from-preview.md](./migrate-from-preview.md) |
| faq-and-troubleshooting-1 | Status dashboards, provider differences, required APIs and permissions, rate limits, monitoring | [faq-and-troubleshooting-1.md](./faq-and-troubleshooting-1.md) |
| faq-and-troubleshooting-2 | Model shutdowns and replacements, rebranding, App Check enforcement, Gemini API keys, feedback | [faq-and-troubleshooting-2.md](./faq-and-troubleshooting-2.md) |
