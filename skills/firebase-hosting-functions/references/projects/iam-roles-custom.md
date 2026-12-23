---
source: https://firebase.google.com/docs/projects/iam/roles-custom
---

# Custom roles

Create an IAM role with exactly the permissions that you choose.

## Signature / Usage

Create the role in one project from a YAML file:

Adapted (not in the official docs): a Firebase example for the command and the file format of the Google Cloud page [Create custom roles](https://docs.cloud.google.com/iam/docs/creating-custom-roles). It contains the [permissions that Firebase requires](./iam-permissions.md) in every custom role except `resourcemanager.projects.list` (see Notes), and one product permission (`firebaseauth.users.get`).

```yaml
title: "Firebase Auth Reader"
description: "Read Firebase Authentication users"
stage: "GA"
includedPermissions:
- firebase.clients.get
- firebase.clients.list
- firebase.links.list
- firebase.projects.get
- resourcemanager.projects.get
- resourcemanager.projects.getIamPolicy
- apikeys.keys.get
- apikeys.keys.list
- apikeys.keys.lookup
- serviceusage.operations.get
- serviceusage.quotas.get
- serviceusage.services.get
- serviceusage.services.list
- firebaseauth.users.get
```

Adapted (not in the official docs): the `create` command of the same Google Cloud page, with the role and the file of this example.

```bash
gcloud iam roles create firebaseAuthReader --project=PROJECT_ID \
    --file=role.yaml
```

List the permissions that a custom role in the project can contain:

Snippet taken from https://docs.cloud.google.com/iam/docs/creating-custom-roles

```bash
gcloud iam list-testable-permissions FULL_RESOURCE_NAME \
    --filter="customRolesSupportLevel!=NOT_SUPPORTED"
```

`FULL_RESOURCE_NAME` is `//cloudresourcemanager.googleapis.com/projects/PROJECT_ID`.

## Options / Props

| YAML key | Description |
| --- | --- |
| `title`, `description` | Shown in the console |
| `stage` | Launch stage, for example `ALPHA`, `BETA`, or `GA` |
| `includedPermissions` | [Permissions](./iam-permissions.md) of the role |

## Notes

- Without the required permissions, a Firebase custom role does not work as intended. Some actions need [more permissions](./iam-permissions.md).
- `resourcemanager.projects.list` is also on Firebase's list of required permissions. A project-level custom role [cannot contain](https://docs.cloud.google.com/iam/docs/creating-custom-roles) permissions that work only at the organization or folder level; `gcloud` then returns `INVALID_ARGUMENT`. The official pages do not say whether this permission is one of them, so the example leaves it out. If `list-testable-permissions` shows it for your project, add it. If not, create the role in the organization to include it.
- Custom roles cannot control Firebase Hosting. Use the Develop or Hosting predefined roles.
- Source: https://firebase.google.com/docs/projects/iam/roles-custom (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Permissions](./iam-permissions.md)
- [IAM overview](./iam-overview.md)
