# What is MSIX?

MSIX is the modern Windows app packaging format. For compatible Windows apps, it provides package-managed installation and removal, support for updates, and access to Windows platform features that require a package identity.

## Signature / Usage

An MSIX package declares the identity Windows uses to identify the app. Some Windows APIs and extension points require package identity; check the requirements for the scenario (see [APIs Requiring Package Identity](../package-identity/apis-requiring-package-identity.md)).

Choose packaging and distribution separately. Microsoft Store and enterprise management tools also support other installer formats; MSIX is not a prerequisite for every distribution channel.

## Options / Props

| Feature | Description |
|---------|-------------|
| Reliable install/uninstall | 99.96% install success rate; guarantees a clean uninstall with no leftover files or registry entries |
| Differential updates | Only changed 64 KB blocks are downloaded on update |
| Disk space efficiency | Shared files across apps are managed by Windows; each app remains independent |
| Containerized execution | Apps run in a lightweight container with virtual file system/registry; see [MSIX Containerization Overview](./msix-containerization-overview.md) |
| Enterprise-ready | Full support for deployment via Intune, Configuration Manager, Enterprise Modern App Management CSP |

## Notes

- Inside a package there are two groups of files (as of the 2026-09-30 revision of the source page):
  - Payload files: files stored in and delivered by the package (executable code, libraries, assets, configuration files, resources).
  - Footprint files: package metadata and infrastructure files that describe, validate, or support the payload. Core footprint files are `AppxManifest.xml` (identity, dependencies, capabilities, visual elements, extension points), `AppxBlockMap.xml` (files with cryptographic hashes per 64 KB block, used for differential updates and integrity verification), and `AppxSignature.p7x` (the package signature). Other footprint files exist only when the package uses the corresponding feature, for example `AppxContentGroupMap.xml` (content groups for a streaming install) and `AppxMetadata\CodeIntegrity.cat` (code-integrity metadata).
- The Windows packaging APIs distinguish payload files from footprint files.
- All MSIX packages must be signed before installation (`AppxSignature.p7x`).
- For an app you maintain, build the MSIX package from source code or application binaries as part of the release process (partner tools, Visual Studio, or command-line tools such as `makeappx.exe`). If you only have an installer, choose a conversion tool or packaging service (see [MSIX Packaging Tool](./msix-packaging-tool.md) and the third-party section of [Migrating from Legacy Installers](./migrate-from-legacy-installers.md)).
- WinApp CLI (`/windows/apps/dev-tools/winapp-cli/`) is a public preview.
- This applies only to Windows client app packaging (MSIX). It is unrelated to Store submission/certification content, which lives outside this scope.
- Source: https://learn.microsoft.com/en-us/windows/msix/overview (ms.date 2026-12-03, msix-docs `d0ff3bc`; fetched 2026-12-23).

## Related

- [MSIX Containerization Overview](./msix-containerization-overview.md)
- [MSIX Package Structure](./package-structure.md)
- [Package Manifest Schema](./package-manifest-schema.md)
- [Visual Studio Packaging Project](./vs-packaging-project.md)
- [MSIX Packaging Tool](./msix-packaging-tool.md)
- [MSIX Package Types](./package-types.md)
- [Package Storage Volumes](../deployment/package-volumes.md)
- [Package Registration and Lifetime](../deployment/package-lifetime.md)
