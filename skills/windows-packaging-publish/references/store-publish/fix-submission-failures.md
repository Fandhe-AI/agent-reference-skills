# Fix Store Submission and Certification Failures

Symptom tables organized by where a Microsoft Store submission stopped: local testing, package upload in Partner Center, or certification.

## Signature / Usage

Snippet taken from https://learn.microsoft.com/en-us/windows/uwp/debug-test-perf/windows-app-certification-kit (test an app that is already installed on the test computer):

```console
appcert.exe reset
appcert.exe test -packagefullname [package full name] -reportoutputpath [report file name]
```

## Options / Props

Local testing and the Windows App Certification Kit:

| Symptom | Likely cause | Fix |
|---|---|---|
| Package does not install on a test device | Signing certificate not trusted by the device | Install the development certificate on the test device |
| App installs but closes immediately | Missing runtime dependency (such as the Windows App SDK runtime) | Declare and deploy runtime dependencies for the deployment model, including Visual C++ runtime prerequisites |
| Certification Kit reports failures | Varies by test | Fix each failure; the same issues usually fail certification |

Package upload in Partner Center:

| Symptom | Likely cause | Fix |
|---|---|---|
| Identity or publisher error | Manifest `Name` or `Publisher` differs from Partner Center | Copy the values from **Product identity** |
| "The name found in the package is not one of your reserved app names." | Manifest display name is not reserved | Use a reserved name, or reserve it |
| "Your submission contains a package that has the exact same package full name as another package you provided." | Rebuilt with new contents but same version | Increase the version, rebuild, upload |
| Version error | Version format or package combination breaks Store rules | Follow the validation message and package version numbering rules (format, architecture, device targets) |
| Image or asset error | File is not a real PNG, or size requirements not met | See the screenshots and images requirements |

Certification:

| Symptom | Likely cause | Fix |
|---|---|---|
| Policy failure in the report | App or listing does not meet a Store Policy | Read the policy number, fix, resubmit |
| Crash or hang | App failed on the test device | Test on a clean device and fix |
| Privacy policy failure (10.5.1) | No privacy policy URL | Add it on the **Properties** page and resubmit |
| Listing content failure | Screenshots, description, or privacy policy do not meet requirements | Update the listing; listing-only fixes do not always need a new package |
| Crashes or stops responding without a network connection | App assumes it is always online | Handle no-connection cases with a clear message; test with networking off |
| Testers could not reach features behind a sign-in | No test account provided | Add a test account and steps in **Notes for certification** |
| App appears incomplete | Placeholder content, unfinished sections, links to pages under construction | Submit only when finished |

## Notes

- After a fix, rebuild and retest; for updates, raise the version of the package being replaced.
- The source states that a person must review the fix, make Partner Center changes, and approve the resubmission.
- Source: https://learn.microsoft.com/en-us/windows/apps/publish/fix-submission-failures (ms.date 2026-11-10, windows-dev-docs `9faccce`; fetched 2026-12-23).

## Related

- [Store Readiness Checklist](./store-readiness-checklist.md)
- [Resolve Submission Errors](./resolve-submission-errors.md)
- [App Certification Process](./app-certification-process.md)
- [Manage Submission Options](./manage-submission-options.md)
