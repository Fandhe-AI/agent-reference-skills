---
source: https://firebase.google.com/docs/hosting/manage-hosting-resources
---

# Manage live and preview channels, releases, and versions

Every site has a "live" channel and optional "preview" channels; each deploy creates a release that points to a content and configuration version.

## Signature / Usage

The live channel serves at `SITE_ID.web.app`, `SITE_ID.firebaseapp.com`, and custom domains. Preview channels serve at temporary, sharable URLs such as `SITE_ID--CHANNEL_ID-RANDOM_HASH.web.app`. Preview channels are a beta release.

### Limit the number of releases to keep

Hosting keeps the version of each previous release in Hosting storage, which enables rollback on the live channel (preview channels cannot roll back). In the console, open **Release storage settings** (live) or **Channel settings** (preview), enter the number of releases to keep, and save. Content over the limit is scheduled for deletion, oldest first.

### Set the expiration of a preview channel

Preview channels expire 7 days after creation by default; the live channel never expires. An expired channel, its releases, versions, and URL are removed within 24 hours, unless a version is used by another release. Set the date in the console, or:

```
firebase hosting:channel:deploy new-awesome-feature --expires 7d
```

The expiration can be up to 30 days from the deploy (`h`, `d`, `w`). Deploying to a channel within 7 days of expiry without `--expires` extends it to 7 days after the new deploy.

### Clone a version from one channel to another

Cloning also *deploys* to the target channel, across channels, sites, or projects (for example, from a QA preview channel to live):

Adapted (not in the official docs): the stray `*` markers around the colon are removed.
```bash
firebase hosting:clone SOURCE_SITE_ID:SOURCE_CHANNEL_ID TARGET_SITE_ID:TARGET_CHANNEL_ID
```

Use `live` as the channel ID for the live channel; a missing target channel is created. Within the same site, the new release points to the same version; across sites or projects, a new version is created.

### Roll back to a previous version

In the console, hover over an earlier entry of the live channel's **Release history** table and select **Roll back**. A new release serves the same version.

### Delete releases, files, and preview channels

- Delete an old release from the console to free storage (not the one being served). Its content is deleted within 24 hours; the metadata remains.
- To remove files from a site, delete them locally and redeploy.
- Delete a preview channel in the console or with:

```
firebase hosting:channel:delete CHANNEL_ID
```

### Channel commands and deploy targets

Channel commands accept [deploy targets](./multisites.md).

## Options / Props

| Command | Effect |
|---|---|
| `firebase hosting:channel:create CHANNEL_ID` | Creates a preview channel in the ***default*** site without deploying. |
| `firebase hosting:channel:delete CHANNEL_ID` | Deletes a preview channel (not the live channel). |
| `firebase hosting:channel:deploy CHANNEL_ID` | Deploys to the preview channel of ***every*** site configured in `firebase.json` (limit with `--only TARGET_NAME`); a missing channel is created first. |
| `firebase hosting:channel:list` | Lists all channels, including "live", in the ***default*** site. |
| `firebase hosting:channel:open CHANNEL_ID` | Opens the channel URL. |
| `firebase hosting:clone SOURCE_SITE_ID:SOURCE_CHANNEL_ID TARGET_SITE_ID:TARGET_CHANNEL_ID` | Clones the latest version of the source channel and deploys it to the target. |
| `firebase hosting:clone SOURCE_SITE_ID:@VERSION_ID TARGET_SITE_ID:TARGET_CHANNEL_ID` | Clones a specific version (find the ID in the console). |

## Notes

- Preview URLs are reachable by anyone who has the link, and the app uses the *real* backend resources of the project.
- Cloning to `live` replaces the production site; check both IDs before running the command.
- With `pinTag` rewrites, each channel can point to different functions.
- For default sites, the official page says to use the project ID as the site ID; see [FAQ and troubleshooting](./faq-and-troubleshooting.md) for exceptions.
- Corrected: the official table says that `hosting:channel:deploy` creates a missing channel in the default site. Without `--only`, `firebase-tools` 16.0.1 (`lib/commands/hosting-channel-deploy.js`) creates the channel on, and deploys to, every site configured in `firebase.json`.
- Corrected: the official page shows stray `*` characters in `SITE_ID--CHANNEL_ID-RANDOM_HASH` and in the `hosting:clone` arguments, and has lost the icon names in console steps.
- Source: https://firebase.google.com/docs/hosting/manage-hosting-resources (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Set up multiple sites](./multisites.md)
- [Usage, quotas, and pricing](./usage-quotas-pricing.md)
- [Deploy to Firebase Hosting from GitHub](./github-integration.md)
