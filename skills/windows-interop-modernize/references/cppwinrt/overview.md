# C++/WinRT Overview

C++/WinRT is a standard C++17 language projection for Windows Runtime (WinRT) APIs, implemented as a header-file-based library. It's Microsoft's recommended replacement for C++/CX and the Windows Runtime C++ Template Library (WRL).

## Signature / Usage

```cppwinrt
#include <winrt/Windows.Foundation.h>

using namespace winrt;
using namespace Windows::Foundation;

int main()
{
    winrt::init_apartment();
    Uri contosoUri{ L"http://www.contoso.com" };
}
```

## Notes

- With C++/WinRT you can both *consume* and *author* Windows Runtime APIs using standard C++17, without COM-style programming.
- The Windows SDK includes C++/WinRT (since 10.0.17134.0 / Windows 10 version 1803). The **Microsoft.Windows.CppWinRT** NuGet package provides the `cppwinrt.exe` tool and MSBuild support.
- Three main scenarios: consuming Windows APIs and types, authoring Windows APIs and types, and XAML applications (a combination of consuming and authoring).
- C++/WinRT projects require `/std:c++17` (or later) and `/bigobj`.
- Coroutines: the Learn documentation mentions `/await`, but C++/WinRT 3.x (`Microsoft.Windows.CppWinRT`) removed support for pre-standard coroutines (`/await` and `<experimental/coroutine>`). Standard coroutines are available by default from C++20; with C++17 use `/await:strict`, which the package's targets add automatically when the language standard is `stdcpp17` unless `CppWinRTEnableCpp17Coroutines` is `false`.
- Distinct from C++/CX (`ref class`, hat `^` references, `ref new`) — see `move-to-winrt-from-cx.md` for the mapping between the two projections.
- This skill's guidance targets both UWP (`Windows.UI.Xaml`) and WinUI 3 / Windows App SDK (`Microsoft.UI.Xaml`) code paths; substitute namespaces as noted per page.
- C++/WinRT 3.x can also generate per-namespace C++20 modules (`import winrt.Windows.Foundation;`) with `CppWinRTBuildModule`; this needs the MSVC v145 toolset or later and `/std:c++20` or later.
- The latest 3.1 release is NuGet package version 3.1.261203.4; its GitHub release tag is `3.1.261204.4`.
- Source: https://github.com/microsoft/cppwinrt/releases/tag/3.0.260520.1, https://github.com/microsoft/cppwinrt/blob/3.1.261204.4/nuget/modules.md, https://github.com/microsoft/cppwinrt/blob/3.1.261204.4/nuget/Microsoft.Windows.CppWinRT.targets, https://www.nuget.org/packages/Microsoft.Windows.CppWinRT/3.1.261203.4 (fetched 2026-12-23)

## Related

- [Get Started](./get-started.md)
- [Move to C++/WinRT from C++/CX](./move-to-winrt-from-cx.md)
- [Consume APIs](./consume-apis.md)
- [Author APIs](./author-apis.md)
