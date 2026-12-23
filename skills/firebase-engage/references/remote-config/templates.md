---
source: https://firebase.google.com/docs/remote-config/templates
---

# Remote Config templates and versioning

A template is the JSON set of parameters and conditions of a project; every publish creates a version that can be retrieved, compared, and rolled back.

## Signature / Usage

Example client template. Snippet taken from https://firebase.google.com/docs/remote-config/templates/client

```json
{
  "conditions": [
    {
      "name": "ios",
      "expression": "device.os == 'ios'"
    }
  ],
  "parameters": {
    "welcome_message": {
      "defaultValue": {
        "value": "Welcome to this sample app"
      },
      "conditionalValues": {
        "ios": {
          "value": "Welcome to this sample iOS app"
        }
      }
    },
    "welcome_message_caps": {
      "defaultValue": {
        "value": "false"
      }
    },
    "header_text": {
      "defaultValue": {
        "useInAppDefault": true
      }
    }
  },
  "version": {
    "versionNumber": "28",
    "updateTime": "2020-05-14T18:39:38.994Z",
    "updateUser": {
      "email": "user@google.com"
    },
    "updateOrigin": "CONSOLE",
    "updateType": "INCREMENTAL_UPDATE"
  }
}
```

Download the active template for source control. Snippet taken from https://firebase.google.com/docs/remote-config/automate-rc

```bash
firebase remoteconfig:get -o remote_config_template.json
```

## Options / Props

| Feature | Client templates | Server templates |
| --- | --- | --- |
| Management tools | Console, Firebase CLI, REST API, Admin SDK | Console, according to the official page |
| Defaults download | XML (Android), PLIST (iOS), JSON (web) | Not applicable |
| Managed values | `experimentValue`, `rolloutValue`, `personalizationValue` | None |

| `version` field | Description |
| --- | --- |
| `versionNumber` | Sequential number |
| `updateTime` | Time of publishing |
| `updateUser` | Who published it |
| `updateOrigin` | `CONSOLE`, `REST_API`, or `ADMIN_SDK_NODE` |
| `updateType` | `INCREMENTAL_UPDATE`, `FORCED_UPDATE`, or `ROLLBACK` |

## Notes

- Client and server templates are maintained independently.
- Up to 300 versions are kept per template type over the lifetime of the project, including the numbers of deleted templates; the earliest are deleted first. Versions older than 90 days are deleted too, except the active one.
- A rollback creates a new version with the old content: rolling back from version 10 to 6 creates version 11. It applies to all apps and users immediately, and it deletes personalizations that the target version does not contain (see [About personalization](./personalization-about.md)).
- Use import and export for source control, CI/CD, or promoting a configuration between projects. Remove experiments, rollouts, and personalizations before publishing to another project, because they cannot be imported there.
- With the Admin SDK for Node.js use version 13.9.0 or later, so that the managed values are preserved.
- The REST definition (revision 20261215) also accepts the `firebase-server` namespace for server templates in get, update, list, and rollback calls, although this page lists only the console.
- `ROLLBACK` is not named on this page; it comes from the Admin SDK 14.7.0 type definitions.
- Client template procedures: [Manage client templates](https://firebase.google.com/docs/remote-config/templates/client). Server templates: [Manage server templates](https://firebase.google.com/docs/remote-config/templates/server).
- Source: https://firebase.google.com/docs/remote-config/templates (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Modify templates programmatically](./automate-rc.md)
- [Parameters overview](./parameters.md)
- [Quotas and limits](./quotas-limits.md)
