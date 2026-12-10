# Tutorial: Bootstrapper API in an Unpackaged App

Step-by-step tutorial configuring an unpackaged framework-dependent C# or C++ console app to explicitly call the bootstrapper API and use Windows App SDK features such as `ResourceManager`.

## Signature / Usage

```csharp
using System;
using Microsoft.Windows.ApplicationModel.DynamicDependency;

class Program
{
    static void Main(string[] args)
    {
        Bootstrap.Initialize(0x00010005); // Windows App SDK 1.5
        Console.WriteLine("Hello, World!");
        Bootstrap.Shutdown();
    }
}
```

```cpp
#include <iostream>
#include <windows.h>
#include <MddBootstrap.h>

int main()
{
    const UINT32 majorMinorVersion{ 0x00010005 };
    PCWSTR versionTag{ L"" };
    const PACKAGE_VERSION minVersion{};

    const HRESULT hr{ MddBootstrapInitialize2(majorMinorVersion, versionTag, minVersion, MddBootstrapInitializeOptions_None) };
    if (FAILED(hr)) { return hr; }

    std::cout << "Hello, World!\n";
    MddBootstrapShutdown();
}
```

## Options / Props

| Parameter | Description |
|---|---|
| `majorMinorVersion` | Hex-encoded major.minor version of the Windows App SDK, e.g. `0x00010005` = 1.5, `0x00010006` = 1.6. |
| `versionTag` | Optional version tag string (empty for stable). |
| `minVersion` | Minimum acceptable `PACKAGE_VERSION`. |
| `options` | `MddBootstrapInitializeOptions` value taken by `MddBootstrapInitialize2` (`MddBootstrapInitializeOptions_None` for default behavior). |

## Notes

- The dynamic dependencies and bootstrapper APIs fail when called from an elevated process — don't launch Visual Studio elevated when testing.
- This is the *explicit* alternative to auto-initialization; use it for advanced needs like custom error handling or targeting a specific Windows App SDK version. For an unpackaged framework-dependent executable, `<WindowsPackageType>None</WindowsPackageType>` enables the auto-initializer by default, so the tutorial's `.csproj` / `.vcxproj` sets `<WindowsPackageType>None</WindowsPackageType>` together with `<WindowsAppSdkBootstrapInitialize>false</WindowsAppSdkBootstrapInitialize>` so the sample controls initialization and shutdown.
- Packaged apps, including apps packaged with external location (sparse packages), can declare the Framework dependency statically with `<PackageDependency>` in `AppxManifest.xml` and don't need Bootstrapper initialization. Self-contained apps don't need a Framework MSIX dependency or Bootstrapper initialization for app-local Framework binaries.
- In the official C++ tutorial, COM is initialized on the calling thread (`CoInitializeEx`) before the Bootstrapper initialization and balanced with `CoUninitialize` after `MddBootstrapShutdown`; the snippet above omits that for brevity.
- WinUI doesn't support the `AnyCPU` platform — set the solution platform to x64 (or another concrete architecture) explicitly.
- For WPF projects, see "Use the Windows App SDK in an existing project" instead of this tutorial.
- Source: https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/tutorial-unpackaged-deployment (docs commit f8dda71, page ms.date 11/18/2026; fetched 2026-12-10). The official page was retitled "Tutorial: Use the bootstrapper API in an unpackaged app"; its console projects are now unpackaged (previously described as WinUI projects packaged with external location or unpackaged).

## Related

- [Use the Windows App SDK Runtime (Bootstrapper API)](./use-windows-app-sdk-run-time.md)
- [Deployment Guide for Unpackaged Apps](./deploy-unpackaged-apps.md)
