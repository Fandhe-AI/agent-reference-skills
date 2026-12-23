# Device requirements and fallback (AIFeatureReadyState)

Windows AI APIs run their models locally. Before calling any API, apps must check readiness via `GetReadyState` and branch on the `AIFeatureReadyState` enum (`Microsoft.Windows.AI` namespace).

## Signature / Usage

```csharp
using Microsoft.Windows.AI;
using Microsoft.Windows.AI.Text;

var readyState = LanguageModel.GetReadyState();
if (readyState == AIFeatureReadyState.NotReady)
{
    var ensureResult = await LanguageModel.EnsureReadyAsync();
    if (ensureResult.Status != AIFeatureReadyResultState.Success)
    {
        throw ensureResult.ExtendedError;
    }
    readyState = LanguageModel.GetReadyState();
}

if (readyState != AIFeatureReadyState.Ready)
{
    throw new Exception($"LanguageModel is unavailable: {readyState}");
}

using LanguageModel languageModel = await LanguageModel.CreateAsync();
```

## Options / Props

| AIFeatureReadyState | Meaning | Recommended action |
|------|-------------|------|
| `Ready` | Model is installed and the device supports the API. | Call the API. |
| `NotReady` | Device supports the API, but the model needs to be downloaded/prepared. | Show a consent dialog (download size, network usage), then call `EnsureReadyAsync` and report progress. |
| `DisabledByUser` | The user disabled the required AI component. | Ask the user to enable it in Windows Settings, or hide/disable the feature. |
| `NotSupportedOnCurrentSystem` | The device cannot run this API (incompatible hardware, missing drivers, or policy). | Do **not** call `EnsureReadyAsync`. Hide/disable the feature, or fall back to an alternative implementation (e.g. a cloud AI service). |

## Notes

- Namespace: `Microsoft.Windows.AI` (Windows App SDK experimental channel). Classes: `AICapabilities`, `AIFeatureReadyResult`. Enums: `AICapabilityCategory`, `AIFeatureReadyResultState`, `AIFeatureReadyState`.
- On a **Copilot+ PC**, supported APIs generally use the **NPU** by default, but selection and fallback behavior vary by API. Video Super Resolution selects the device before the quality level, once at creation, with a fixed NPU, then GPU, then CPU priority limited to the scenario's supported devices; see [VideoScaler](./video-scaler.md).
- Hardware support varies per API: Phi Silica supports NPU + GPU (NVIDIA RTX 30-series+/AMD RX 9060-series+, 6+ GB vRAM, Developer Mode required); Text Recognition, Image Super Resolution, Image Description, Image Segmentation, Object Erase currently require **NPU only** (Copilot+ PC); Speech Recognition supports NPU + CPU, both **Experimental** (the CPU model is optional and removable); Video Super Resolution supports NPU, GPU, and CPU depending on the scenario; AI Image Generation supports NPU only and is optional/removable.
- Model delivery differs per API: Phi Silica (NPU) and Speech Recognition (NPU) are preinstalled on Copilot+ PCs; Phi Silica (GPU), AI Image Generation, and Speech Recognition (CPU) download on demand on first `EnsureReadyAsync` call and can be removed at **Settings > System > AI Components**. The Video Super Resolution model ships with the Windows App SDK on every supported hardware path, with no first-run download, consent step, or removable model.
- SDK availability: the official APIs index says not to use a historical feature-introduction version as a recommendation for the package you install today. Select a supported release from the [Windows App SDK release channels](https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/release-channels), then check the prerequisites of each API and overload you use. Some features require a preview or experimental SDK and a Windows Insider build (for example Phi Silica on GPU: 2.2.2-experimental9 or later; Speech Recognition is experimental). A newer stable package doesn't include experimental APIs, grant restricted-feature access, or make an unsupported device compatible.
- Windows App SDK 2.6.4 or later doesn't require a LanguageModel LAF token; this doesn't change App Content Search LAF requirements.
- Planned but not yet available: Live Translation (captions of spoken content, including audio in a language different from the system's preferred language).
- `GetReadyState` only tells you whether the API is *supported*; for APIs with recommended CPU specs (e.g. Video Super Resolution), also perform a CPU capability check to gate quality choices.
- Apps must be packaged as MSIX with the `systemAIModels` capability declared in `Package.appxmanifest`, and `MaxVersionTested` set to a recent Windows version (e.g. `10.0.26226.0`+), or calls fail with "Not declared by app" errors.
- Every generative/imaging API in this namespace follows the same `GetReadyState` / `EnsureReadyAsync` / `CreateAsync` pattern shown above (`LanguageModel`, `TextRecognizer`, `ImageScaler`, `ImageObjectExtractor`, `ImageForegroundExtractor`, `ImageObjectRemover`, `ImageDescriptionGenerator`).
- Phi Silica and Image Description are not available in China.
- Source: https://learn.microsoft.com/en-us/windows/ai/apis/ (retrieved 2026-12-23; page updated 2026-12-07)

## Related

- [LanguageModel](./language-model.md)
- [TextRecognizer](./text-recognizer.md)
- [ImageScaler](./image-scaler.md)
- [Windows AI API troubleshooting](./troubleshooting.md)
