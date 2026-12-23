# Install Windows ML execution providers

How to download, install, and track readiness of Windows ML execution providers (EPs) on a user's device via the `ExecutionProviderCatalog` APIs, before registering them with ONNX Runtime.

## Signature / Usage

```csharp
// Install all compatible EPs in one call
var catalog = ExecutionProviderCatalog.GetDefault();
await catalog.EnsureAndRegisterCertifiedAsync();

// Or: find and install a specific EP
ExecutionProvider[] providers = catalog.FindAllProviders();
var provider = providers.First(p => p.Name == "QNNExecutionProvider");
var result = await provider.EnsureReadyAsync();
bool installed = result.Status == ExecutionProviderReadyResultState.Success;
```

```csharp
// Track download progress
var operation = provider.EnsureReadyAsync();
operation.Progress = (asyncInfo, progressInfo) =>
{
    double normalizedProgress = progressInfo / 100.0; // 0-1 range
};
var result = await operation;
```

## Options / Props

Choose an initialization path:

| Your app needs to | Workflow |
|------|-------------|
| Download missing compatible certified EPs and register them | Call `EnsureAndRegisterCertifiedAsync()`; it combines installation and registration, so no separate `RegisterCertifiedAsync()` call is needed for the same initialization |
| Register certified EPs already installed on the device without downloading missing EPs | Call [`RegisterCertifiedAsync()`](./register-execution-providers.md) |
| Prepare a specific EP | Discover it with `FindAllProviders()`, call `EnsureReadyAsync()`, check the result, then [register the provider](./register-execution-providers.md) |

| API | Description |
|------|-------------|
| `EnsureAndRegisterCertifiedAsync()` | Downloads and installs compatible certified EPs as needed, then registers them with ONNX Runtime in one call (not usable from Python) |
| `FindAllProviders()` | Enumerates all EPs (including not-installed) with a `ReadyState` and `Name` |
| `EnsureReadyAsync()` (on `ExecutionProvider`) | Downloads/installs a specific `NotPresent` EP and adds it to the app's runtime dependency graph; supports a `Progress` callback (0–100) |
| `ExecutionProviderReadyResult.Status` | `Success`, `Failure` (check `ExtendedError` HRESULT and `DiagnosticText`), or `InProgress` |

C API equivalents (`WinMLEpCatalog.h`): `WinMLEpCatalogCreate`, `WinMLEpCatalogEnumProviders`, `WinMLEpCatalogFindProvider`, `WinMLEpEnsureReady`, `WinMLEpGetLibraryPath`, paired with ONNX Runtime's `RegisterExecutionProviderLibrary`.

## Notes

- For offline, restricted-network, managed, or strict version-pinning environments, use [Bring your own execution providers](./bring-your-own-eps.md) instead of the catalog download path.
- Installation, [registration](./register-execution-providers.md), and [selection](./select-execution-providers.md) are separate steps: installation makes an EP available on the device, registration makes it available to ONNX Runtime, and selection configures which EP devices a session can use. Installing a provider alone doesn't select it for inference.
- Hardware-optimized EPs acquired through the catalog require Windows 11, version 24H2 (build 26100) or later, plus compatible hardware and drivers (see [Supported execution providers](./supported-execution-providers.md)).
- The combined catalog registration methods aren't a substitute for individual registration with the C API (`WinMLEpCatalog.h`; the official docs' C/C++ tab) or with Python's ONNX Runtime environment. This doesn't apply to C++/WinRT, which can call `EnsureAndRegisterCertifiedAsync()`.
- Don't use `EnsureAndRegisterCertifiedAsync()` to initialize Python's ONNX Runtime environment (it doesn't register EPs with it); instead call `find_all_providers()` then `ensure_ready_async()` per provider and register with `ort.register_execution_provider_library()`.

- Starting with Windows ML 2.5.96, `EnsureAndRegisterCertifiedAsync()` also downloads, installs, and registers the [WebGPU EP](./webgpu-ep.md) on compatible devices. On first run it can take multiple seconds or even minutes depending on network speed and the EPs to download.
- Installed EPs are updated automatically in the background; to update on demand or require a minimum version see [Update execution providers](./update-eps.md) (Windows ML 2.9.42-experimental or later).
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/initialize-execution-providers (retrieved 2026-12-23; page updated 2026-12-14)

## Related

- [ExecutionProviderCatalog](./execution-provider-catalog.md)
- [Register execution providers](./register-execution-providers.md)
- [Supported execution providers](./supported-execution-providers.md)
- [Bring your own execution providers](./bring-your-own-eps.md)
