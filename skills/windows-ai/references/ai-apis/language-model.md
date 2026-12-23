# LanguageModel

Represents a local small language model (Phi Silica) that runs on-device to generate chat responses, reason over text, solve math, and generate code.

## Signature / Usage

```csharp
using Microsoft.Windows.AI;
using Microsoft.Windows.AI.ContentSafety;
using Microsoft.Windows.AI.Text;

if (LanguageModel.GetReadyState() == AIFeatureReadyState.NotReady)
{
   var op = await LanguageModel.EnsureReadyAsync();
}

using LanguageModel languageModel = await LanguageModel.CreateAsync();

string prompt = "Provide the molecular formula for glucose.";

LanguageModelOptions options = new LanguageModelOptions();
ContentFilterOptions filterOptions = new ContentFilterOptions();
filterOptions.PromptMaxAllowedSeverityLevel.Violent = SeverityLevel.Minimum;
options.ContentFilterOptions = filterOptions;

var result = await languageModel.GenerateResponseAsync(prompt, options);

Console.WriteLine(result.Text);
```

## Options / Props

| Member | Description |
|------|-------------|
| `CreateAsync()` | Asynchronously creates a new `LanguageModel` instance. |
| `GetReadyState()` | Static method. Returns the `AIFeatureReadyState` readiness of the model. |
| `EnsureReadyAsync()` | Static method. Downloads/installs the model if needed. |
| `GenerateResponseAsync(String)` / `(String, LanguageModelOptions)` / `(LanguageModelContext, String, LanguageModelOptions)` | Generates a response to a string prompt, returning progress for each token generated (via `IAsyncOperationWithProgress`), and the complete result on completion. |
| `GenerateStructuredJsonResponseAsync(String prompt, String jsonSchema[, LanguageModelOptions])` | Generates a response constrained to a caller-supplied JSON schema; returns a `GenerateStructuredJsonResponseResult`. |
| `GenerateEmbeddingVectors(String[, ContentFilterOptions])` | Returns an embedding vector representing the string prompt (semantic search). |
| `GenerateResponseFromEmbeddingsAsync(IIterable<EmbeddingVector>[, LanguageModelOptions])` | Generates a response to an embedding vector prompt. |
| `CreateContext()` / `CreateContext(String)` / `CreateContext(String, ContentFilterOptions)` | Returns a `LanguageModelContext` context window. |
| `GetUsablePromptLength(String)` / `(LanguageModelContext, String)` | Returns the index in the prompt where the context window reaches its max token count. |
| `GetVectorSpaceId()` | Returns the unique identifier of an embedding vector space. |
| `Close()` / `Dispose()` | Releases the underlying model resources; `LanguageModel` implements `IClosable`/`IDisposable`, so wrap it in `using`. |

## Notes

- Namespace: `Microsoft.Windows.AI.Text` (Windows App SDK, experimental channel). For token-free Phi Silica access use Windows App SDK 2.6.4 or later: no LAF token is needed and no `LimitedAccessFeatures.TryUnlockFeature` call is needed (for new apps, omit legacy token configuration). Apps on earlier Windows App SDK versions should keep their legacy unlock flow before model calls or upgrade to 2.6.4 or later. Token-free access still requires package identity, the `systemAIModels` capability, supported hardware, model availability, and the user's Windows AI settings; other APIs such as App Content Search have their own access requirements. A sample or AI Dev Gallery app can still reference an earlier SDK.
- There is no separate `GenerateResponseWithProgressAsync` method — `GenerateResponseAsync` itself returns an `IAsyncOperationWithProgress`, exposing per-token progress while `await`-ing the final `LanguageModelResponseResult`.
- Phi Silica is being replaced by Aion Instruct. Timeline: **December 2026** Aion Instruct begins rolling out to Windows Insider Preview devices (Phi Silica remains present; the active model is controlled by a Windows Controlled Feature Rollout (CFR); side-by-side testing is possible via a Windows registry key); **January 2027** it rolls out to retail devices and Phi Silica is removed.
- LAF tokens are not required with Aion Instruct. A standalone sideloadable package for testing and LoRA training is available at https://aka.ms/tryaion; re-train LoRAs using Foundry Toolkit.
- Phi Silica on GPU requires Developer Mode, Windows Insider Experimental Channel build 26300.8553 or later, and Windows App SDK 2.2.2-experimental9 (June 2026 Experimental) or later. The GPU model is not preinstalled: the first `EnsureReadyAsync` downloads it (shown in Settings > System > AI Components as "AI LanguageModel"). Show a consent dialog before calling `EnsureReadyAsync`.
- Phi Silica is not available in China.
- Supported GPUs: NVIDIA GeForce RTX 30 series and newer, and AMD Radeon RX 9060 series and newer, each with 6+ GB vRAM. GPU inference requires the latest driver installed directly from the GPU manufacturer (the docs list NVIDIA GeForce 615.21 driver (beta) and AMD Software: Adrenalin Edition 26.10.2); OEM drivers delivered through Windows Update can overwrite them, so reinstall if Phi Silica stops working on GPU after a system update. Phi Silica is not supported on CPU.
- Starting in October 2026, output from some `Microsoft.Windows.AI.Text` APIs (for example `GenerateResponseAsync`, `GenerateResponseFromEmbeddingsAsync`, `TextRewriter`, `TextSummarizer`) includes an invisible watermark marking the text as AI-generated; parsing code must tolerate it. See Watermarking in Windows AI text APIs.
- In user-facing strings, refer to the model as the "language model" or "optional AI model" rather than "Phi Silica".
- On NPU, speculative decoding and prompt compression accelerate generation; both are unavailable when running on GPU.
- Text Intelligence Skills (`TextSummarizer`, `TextRewriter`, `TextToTableConverter`) wrap a `LanguageModel` instance for summarizing, rewriting (with `TextRewriteTone`), and formatting text-to-table.
- Use `LanguageModelContext` to preserve conversation state across multiple `GenerateResponseAsync` calls; use `LanguageModelOptions` to tune `Temperature`, `TopK`, `TopP`, `ContentFilterOptions`, and `LowRankAdapter`.
- Source: https://learn.microsoft.com/en-us/windows/ai/apis/phi-silica (retrieved 2026-12-23; page updated 2026-12-14)

## Related

- [Watermarking in Windows AI text APIs](./text-watermarking.md)
- [LanguageModelOptions and ContentFilterOptions](./language-model-options.md)
- [LanguageModelContext](./language-model-context.md)
- [Phi Silica LoRA fine-tuning](./phi-silica-lora.md)
- [Semantic Search and embeddings](./semantic-search.md)
- [Device requirements and fallback](./device-requirements.md)
- [Content moderation](./content-moderation.md)
- [Text Intelligence Skills](./text-intelligence-skills.md)
- [Language Model best practices](./language-model-best-practices.md)
- [Generate structured JSON output with Phi Silica](./phi-silica-structured-output.md)
- [Windows AI API troubleshooting](./troubleshooting.md)
