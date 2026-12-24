# CsWin32 Source Generator

`Microsoft.Windows.CsWin32` is a Roslyn source generator that produces strongly-typed C# P/Invoke and COM-interop bindings for Win32 APIs from Microsoft's `win32metadata` (`.winmd`), removing the need to hand-write `DllImport`/`LibraryImport` declarations.

## Signature / Usage

```xml
<!-- .csproj -->
<ItemGroup>
  <PackageReference Include="Microsoft.Windows.CsWin32" Version="*" PrivateAssets="all" />
</ItemGroup>
```

`NativeMethods.txt` in the project directory lists the APIs to generate bindings for (lines starting with `//` are comments):

```text
CreateWindowEx
RegisterClassEx
GetMessage
DefWindowProc
MessageBox
```

```csharp
// Generated bindings become available under the Windows.Win32 namespace
using Windows.Win32;
using Windows.Win32.Foundation;

PInvoke.MessageBox(default(HWND), "Hello", "Title", 0);
```

For a CsWin32-generated `SafeHandle` owner received from another component or as a parameter, acquire a scoped reference with `Lease()` (requires C# 9 or later). BCL wrappers such as `SafeFileHandle` retain their existing APIs. Keep the lease a `using` local, and do not let `lease.Value` or `DangerousValue` escape that scope.

The following example also needs `SHGetKnownFolderPath` and `PathFileExists` added to `NativeMethods.txt`; `SHGetKnownFolderPath` supplies the `CoTaskMemFreePWSTRSafeHandle` type:

```csharp
using Windows.Win32;

static bool PathExists(CoTaskMemFreePWSTRSafeHandle path)
{
    using var lease = path.Lease();
    return PInvoke.PathFileExists(lease.Value);
}
```

## Options / Props

| Name | Description |
|------|-------------|
| `NativeMethods.txt` | Project file listing the exact Win32 functions/types/constants to generate |
| `NativeMethods.json` | Optional configuration file (e.g. target class name, allowed marshalling styles) |
| `$(ProjectName).NativeMethods.txt` / `.json` | Also discovered automatically; the shared file names remain supported |
| `DangerousValue` (on CsWin32-generated SafeHandles) | The value with its original native type; reading it does not acquire a reference to keep the resource alive |
| `Lease()` (on CsWin32-generated SafeHandles) | Pairs `DangerousAddRef` and `DangerousRelease`; the resource is not released through another alias until the lease ends |
| `CsWin32RunAsBuildTask` | MSBuild property that runs CsWin32 as a build task so that `GeneratedComInterface` and `LibraryImport` source generators can process its output |
| `allowMarshaling` (`NativeMethods.json`) | Set to `false` to avoid generated code that relies on the runtime marshaler |
| Generated namespace | `Windows.Win32.*`, mirroring the win32metadata structure |

## Notes

- Generates bindings only at compile time; adds no extra runtime assembly dependency.
- Produces developer-friendly overloads (e.g. `SafeHandle`-returning variants) in addition to raw P/Invoke signatures.
- Complements, rather than replaces, `windows-rs` in Rust codebases — CsWin32 is C#/.NET only.
- Prerequisites: the .NET 8 SDK or Visual Studio 2022 Update 14 (17.14).
- Corrected from the official docs: the source page writes "Update 14 (16.14)", but Visual Studio 2022 is the 17.x version line (16.x is Visual Studio 2019), so Update 14 is 17.14.
- The lifetime analyzer reports errors for misuse of leases (`PInvoke015`), for `DangerousValue` or a lease's `Value` without a visible scope (`PInvoke016`), for letting a raw resource escape that scope (`PInvoke017`), and for releasing an owned resource directly (`PInvoke018`). It does not track every alias or control-flow path.
- With `PublishAot`, `DisableRuntimeMarshalling`, or `PublishTrimmed`, either set `CsWin32RunAsBuildTask` to `true` (setting `DisableRuntimeMarshalling` to `true` as well is strongly recommended) or set `allowMarshaling` to `false`.
- Source: https://github.com/microsoft/CsWin32/blob/v0.3.382/docfx/docs/getting-started.md (fetched 2026-12-23)

## Related

- [P/Invoke from C# (DllImport / LibraryImport)](./pinvoke-csharp.md)
