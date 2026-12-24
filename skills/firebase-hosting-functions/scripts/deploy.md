---
source: https://firebase.google.com/docs/cli
---

# Deploy, Preview, and Read Logs

Commands to deploy parts of a project, to use preview channels, to set secrets, and to read logs.

## Signature / Usage

### Check first

```bash
firebase use
firebase deploy --only hosting --dry-run
```

### Deploy

```bash
firebase deploy --only hosting
firebase deploy --only functions:addMessage,functions:makeUppercase
firebase deploy --only hosting,functions --project PROJECT_ID
```

### Preview channel

```bash
firebase hosting:channel:deploy CHANNEL_ID
firebase hosting:channel:list
```

### Secret for a function

```bash
firebase functions:secrets:set SECRET_NAME
```

The command asks for the value. Deploy the functions that use the secret afterwards.

### App Hosting rollout

```bash
firebase apphosting:rollouts:create BACKEND_ID --git-branch main
```

### Logs

```bash
firebase functions:log
firebase functions:log --only "<FUNCTION_NAME>"
```

## Notes

- `firebase deploy` without `--only` deploys everything in `firebase.json`, including Security Rules.
- A deployment of functions deletes deployed functions that are missing in the source. The CLI asks first. **`--force` deletes them without a question.**
- Preview channels use the real backend resources of the project.
- For commands that delete data, read [the list of these commands](../references/cli/commands.md) first.
- Source: https://firebase.google.com/docs/cli (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Firebase CLI](../references/cli/overview.md)
- [Test, preview, and deploy](../references/hosting/test-preview-deploy.md)
- [Manage functions](../references/functions/manage-functions.md)
