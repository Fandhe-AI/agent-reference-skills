# Microsoft Store Readiness Checklist (MSIX)

Checks to run before uploading an MSIX package to Partner Center. A submission can stop at local testing, at upload validation, or during certification. MSI/EXE installers have their own requirements.

## Signature / Usage

Snippet taken from https://learn.microsoft.com/en-us/windows/uwp/debug-test-perf/windows-app-certification-kit (test a package that is not installed; run from the Windows App Certification Kit directory in an admin command window, in an active user session):

```console
appcert.exe reset
appcert.exe test -appxpackagepath [package path] -reportoutputpath [report file name]
```

## Options / Props

| Area | Check |
|---|---|
| Account | Developer account created and verified; app name reserved; for command-line updates, a Microsoft Entra ID tenant is associated |
| Identity | Manifest `Identity/Name`, `Identity/Publisher`, `Properties/PublisherDisplayName` match the **Product identity** page; manifest display name matches a reserved name |
| Version | Four parts (Major.Minor.Build.Revision), following the version rules; an update is higher than the package it replaces (same-version packages for different architectures and lower-version packages for additional device targets are also supported) |
| Build | Release configuration, not Debug |
| Signing | No own certificate needed for Store distribution (the Store signs); a development certificate is for local testing only, not for distribution outside the Store |
| Dependencies | Runtime dependencies declared and deployed for the deployment model (framework-dependent Windows App SDK apps: see the packaged apps guide, including Visual C++ runtime prerequisites) |
| Capabilities | Only those the app uses; be ready to explain restricted capabilities |
| Listing | Logos and screenshots are real PNG files; screenshots show the current version; description and features complete; age ratings questionnaire ready |
| Privacy policy | Win32 and Desktop Bridge apps (including packaged WinUI 3, WPF, Windows Forms) always need a URL; other apps need one if they access, collect, or transmit personal information, or when required by law |
| Local test | Install the release package on a clean device or VM with only documented prerequisites (and, for sideload testing, the public development certificate); app launches and works; Windows App Certification Kit run and failures fixed or understood; core scenarios tested with keyboard and screen reader |

## Notes

- After a fix, rebuild and retest; for updates, raise the version of the package being replaced.
- The source states that a person must review the listing, complete account and agreement steps, and confirm every submission.
- Source: https://learn.microsoft.com/en-us/windows/apps/publish/store-readiness-checklist (ms.date 2026-11-10, windows-dev-docs `9faccce`; fetched 2026-12-23).

## Related

- [Fix Submission Failures](./fix-submission-failures.md)
- [App Package Requirements](./app-package-requirements.md)
- [Developer Account](./developer-account.md)
- [Packaged apps deployment](../deployment/windows-app-sdk-deploy-packaged-apps.md)
