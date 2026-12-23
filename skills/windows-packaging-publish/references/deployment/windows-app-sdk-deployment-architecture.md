# Windows App SDK Deployment Architecture

High-level architecture and key terms for how apps consume the Windows App SDK runtime: framework-dependent vs. self-contained, and the packages/components involved.

## Signature / Usage

```xml
<!-- Framework-dependent packaged app: PackageReference generates a PackageDependency
     on the Windows App SDK framework package automatically -->
<ItemGroup>
   <PackageReference Include="Microsoft.WindowsAppSDK" Version="1.8.260209005">
       <IncludeAssets>build</IncludeAssets>
   </PackageReference>
</ItemGroup>
```

## Options / Props

| Term | Definition |
| --- | --- |
| Windows App SDK runtime | The MSIX packages (Framework, Main, Singleton, DDLM) required to use the Windows App SDK. |
| Framework package | Contains binaries used at run time by framework-dependent apps; referenced statically (package manifest) or dynamically (Bootstrapper). The app-local Bootstrapper library is distributed separately. Follows Semantic Versioning 2.0.0. |
| Main package | Contains background tasks that enable automatic Framework package updates from the Microsoft Store. |
| Singleton package | Long-running process for features not in the Framework package (e.g. push notifications). |
| DDLM (Dynamic Dependency Lifetime Manager) | Keeps the dynamically referenced Framework package in use while an unpackaged app runs, on systems where the Bootstrapper uses DDLM rather than OS-native dynamic dependency lifetime management. |
| Bootstrapper | App-local library that locates a compatible installed Framework package and adds it dynamically to an unpackaged process's package graph. Not needed for a static manifest dependency or app-local self-contained binaries. |
| Installer | The `.exe` installer that deploys Framework, Main, Singleton, and DDLM packages. |

Deployment method requirements:

| App deployment method | Requirements |
| --- | --- |
| Packaged (MSIX) | Declare the Framework dependency statically in the package manifest. Use the Deployment API when needed to deploy additional Main and Singleton packages. |
| Packaged with external location (sparse package) | Declare the Framework dependency statically with `<PackageDependency>` in `AppxManifest.xml`; ensure the required runtime packages are installed (Installer or MSIX packages). No Bootstrapper initialization for the static dependency. |
| Unpackaged | Install the runtime packages (Installer or MSIX packages); establish the Framework dependency dynamically with the Bootstrapper API (auto-initialization or explicit calls). |

## Notes

- These concepts apply primarily to **framework-dependent** apps. Self-contained deployment is an alternative for all three packaging options and needs no Framework MSIX dependency or Bootstrapper initialization for the app-local binaries; additional feature dependencies are separate.
- MSIX deployment goes through three stages: **Index** (per-machine, parses manifest) → **Stage** (per-machine, extracts payload) → **Register** (per-user). "Install" is informal — the deployment engine has no formal "Install" concept.
- Packaged apps require the VCLibs framework package dependency; unpackaged apps require the Visual C++ Redistributable.
- Source: https://learn.microsoft.com/en-us/windows/apps/windows-app-sdk/deployment-architecture (ms.date 2026-11-18, windows-dev-docs `9faccce`; fetched 2026-12-23).

## Related

- [Windows App SDK deployment guide for framework-dependent packaged apps](./windows-app-sdk-deploy-packaged-apps.md)
- [Windows App SDK deployment guide for framework-dependent unpackaged apps](./windows-app-sdk-deploy-unpackaged-apps.md)
- [Use the Windows App SDK bootstrapper API](./windows-app-sdk-bootstrapper-api.md)
- [Windows App SDK deployment guide for self-contained apps](./windows-app-sdk-self-contained-deploy.md)
