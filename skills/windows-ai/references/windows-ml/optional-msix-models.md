# Distribute models with optional MSIX packages

Ship a model in a content-only optional MSIX package: it holds model files and no app code. The app acquires it, installs it with the Windows package manager, and loads the model from the package's install location.

## Signature / Usage

Optional package manifest (`AllowExecution` false, `MainPackageDependency` naming the main package):

```xml
<Package xmlns="http://schemas.microsoft.com/appx/manifest/foundation/windows10"
         xmlns:uap3="http://schemas.microsoft.com/appx/manifest/uap/windows10/3"
         xmlns:uap6="http://schemas.microsoft.com/appx/manifest/uap/windows10/6"
         IgnorableNamespaces="uap3 uap6">
  <Identity Name="Contoso.MyApp.Model" Publisher="CN=Contoso"
            Version="1.0.0.0" ProcessorArchitecture="neutral" />
  <Properties>
    <DisplayName>Contoso model content</DisplayName>
    <PublisherDisplayName>Contoso</PublisherDisplayName>
    <Logo>Assets\StoreLogo.png</Logo>
    <uap6:AllowExecution>false</uap6:AllowExecution>
  </Properties>
  <Resources><Resource Language="en-us" /></Resources>
  <Dependencies>
    <TargetDeviceFamily Name="Windows.Desktop" MinVersion="10.0.17763.0" MaxVersionTested="10.0.22621.0" />
    <uap3:MainPackageDependency Name="Contoso.MyApp" />
  </Dependencies>
</Package>
```

Stage each package in its own folder (manifest at the root) and pack it:

```powershell
$sdk = "${env:ProgramFiles(x86)}\Windows Kits\10\bin\10.0.26100.0\x64"

# Pack the optional package that contains the model files.
& "$sdk\makeappx.exe" pack /d .\stage\Optional /p .\artifacts\unsigned\Optional.msix /o

# Pack the main app package.
& "$sdk\makeappx.exe" pack /d .\stage\Main /p .\artifacts\unsigned\Main.msix /o
```

Verify the SHA-256 hash and install while the file stays open and read-locked:

```csharp
using System.Security.Cryptography;
using Windows.Management.Deployment;

// path is the downloaded Optional.msix; expectedSha256 comes from your model metadata.
using var file = new FileStream(path, FileMode.Open, FileAccess.Read, FileShare.Read);
string hash = Convert.ToHexString(await SHA256.HashDataAsync(file));
if (!string.Equals(hash, expectedSha256, StringComparison.OrdinalIgnoreCase))
{
    throw new InvalidDataException("The downloaded MSIX SHA-256 doesn't match the expected hash.");
}

// Keep the verified file open and read-locked while Windows validates and installs it.
await new PackageManager().AddPackageAsync(new Uri(path), null, DeploymentOptions.None);
```

Resolve the model path from the installed package:

```csharp
using Windows.ApplicationModel;
using Windows.Management.Deployment;

Package? optional = new PackageManager()
    .FindPackagesForUserWithPackageTypes("", PackageTypes.Optional)
    .SingleOrDefault(p => p.Id.Name == "Contoso.MyApp.Model" &&
                          p.Id.Publisher == "CN=Contoso");

if (optional is null || !optional.Status.VerifyIsOK())
{
    throw new InvalidOperationException("The optional model package isn't installed or isn't healthy.");
}

string modelPath = Path.GetFullPath(
    Path.Combine(optional.InstalledLocation.Path, "Models", "demo.onnx"));

if (!File.Exists(modelPath))
{
    throw new FileNotFoundException("The optional package doesn't contain the model file.", modelPath);
}

// Pass modelPath to Windows ML or ONNX Runtime to create your inference session.
```

Remove only the optional package (the main app stays installed):

```csharp
await new PackageManager().RemovePackageAsync(optional.Id.FullName);
```

## Options / Props

| Requirement | Detail |
| --- | --- |
| OS | Windows 10 version 1809 (build 17763) or later. The sample targets x64 and was tested on Windows 11. |
| Main app | Runs with package identity (MSIX). The sample uses a full-trust desktop app; AppContainer apps need the restricted `packageManagement` capability to use these deployment APIs. |
| Tools | Windows SDK (`MakeAppx.exe`, `SignTool.exe`); the sample uses 10.0.26100.0. |
| Signing | Code-signing certificate whose subject matches `Publisher` in both manifests; Windows installs only signed packages. |
| Order | The optional package must have the same publisher as the main package, which must already be installed. |

| Manifest item | Rule |
| --- | --- |
| `Publisher` | Exactly matches the main package publisher and the signing certificate subject. |
| `MainPackageDependency Name` | Matches the main package's `Identity Name`. |
| `Logo` | Required even without an app; include the file in the optional package. |
| `ProcessorArchitecture` | Can be `neutral` for model-only content. |

## Notes

- Download for installation: require HTTPS, don't follow redirects automatically, limit redirects and package size, download to a temporary location, compare the SHA-256 with the hash you publish, then call `PackageManager.AddPackageAsync` on the verified file. Keep it open and read-locked while Windows validates and installs it.
- Package deployment can close the running app; check the package status again after restart.
- Match the package by both name and publisher; check `Id.Version` if you version models. The install location is read-only and Windows-managed, so don't hard-code or write to it.
- Removing the package disables dependent features; update status and UI. Users also see it under **Apps** > **Installed apps** > app > **Advanced options** > **App add-ons & downloadable content**.
- The [OptionalMsixMinimal sample](https://github.com/microsoft/WindowsML/tree/main/Samples/OptionalMsixMinimal) creates and trusts a **development** certificate. Use that trust only for development; remove it with `Certificate.ps1 -Action RemoveTrust` (`Cleanup.ps1` removes the packages). For production signing see the [MSIX signing guide](https://learn.microsoft.com/en-us/windows/msix/package/sign-msix-package-guide).
- Source: https://learn.microsoft.com/en-us/windows/ai/new-windows-ml/optional-msix-models (retrieved 2026-12-23; page updated 2026-12-14)

## Related

- [Distribute models for Windows ML](./model-distribution.md)
- [Model catalog](./model-catalog.md)
- [Model compilation](./model-compilation.md)
