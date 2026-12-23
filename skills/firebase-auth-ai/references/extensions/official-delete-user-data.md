---
source: https://firebase.google.com/docs/extensions/official/delete-user-data
---

# Delete User Data extension

`delete-user-data` deletes a user's data from Cloud Firestore, Realtime Database, and/or Cloud Storage when the user is deleted from the project. Users must be managed with Firebase Authentication.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but you can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration, after that date. Users: see [migrate from extensions](./users-migrate.md).

## Signature / Usage

Console: [install the extension](https://console.firebase.google.com/project/_/extensions/install?ref=firebase/delete-user-data). CLI: the command below changes the project's local [extensions manifest](./manifest.md), not the deployed project (deploy separately); confirm the project first. Once deployed, the extension **deletes data** at the configured locations.

```bash
firebase ext:install firebase/delete-user-data --project=projectId-or-alias
```

In path parameters, `{UID}` is replaced with the deleted user's UID. Examples: Cloud Firestore `users/{UID},admins/{UID}`; Realtime Database `likes/{UID}`; Cloud Storage `{DEFAULT}/uploads/{UID}/,{DEFAULT}/avatars/{UID}.jpeg` (`{DEFAULT}` is the default bucket).

## Options / Props

| Configuration parameter | Meaning |
| --- | --- |
| Cloud Functions location | Where to deploy the functions, usually close to the database ([locations](https://firebase.google.com/docs/functions/locations)) |
| Cloud Firestore paths | Comma-separated full paths containing user data; empty if unused |
| Cloud Firestore delete mode | Only with Firestore paths; `recursive` also deletes subcollections |
| Realtime Database instance | Instance to delete from |
| Realtime Database location | Only with an instance set |
| Realtime Database paths | Comma-separated full paths; empty if unused |
| Cloud Storage paths | Comma-separated files or directories; empty if unused |
| Enable auto discovery | `Yes` to discover Firestore documents automatically |
| Search depth | Traversal depth for auto discovery (default 3) |

## Notes

- Source: https://firebase.google.com/docs/extensions/official/delete-user-data (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- The extension deletes **only explicitly configured** data, and only from those three products; delete data stored elsewhere yourself.
- Using it does not guarantee compliance with government and industry regulations.
- Firestore deletes a document shallowly by default (subcollections stay) unless the delete mode is recursive. Realtime Database deletes all data at the node. Storage deletes all files and subdirectories of a directory path.
- **Warning:** Storage prefix deletion may behave unexpectedly with non-auto-generated UIDs. Deleting `users/media/{UID}` with UID `1` also deletes `users/media/12` and `users/media/1.png`. Use trailing slashes for directories. For custom UIDs containing slashes, consider another deletion method.
- Storage path example: `{DEFAULT}/{UID}-pic.png,my-app-logs/{UID}-logs.txt,{DEFAULT}/media/{UID}/` covers a file in the default bucket, a file in another bucket, and a directory.
- The CLI behavior (manifest only) is from firebase-tools 16.0.1.

### Auto discovery (Cloud Firestore)

1. If a root collection's ID matches the UID, the **entire collection** is deleted (recursive or shallow, per the delete mode).
2. Otherwise, a document whose ID matches the UID is deleted.
3. For each document, subcollections are traversed while the current depth is at most the search depth; if search fields are configured and a field matches the UID, the document is deleted.

Depth is counted as follows:

```javascript
/users = 1
/users/<document-id> = 1
/users/<document-id>/comments = 2
/users/<document-id>/comments/<document-id> = 2
```

- UIDs stored in arrays or maps are not deleted, and data keyed by UID deeper than the search depth is not searched.
- Traversal reads all documents in the corresponding collections, so large databases can incur many reads and deletions; check Firestore pricing. Auto discovery is optional.

## Related

- [Manifest](./manifest.md)
- [Install extensions](./install-extensions.md)
- [Permissions granted to an extension](./permissions-granted-to-extension.md)
