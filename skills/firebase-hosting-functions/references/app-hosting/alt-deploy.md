---
source: https://firebase.google.com/docs/app-hosting/alt-deploy
---

# Alternative ways to deploy

Besides GitHub rollouts, you can deploy from local source, from an archive in the console, or with Terraform.

## Signature / Usage

### From source with the CLI

Needs the Blaze plan and `firebase-tools` 14.4.0 or later. Run `firebase init apphosting`, choose the project and backend (ID, region, root directory, runtime), then run `firebase deploy`. Your preferences are saved in `firebase.json`:

```json
{
  "apphosting": [
    {
      "backendId": "my-backend",
      // rootDir specifies the directory containing the app to deploy, but the entire
      // parent directory of firebase.json will be zipped and uploaded to ensure that
      // dependencies outside of the app directory will be available at build time.
      "rootDir": "./my-app",
      "ignore": [
        "node_modules",
        ".git",
        "firebase-debug.log",
        "firebase-debug.*.log",
        "functions"
      ]
    }
  ]
}
```

Files listed in `.gitignore` are also excluded. `--runtime` (for example, `--runtime nodejs22`) is an option of `firebase apphosting:backends:create`, not of `firebase init apphosting` or `firebase deploy`. With several backends in `firebase.json`, `firebase deploy` deploys all of them; use `firebase deploy --only apphosting:backendId` for one.

### From the console (archive upload)

Upload a `.zip` or `.tgz` during backend creation (**Upload a zip**), or through **Create rollout** on an existing backend. Set the **App root directory** and click **Deploy** (or **Finish and Deploy**). Zip the whole project root, including shared dependencies outside the app directory.

### Terraform

Terraform can manage App Hosting resources and deploy a prebuilt container image instead of building from source. See [Terraform with Firebase](https://firebase.google.com/docs/projects/terraform/get-started#resources-app-hosting).

A GitHub repository can be connected later under the backend's **Deployment** tab, to move from local deploys to CI/CD.

## Options / Props

| Permission | When |
| --- | --- |
| `serviceusage.services.enable` | First deploy to a location: enable the Storage API |
| `storage.buckets.create`, `storage.buckets.list` | First deploy: create the source bucket |
| `resourcemanager.projects.setIamPolicy` | First deploy: grant App Hosting `roles/storage.objectViewer` |
| `storage.buckets.list`, `storage.objects.create` | Every deploy: verify the bucket and upload |
| `firebaseapphosting.builds.create`, `firebaseapphosting.rollouts.create` | Every deploy: build and roll out |

## Notes

- The first deploy to a location needs Project Owner or IAM Admin permissions. Later deploys can be done by Developers, Editors, or App Hosting Admins.
- The source archive contains the whole directory of `firebase.json`. Keep keys and `.env` files out of it, or list them in `ignore`.
- Corrected: the official page says to pass `--runtime` when bypassing prompts in these deployment steps (for example, in CI). In `firebase-tools` 16.0.1, [`apphosting:backends:create`](https://github.com/firebase/firebase-tools/blob/v16.0.1/src/commands/apphosting-backends-create.ts) defines `--runtime` (while the `abiu` experiment, on by default, is enabled); `firebase init` and `firebase deploy` have no such option.
- Corrected: the official text says the source bucket is deleted after 30 days. The lifecycle rule deletes **objects** older than 30 days (`age: 30`, action `Delete` in `firebase-tools` 16.0.1); you can change it under **Cloud Storage > Buckets > Lifecycle**.
- Corrected: the official page writes `apphosting.builds.create` and `apphosting.rollouts.create`. The [IAM permissions reference](https://firebase.google.com/docs/projects/iam/permissions) lists them with the prefix `firebaseapphosting`.
- The official page's section on deploying with AI tools (Firebase Studio is being sunset on March 22, 2027) is not included.
- Source: https://firebase.google.com/docs/app-hosting/alt-deploy (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started with App Hosting](./get-started.md)
- [Manage rollouts and releases](./rollouts.md)
