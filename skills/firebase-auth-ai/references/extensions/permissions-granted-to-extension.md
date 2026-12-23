---
source: https://firebase.google.com/docs/extensions/permissions-granted-to-extension
---

# Permissions granted to an extension

Each installed instance gets limited access to the project and its data through its own service account, with the roles the extension declares.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but you can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration, after that date. Users: see [migrate from extensions](./users-migrate.md).

## Signature / Usage

The required roles are listed in the extension's `extension.yaml`, for example:

Snippet taken from <https://firebase.google.com/docs/extensions/publishers/get-started>

```yaml
roles:
  - role: firebasedatabase.admin
    reason: Allows the extension to write to RTDB.
```

To review the access an extension has, open its details in the [Extensions dashboard](https://console.firebase.google.com/project/_/extensions/) or read its `README`.

## Options / Props

| Item | Value |
| --- | --- |
| Service account | One per installed instance, created at installation |
| Name format | `ext-extension-instance-id@project-id.iam.gserviceaccount.com` |
| Roles | Determined during extension development; assigned by Firebase at installation |
| Role examples | `firebasehosting.admin`, `bigquery.dataEditor`, `firebasedatabase.admin` |
| Where to see accounts | [Service accounts tab](https://console.firebase.google.com/project/_/settings/serviceaccounts/adminsdk) of Project settings |

## Notes

- Source: https://firebase.google.com/docs/extensions/permissions-granted-to-extension (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- Source: https://firebase.google.com/docs/extensions/publishers/get-started (retrieved 2026-12-23; the snippet above)
- **Do not modify, add to, or delete the assigned roles**; otherwise the installed extension won't work as expected.
- [Uninstalling](./manage-installed-extensions.md) an instance deletes its service account, and with it all of the extension's access; the extension can then no longer run in the project.
- For official Firebase extensions, Firebase reviews the role list to limit access to the scope of the extension's tasks.
- Role contents: [Firebase product-level roles](https://firebase.google.com/docs/projects/iam/roles-predefined-product) and [Google Cloud roles](https://cloud.google.com/iam/docs/roles-permissions). Background: [service accounts](https://cloud.google.com/iam/docs/understanding-service-accounts).

## Related

- [How extension instances work](./overview-use-extensions.md)
- [Manage installed extensions](./manage-installed-extensions.md)
- [Install extensions](./install-extensions.md)
