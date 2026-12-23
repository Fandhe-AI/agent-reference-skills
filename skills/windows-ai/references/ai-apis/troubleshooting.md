# Windows AI API troubleshooting

Diagnostic checklist for Windows AI API hardware/software requirements, Limited Access Feature (LAF) token failures, GPU/CPU driver issues, and the Feedback Hub trace-collection workflow when Phi Silica (or another Windows AI API) doesn't work as expected.

## Signature / Usage

```xml
<!-- Package.appxmanifest -- required or calls fail with UnauthorizedAccessException -->
<!-- Add to the <Package> node's IgnorableNamespaces and xmlns declarations: -->
<!-- xmlns:systemai="http://schemas.microsoft.com/appx/manifest/systemai/windows10" -->
<!-- IgnorableNamespaces="uap rescap systemai" -->
<Capabilities>
  <systemai:Capability Name="systemAIModels"/>
</Capabilities>
```

## Options / Props

| API | Supported hardware |
|------|-------------|
| Phi Silica | Copilot+ PC (NPU), or a Windows 11 device with a supported GPU (NVIDIA RTX 30 series+ with 6+ GB vRAM; AMD Radeon with latest driver) |
| Text Recognition (OCR) | Copilot+ PC (NPU) |
| Speech Recognition | Copilot+ PC (NPU), or a device meeting recommended CPU specs |
| Video Super Resolution | Copilot+ PC (NPU), a device with a supported GPU, or a CPU device, depending on the scenario |
| Imaging APIs | Copilot+ PC (NPU) |

## Notes

- Requires Windows 11, version 25H2 (build 10.0.26200.7309) or later; verify with `winver`.
- Confirm Phi Silica works via the **AI Dev Gallery** Microsoft Store app: **AI APIs** > **Phi Silica** > **Text Generation**, then check it responds to the default prompt.
- Use a Windows App SDK version that meets the requirements for the feature and release channel: stable channel, token-free Phi Silica access, 2.6.4 or later; experimental channel (required for Phi Silica on GPU), 2.2.2-experimental9 (June 2026 Experimental) or later.
- If required models are missing, check **Settings > System > AI Components**; if not listed, run **Settings > Windows Update > Check for updates** (a restart may be required).
- **GPU troubleshooting (Phi Silica):** requires Developer Mode enabled (**Settings > System > For developers**) and the *latest driver installed directly from the GPU manufacturer* (NVIDIA GeForce 615.21 beta+, AMD Software: Adrenalin Edition 26.10.2+) — default Windows Update/OEM drivers may be insufficient, and OEM/Windows Update drivers can silently overwrite a manufacturer driver after an update; if Phi Silica stops working on GPU after a system update, reinstall the latest manufacturer driver. If `EnsureReadyAsync` fails on GPU, verify the driver version.
- **CPU troubleshooting (Video Super Resolution, Speech Recognition):** for CPU-supported VSR scenarios in Windows App SDK 2.6.6-experimental, CPU processing is supported on systems with 12 logical processors and 16 or more are recommended (neither is a minimum requirement or a guarantee of scaler thread count; native CPU inference thread limits depend on input pixel count and the CPU backend). Speech Recognition separately recommends at least 4 physical cores, a 3 GHz or higher base clock, and 32 MB or more of L3 cache. The Video Super Resolution model ships with the Windows App SDK (not separately downloadable); if VSR fails to initialize, check the VSR documentation for supported resolution and format constraints rather than model state.
- **GPU troubleshooting (Video Super Resolution):** verify native FP16 shader operations and a driver-reported total lane count of at least 512; a GPU below that lane count isn't eligible even with native FP16. A later frame failure, slow frame, or missed deadline doesn't automatically switch the instance's device or model, and Gaming SR has no CPU fallback.
- `UnauthorizedAccessException` (or other access issues) typically means the app isn't packaged with identity, or the `systemAIModels` capability (declared under the `systemai:` namespace, not `rescap:`) is missing from `Package.appxmanifest`.
- For token-free Phi Silica access use Windows App SDK 2.6.4 or later; no unlock call is needed. Apps using earlier SDK versions should retain their existing legacy unlock flow or upgrade to 2.6.4 or later; an experimental release is not a general workaround for access errors.
- Legacy LAF (Limited Access Feature, Windows App SDK before 2.6.4) failures surface as `LimitedAccessFeatureStatus.Unavailable` or `.Unknown` — verify a LAF token was requested and received.
- Self-contained apps cannot run from the Downloads folder or anywhere under `C:\Users`.
- To collect diagnostic traces: open **Feedback Hub** (Win+F) > prefix the bug title with "[Windows AI APIs]" > **Problem > Developer Platform > Windows AI Foundry** > **Recreate my problem** (start recording, reproduce in AI Dev Gallery, stop recording) > submit.
- Report API bugs via the [WindowsAppSDK GitHub repo](https://github.com/microsoft/WindowsAppSDK/issues) (include "Phi Silica" in the title for LLM issues).

- Source: https://learn.microsoft.com/en-us/windows/ai/apis/troubleshooting (retrieved 2026-12-23; page updated 2026-12-14)

## Related

- [Device requirements and fallback](./device-requirements.md)
- [LanguageModel](./language-model.md)
- [Phi Silica LoRA fine-tuning](./phi-silica-lora.md)
