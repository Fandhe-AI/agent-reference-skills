# Update execution providers in Windows ML

After an execution provider (EP) is installed, Windows ML automatically updates it in the background; compatible updates reach your app without app changes. When your app needs the newest EP now, or a fix in a specific EP version, it can update the EP programmatically (Windows ML 2.9.42-experimental or later).

## Signature / Usage

Update an EP when possible, but keep working offline on the installed version (C#):

```csharp
using Microsoft.Windows.AI.MachineLearning;

ExecutionProvider? provider = ExecutionProviderCatalog.GetDefault().FindAllProviders()
    .FirstOrDefault(p => p.Name == "QNNExecutionProvider");

if (provider != null)
{
    ExecutionProviderReadyResult result = await provider.TryUpdateAndEnsureReadyAsync();
    if (result.Status == ExecutionProviderReadyResultState.SuccessWithoutUpdate)
    {
        // The EP runs on the installed version, for example because the device is offline.
        Console.WriteLine($"EP not updated: 0x{result.ExtendedError.HResult:X8}");
    }

    if (result.Status != ExecutionProviderReadyResultState.Failure)
    {
        provider.TryRegister();
    }
}
```

C++/WinRT:

```cpp
using namespace winrt::Microsoft::Windows::AI::MachineLearning;

winrt::Windows::Foundation::IAsyncAction PrepareProviderAsync(ExecutionProvider provider)
{
    auto operation = provider.TryUpdateAndEnsureReadyAsync();
    operation.Progress([](auto const&, double progress) { /* progress is 0-100 */ });

    ExecutionProviderReadyResult result = co_await operation;
    if (result.Status() == ExecutionProviderReadyResultState::Failure)
    {
        co_return; // No version of the EP could be made ready.
    }

    // Success, or SuccessWithoutUpdate with the reason in ExtendedError().
    provider.TryRegister();
}
```

Require a minimum version (C#):

```csharp
using Microsoft.Windows.AI.MachineLearning;
using Windows.ApplicationModel;

var minimumVersion = new PackageVersion { Major = 1, Minor = 8, Build = 15, Revision = 0 };
ExecutionProviderReadyResult result = await provider.EnsureReadyAsync(minimumVersion);

if (result.Status == ExecutionProviderReadyResultState.Success)
{
    provider.TryRegister();
}
else if (result.ExtendedError.HResult == unchecked((int)0x80070666)) // ERROR_PRODUCT_VERSION
{
    // The required version isn't available on this device yet.
}
```

C++/WinRT:

```cpp
winrt::Windows::ApplicationModel::PackageVersion minimumVersion{ 1, 8, 15, 0 };
ExecutionProviderReadyResult result = co_await provider.EnsureReadyAsync(minimumVersion);

if (result.Status() == ExecutionProviderReadyResultState::Success)
{
    provider.TryRegister();
}
else if (result.ExtendedError() == HRESULT_FROM_WIN32(ERROR_PRODUCT_VERSION))
{
    // The required version isn't available on this device yet.
}
```

Update all certified EPs:

```csharp
IList<ExecutionProvider> registered =
    await ExecutionProviderCatalog.GetDefault().UpdateAndRegisterCertifiedAsync();
```

Flat-C API (async best effort):

```c
WinMLAsyncBlock async = { 0 };
HRESULT hr = WinMLEpTryUpdateAndEnsureReadyAsync(ep, &async);
if (SUCCEEDED(hr))
{
    hr = WinMLAsyncGetStatus(&async, TRUE /* wait */);
    if (SUCCEEDED(hr))
    {
        HRESULT updateResult = S_OK;
        WinMLEpTryUpdateAndEnsureReadyGetResult(&async, &updateResult);
        // updateResult is S_OK, or the reason the update wasn't applied.
    }

    WinMLAsyncClose(&async);
}
```

Flat-C API (blocking, minimum version; don't call on a UI thread):

```c
WinMLEpVersion minimumVersion = { 1, 8, 15 };
HRESULT hr = WinMLEpEnsureReadyWithMinimumVersion(ep, &minimumVersion);
if (hr == HRESULT_FROM_WIN32(ERROR_PRODUCT_VERSION))
{
    // The required version isn't available on this device.
}
```

## Options / Props

| API | Use it when | Behavior |
| --- | --- | --- |
| `ExecutionProvider.TryUpdateAndEnsureReadyAsync()` | You want the newest version but can run on the installed one. | Best effort. If the update fails but the installed version can be made ready, the result status is `SuccessWithoutUpdate`, and `ExtendedError` gives the reason. |
| `ExecutionProvider.EnsureReadyAsync(PackageVersion minimumVersion)` | Your app requires a specific version or later. | Required. If the installed version meets the minimum, it's used without checking for updates. If no version at or above the minimum can be made ready, the call fails with `ERROR_PRODUCT_VERSION`. |
| `ExecutionProviderCatalog.UpdateAndRegisterCertifiedAsync()` | You want to update and register all certified EPs. | Best effort. An EP whose update fails is registered at its installed version. |

Results (the WinRT methods report failures through `ExecutionProviderReadyResult` instead of throwing):

| Method | Status | ExtendedError | Meaning |
| --- | --- | --- | --- |
| `TryUpdateAndEnsureReadyAsync` | `Success` | `S_OK` | Ready. The EP was updated, is already current, or isn't an EP that Windows ML can update. |
| `TryUpdateAndEnsureReadyAsync` | `SuccessWithoutUpdate` | Update error | Ready at the installed version, but the update failed, for example because the device is offline. |
| `TryUpdateAndEnsureReadyAsync` | `SuccessWithoutUpdate` | `E_ILLEGAL_STATE_CHANGE` | The EP is already loaded in this process, so no update was checked for. This doesn't mean a newer version exists. |
| `TryUpdateAndEnsureReadyAsync` | `Failure` | Error | No version could be made ready, for example an EP that isn't installed couldn't be acquired. |
| `EnsureReadyAsync(minimumVersion)` | `Success` | `S_OK` | Ready at or above the minimum. |
| `EnsureReadyAsync(minimumVersion)` | `Failure` | `ERROR_PRODUCT_VERSION` | No version at or above the minimum can be made ready, including an EP already loaded at a lower version. |
| `EnsureReadyAsync(minimumVersion)` | `Failure` | Error | Acquisition or load failure. |

EPs that Windows ML doesn't distribute (`TryUpdateAndEnsureReadyAsync()` makes the available version ready and reports `Success`):

| EP | Version made ready |
| --- | --- |
| Not in the Windows ML catalog, for example a sideloaded package | The installed version. |
| Serviced by Windows (pre-staged on the device) | The newest version already on the device. Nothing is downloaded. |

Flat-C API (`WinMLEpCatalog.h`; each has a blocking and an async form, matching `WinMLEpEnsureReady` and `WinMLEpEnsureReadyAsync`): best effort `WinMLEpTryUpdateAndEnsureReady`, `WinMLEpTryUpdateAndEnsureReadyAsync`, `WinMLEpTryUpdateAndEnsureReadyGetResult`; minimum version `WinMLEpEnsureReadyWithMinimumVersion`, `WinMLEpEnsureReadyWithMinimumVersionAsync`.

## Notes

- The programmatic update APIs require Windows ML version 2.9.42-experimental or later. Earlier revisions of this page (retrieved 2026-11-14) said there is no way to programmatically update an EP; that applies to versions before 2.9.42-experimental.
- `ExecutionProvider.EnsureReadyAsync()` and `ExecutionProviderCatalog.EnsureAndRegisterCertifiedAsync()` download an EP only if it isn't installed or the installed version is below the minimum in the Windows ML catalog; otherwise they load the installed version without checking for a newer one.
- Like `EnsureReadyAsync()`, the per-provider methods don't register the EP with ONNX Runtime; call `TryRegister()` afterward. Progress and completion handlers run on a thread-pool thread. `ExecutionProviderReadyResultState.SuccessWithoutUpdate` means the EP is ready at its installed version but wasn't updated.
- `UpdateAndRegisterCertifiedAsync()` returns the EPs it registered, but the list doesn't indicate which were updated; an EP that isn't installed and can't be acquired isn't registered. If the device is offline it registers the installed versions. Its progress is a fraction from 0 to 1 (as with `EnsureAndRegisterCertifiedAsync()`); the per-provider methods report progress from 0 to 100.
- Once an EP is loaded, its binaries are pinned and can't be replaced in the running process. `TryUpdateAndEnsureReadyAsync()` keeps the loaded EP and reports `SuccessWithoutUpdate` with `E_ILLEGAL_STATE_CHANGE`; `EnsureReadyAsync(minimumVersion)` succeeds if the loaded version meets the minimum, otherwise fails with `ERROR_PRODUCT_VERSION`. Call these before the EP is loaded (for example at app startup) or restart the process; other processes keep the version they loaded.
- To require a specific version of an EP Windows ML doesn't distribute, use `EnsureReadyAsync(minimumVersion)`. An EP included in the Windows ML package has no package version, so only a minimum version of 0.0.0.0 is met.
- Flat-C: `WinMLEpTryUpdateAndEnsureReady` returns `S_OK` whenever the EP is ready and reports the update result through an `updateResult` output (the async form through `WinMLEpTryUpdateAndEnsureReadyGetResult`). The minimum-version functions return the same codes as `EnsureReadyAsync(minimumVersion)`. `WinMLEpVersion` maps to the first three parts of the MSIX package version with the revision treated as 0; each part must be from 0 to 65535 or the call fails with `E_INVALIDARG`. Blocking forms can wait for a download, so don't call them on a UI thread.
- Check the installed version with `Get-AppxPackage MicrosoftCorporationII.WinML.*` (see [Check EP versions](./check-ep-versions.md)); release history is on the [Windows ML Execution Provider Releases](https://github.com/microsoft/WindowsML/wiki/Windows-ML-Execution-Provider-Releases) wiki page.
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/update-execution-providers (retrieved 2026-12-10; page updated 2026-11-21)

## Related

- [Check EP versions](./check-ep-versions.md)
- [Install execution providers](./install-execution-providers.md)
- [Windows ML execution providers](./supported-execution-providers.md)
- [Common execution provider download issues](./execution-provider-errors.md)
