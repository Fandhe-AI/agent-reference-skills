---
source: https://firebase.google.com/docs/app-hosting/rollouts
---

# Manage rollouts and releases

With automatic rollouts, every push to the live branch deploys. You can also trigger rollouts manually and roll back.

## Signature / Usage

View the rollout history in **App Hosting > View > Rollouts**; each entry links to the Cloud Build job and the triggering commit.

Create a rollout with the CLI (the branch is prompted):

```bash
firebase apphosting:rollouts:create BACKEND_ID
```

Deploy the latest commit of a branch:

Corrected: the official command breaks the line without a continuation character.
```bash
firebase apphosting:rollouts:create BACKEND_ID --git-branch BRANCH_NAME
```

Or a specific commit:

Corrected: the official command breaks the line without a continuation character.
```bash
firebase apphosting:rollouts:create BACKEND_ID --git-commit COMMIT_ID
```

In the console, use **Create rollout** and choose the branch and commit.

### Restore a previous rollout

- **Instant rollback**: in **Rollouts > History**, open the menu of a previous build and select **Roll back to this build**. The image is not rebuilt, so it keeps the code and environment configuration from when it was built.
- **Rebuild and roll back**: use **Create rollout > Earlier commit** with the commit ID. Current configuration (such as a rotated secret) is applied.

### Rollout settings

Under **Settings > Deployment**, change the live branch, enable or disable automatic rollouts, and set the root directory and environment. Under **Settings > Rollouts > Rollout triggers**, limit which paths start a rollout.

## Options / Props

| Setting | Behavior |
| --- | --- |
| Required paths | Empty means every commit triggers a rollout. List all paths that should trigger one |
| Ignored paths | Changes there never trigger a rollout. A path in both lists does not trigger. With only ignored paths set, required paths become `*` |

## Notes

- `--git-branch` and `--git-commit` cannot be used together (`firebase-tools` 16.0.1).
- A push that matches no required path (or only ignored paths) marks the build and rollout `SKIPPED`.
- `EXPIRED` builds cannot be restored instantly; see [the build process](./build.md).
- Corrected: the two `apphosting:rollouts:create` commands are split over two lines without `\` on the official page, so a shell would run the flag as a separate command; they are joined here.
- Source: https://firebase.google.com/docs/app-hosting/rollouts (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [The build process](./build.md)
- [Alternative ways to deploy](./alt-deploy.md)
