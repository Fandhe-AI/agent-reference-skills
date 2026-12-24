---
source: https://firebase.google.com/docs/app-distribution
---

# App Distribution overview

Distribute pre-release iOS and Android builds to trusted testers.

## Signature / Usage

Upload a build and invite testers with the Firebase CLI. Snippet taken from https://firebase.google.com/docs/app-distribution/ios/distribute-cli

```bash
firebase appdistribution:distribute test.ipa  \
    --app 1:1234567890:ios:0a1b2c3d4e5f67890  \
    --release-notes "Bug fixes and improvements" --testers-file testers.txt
```

## Options / Props

| Step | Tools |
| --- | --- |
| Upload an APK, AAB, or IPA | Console, Firebase CLI, fastlane, Gradle (Android), REST API |
| Invite testers | Console, CLI, REST API, [CSV import](./import-testers-csv-files.md) |
| Collect feedback | In-app feedback, Crashlytics for stability |

| `appdistribution:distribute` option | Meaning |
| --- | --- |
| `--app` | Firebase App ID, required |
| `--release-notes`, `--release-notes-file` | Release notes |
| `--testers`, `--testers-file` | Comma-separated email addresses |
| `--groups`, `--groups-file` | Comma-separated group aliases |

## Notes

- Only for mobile apps; web apps are not distributed this way.
- The command sends emails to the testers. Check the tester file before you run it.
- A build is available for 150 days.
- In CI, sign in with a service account instead of a personal token.
- Source: https://firebase.google.com/docs/app-distribution (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Add and remove testers](./add-remove-testers.md)
- [Register iOS devices](./register-additional-devices.md)
