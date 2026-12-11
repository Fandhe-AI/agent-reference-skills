# Set up a project for the Windows ML Runtime API

Configure a native C++, C#, or Python project to use the experimental Windows ML Runtime API and create an `IWinMLRuntime` instance.

## Signature / Usage

C# project file (the package has no C# APIs yet; bindings are generated with CsWin32 and a wrapper is copied by hand):

```xml
<PropertyGroup>
  <TargetFramework>net8.0-windows10.0.19041.0</TargetFramework>
  <RuntimeIdentifier>win-x64</RuntimeIdentifier>
  <AllowUnsafeBlocks>true</AllowUnsafeBlocks>
</PropertyGroup>
<ItemGroup>
  <PackageReference Include="Microsoft.Windows.AI.MachineLearning" Version="2.9.42-experimental" />
  <PackageReference Include="Microsoft.Windows.CsWin32" Version="0.3.369" PrivateAssets="all" />
</ItemGroup>
```

C# initialization:

```csharp
// Temporary: WinMLRuntime and the other wrapper types in the WinMLSamples.Runtime
// namespaces aren't in the Windows ML package yet. Copy the wrapper files from
// https://github.com/microsoft/WindowsML/tree/main/Samples/Runtime/shared/csharp
// into your project. A future update will include the C# APIs natively.
using WinMLSamples.Runtime;

using WinMLRuntime runtime = WinMLRuntime.Create();

Console.WriteLine("Created the Windows ML Runtime.");
```

C++ (native Visual C++ projects): add this property group near the top of the `.vcxproj`, before the first `Microsoft.Cpp.*` import:

```xml
<PropertyGroup Label="NuGet">
  <RestoreProjectStyle>PackageReference</RestoreProjectStyle>
  <NuGetTargetMoniker>native,Version=v0.0</NuGetTargetMoniker>
  <NuGetTargetPlatformIdentifier>Windows</NuGetTargetPlatformIdentifier>
  <NuGetTargetPlatformVersion>$(WindowsTargetPlatformVersion)</NuGetTargetPlatformVersion>
</PropertyGroup>
```

C++ initialization:

```cpp
// Copyright (C) Microsoft Corporation. All rights reserved.

#include <Windows.h>
#include <winrt/base.h>

#include <WinMLRuntime.h>

#pragma comment(lib, "windowsapp.lib")

int wmain()
{
    winrt::com_ptr<IWinMLRuntime> runtime;
    winrt::check_hresult(WinMLCreateRuntime(
        __uuidof(IWinMLRuntime),
        runtime.put_void()));

    return 0;
}
```

Python install (exact pre-release version, so pip accepts it without `--pre`):

```text
pip install "windowsml==2.9.42a0"
```

Python initialization (`main.py`, run with `python main.py`):

```python
from windowsml.runtime import Runtime

# Create the Windows ML Runtime. The context manager releases it when the block ends.
with Runtime() as runtime:
    print("Created the Windows ML Runtime.")
```

## Options / Props

| Feature | Install (Python) |
|------|-------------|
| ONNX Runtime models, such as a composed Task model | `pip install "windowsml[with-ort]==2.9.42a0"` |
| GGUF models with llama.cpp, including `IWinMLLlamaModelLoader` | `pip install "windowsml-llama-core==2.9.42a0"` |

## Notes

- Experimental and **not supported** for production; apps trying out this API should not be published to the Microsoft Store.
- Prerequisites (all languages): a Windows version supported by the `Microsoft.Windows.AI.MachineLearning` package (see the Windows ML deployment requirements) and the experimental NuGet package `2.9.42-experimental` of `Microsoft.Windows.AI.MachineLearning`. Windows ML 2.9 adds the CGC backend and Tasks that take a model.
- C# prerequisites: .NET 8 SDK or later; a console project targeting `net8.0-windows10.0.19041.0` or later; [CsWin32](https://github.com/microsoft/CsWin32) 0.3.369 or later (earlier versions generate `IUnknown*` parameters, such as the adapter `CreateExecutionTargetFromAdapter` takes, as `IUnknown` values instead of pointers).
- C# bindings: the package includes Win32 metadata for the Runtime and Task APIs (`metadata\win32\Microsoft.Windows.AI.MachineLearning.Runtime.winmd`); CsWin32 generates unmanaged bindings from it. Set `WinMLEnableRuntimeCsWin32Metadata` to `false` to opt out. The Server API isn't included in the metadata. Set the runtime identifier to `win-x64` or `win-arm64` to match the process architecture.
- C# wrapper: copy the `Runtime` folder, `NativeMethods.txt`, and `NativeMethods.json` from the Windows ML samples repository (`Samples/Runtime/shared/csharp`) into your project. The wrapper (namespaces `WinMLSamples.Runtime` and `WinMLSamples.Runtime.Tasks`) gives an idiomatic surface (`IDisposable` objects, .NET exceptions that keep the `HRESULT`, `IAsyncEnumerable<T>` token streams). It is sample code, not a supported API; you maintain it until the C# APIs ship in the package.
- C++ prerequisites: Visual Studio 2022 or later with **Desktop development with C++**; a native C++ console project; for the doc samples, C++20 (`/std:c++20`) and the `Microsoft.Windows.CppWinRT` package. C++20 and C++/WinRT are requirements of the documentation samples, not of the Runtime API, which is a native COM-style ABI also consumable from C or C++ via raw COM, WRL, WIL, or another COM helper. The package supplies the Runtime headers, import libraries, and self-contained DLLs. For CMake and deployment options see "Self-contained installation" in the Windows ML distribution docs.
- Python prerequisites: Python 3.10 or later and the `windowsml` wheel `2.9.42a0` (matches the `2.9.42-experimental` NuGet package). The wheel might not be available via pip yet; check the Windows ML GitHub Releases page for an alternative.
- The CPU execution target is the baseline; GPU and NPU availability depends on device, platform capabilities, and installed execution backend.
- Build for the architecture matching the runtime identifier or package assets (for example `win-x64` / `Release|x64`); a successful build confirms the bindings or headers and import library were found and the DLLs were copied beside the executable.
- Previous revision of this page (retrieved 2026-10-16) covered C++ only and used `2.7.2021-experimental`.
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/runtime/get-started (retrieved 2026-12-10; page updated 2026-11-20)

## Related

- [Windows ML Runtime API overview](./runtime-overview.md)
- [Run a model with the Windows ML Runtime API](./runtime-tutorial.md)
- [Windows ML Runtime API concepts](./runtime-concepts.md)
