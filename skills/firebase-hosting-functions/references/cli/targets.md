---
source: https://firebase.google.com/docs/cli/targets
---

# Deploy targets

Short names that you define for Hosting sites, Cloud Storage buckets, or Realtime Database instances, so that `firebase.json` and CLI commands can address one resource or a group of resources.

## Signature / Usage

Run the commands from the root of the project directory. `firebase.json` must exist.

### Apply a target

```text
firebase target:apply TYPE TARGET_NAME RESOURCE_IDENTIFIER...
```

One target per Hosting site:

```bash
firebase target:apply hosting blog myapp-blog
firebase target:apply hosting app myapp-app
```

One target for several buckets that share Security Rules:

```bash
firebase target:apply storage main myproject.firebasestorage.app myproject-eu myproject-ja
```

### Refer to the targets in `firebase.json`

Corrected: the official example shows two root objects, comments, and a `[...]` placeholder, which are not valid JSON. The objects are merged, and the comments and the placeholder are removed.

```json
{
  "hosting": [
    {
      "target": "blog",
      "public": "blog/dist"
    },
    {
      "target": "app",
      "public": "app/dist"
    }
  ],
  "storage": [
    {
      "target": "main",
      "rules": "storage.main.rules"
    }
  ]
}
```

### List, remove, and clear

```bash
firebase target
firebase target:remove storage myproject-eu
firebase target:clear hosting blog
```

These commands change only `.firebaserc`. They do not delete the site, bucket, or database, and do not ask for confirmation.

### Test and deploy one target

```bash
firebase emulators:start --only hosting:blog
```

```bash
firebase deploy --only hosting:blog
firebase deploy --only storage:main
```

Preview channel:

```bash
firebase hosting:channel:deploy CHANNEL_ID --only blog
```

## Options / Props

| `TYPE` | `RESOURCE_IDENTIFIER` | Target name for |
| --- | --- | --- |
| `hosting` | `SITE_ID` | One site |
| `storage` | Bucket name | One or more buckets that share rules |
| `database` | Database instance ID | One or more instances that share rules |

| `--only` value | `firebase deploy` | `firebase emulators:start` |
| --- | --- | --- |
| `hosting:TARGET_NAME` | Content and configuration of the site, to the **live** channel | That site |
| `storage:TARGET_NAME` | Rules file of the target | Storage emulator with the rules of **all** storage targets |
| `database:TARGET_NAME` | Rules file of the target | Rules file of the target |

## Notes

- Targets are stored in `.firebaserc` for the **active project**. With several projects, apply the targets in each one; check the active project with `firebase use`.
- A resource belongs to one target of a type. When you apply another target to it, the CLI removes it from the earlier target and prints a warning.
- `firebase deploy` without `--only` deploys every target in `firebase.json`.
- Corrected: the official page says that `emulators:start --only storage:TARGET_NAME` emulates only the rules of that target. In `firebase-tools` 16.0.1 the target name selects the Storage emulator, but the emulator loads the rules of all storage entries.
- Source: https://firebase.google.com/docs/cli/targets (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Firebase CLI](./overview.md)
- [Share project resources across multiple sites](../hosting/multisites.md)
- [Install and configure the emulators](../emulator-suite/install_and_configure.md)
