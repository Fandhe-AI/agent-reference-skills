---
source: https://firebase.google.com/docs/crashlytics/web/get-started
---

# Crashlytics commands

Set up Crashlytics for a web app and upload its source maps with the Firebase CLI.

## Signature / Usage

### Set up a web app

```bash
firebase crashlytics:setup \
  --app FIREBASE_APP_ID \
  --project PROJECT_ID
```

### Upload source maps

Snippet taken from https://firebase.google.com/docs/crashlytics/web/get-deobfuscated-reports

```bash
firebase crashlytics:sourcemap:upload \
  --project PROJECT_ID \
  --app FIREBASE_APP_ID \
  --debug DIRECTORY
```

## Options / Props

| Command | Purpose |
| --- | --- |
| `crashlytics:issues:get <issueId>` | Details of an issue |
| `crashlytics:issues:update <issueId> --state <state>` | Open, close, or mute an issue |
| `crashlytics:reports:list` | Available reports of an app |
| `crashlytics:reports:get <report>` | One report, such as top issues or top versions |
| `crashlytics:events:list` | Most recent events |
| `crashlytics:notes:create --issue-id <issueId> --note <text>` | Add a note to an issue |

## Notes

- All commands in the table also take `--app <appId>`. Most reading commands can write raw JSON with `-o <path>`.
- `sourcemap:upload` does not fail when single files fail. With `--clean` it deletes the uploaded source maps; check for remaining `.js.map` files before you deploy.
- The table comes from the `firebase-tools` 16.0.1 source. The commands were not run.
- Source: https://firebase.google.com/docs/crashlytics/web/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/crashlytics/web/get-deobfuscated-reports (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get deobfuscated reports](../references/crashlytics/web-get-deobfuscated-reports.md)
- [Get started on web](../references/crashlytics/web-get-started.md)
