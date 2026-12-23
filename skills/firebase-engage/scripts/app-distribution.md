---
source: https://firebase.google.com/docs/app-distribution/ios/distribute-cli
---

# App Distribution commands

Upload builds and manage testers and groups with the Firebase CLI.

## Signature / Usage

### Distribute a build

```bash
firebase appdistribution:distribute test.ipa  \
    --app 1:1234567890:ios:0a1b2c3d4e5f67890  \
    --release-notes "Bug fixes and improvements" --testers-file testers.txt
```

### Testers of the project

```bash
firebase appdistribution:testers:add anothertester@email.com moretesters@email.com
```

This removes access to all releases of the project:

```bash
firebase appdistribution:testers:remove anothertester@email.com moretesters@email.com
```

### Groups

```bash
firebase appdistribution:group:create "QA team" qa-team
```

```bash
firebase appdistribution:testers:add --group-alias=qa-team anothertester@email.com moretesters@email.com
```

```bash
firebase appdistribution:testers:remove --group-alias=qa-team anothertester@email.com moretesters@email.com
```

```bash
firebase appdistribution:group:delete qa-team
```

## Notes

- `--testers` and `--groups` take comma-separated lists; `--groups-file` and `--release-notes-file` read files.
- `appdistribution:testers:list [group]` and `appdistribution:groups:list` show the current state.
- New testers get an email. Use your own test addresses first; the addresses above are placeholders.
- The commands were compared with the `firebase-tools` 16.0.1 source but not run.
- Source: https://firebase.google.com/docs/app-distribution/ios/distribute-cli (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Add and remove testers](../references/app-distribution/add-remove-testers.md)
- [Overview](../references/app-distribution/overview.md)
