---
source: https://firebase.google.com/docs/hosting/multisites
---

# Share project resources across multiple sites

One Firebase project can have up to 36 Hosting sites, each with its own content, configuration, and domains, sharing the project's resources.

## Signature / Usage

> [!IMPORTANT]
> **Important:** For separate environments (Dev, Q1, Q2, Prod), use separate Firebase projects rather than multiple sites in one project, so that development does not use production resources.

### Add additional sites

Use the console, the [Hosting REST API](https://firebase.google.com/docs/reference/hosting/rest/v1beta1/projects.sites/create), or the CLI:

```text
firebase hosting:sites:create SITE_ID
```
A `SITE_ID` creates the `SITE_ID.web.app` and `SITE_ID.firebaseapp.com` subdomains. It must be a valid hostname label (no `.`, `_`), at most 30 characters, and globally unique within Firebase. You cannot transfer a site to another project.

### Delete a secondary site

Use the console, `projects.sites.delete`, or:

```text
firebase hosting:sites:delete SITE_ID
```
You cannot delete the default site.

> [!CAUTION]
> **Caution:** Deleting a site is permanent. The site cannot be restored, the `SITE_ID` cannot be reactivated, and no records of deployed files or history are kept.

### Set up deploy targets

[Deploy targets](https://firebase.google.com/docs/cli/targets) identify a site by a `TARGET_NAME` of your choice in `firebase.json` and CLI commands (recommended over naming the `SITE_ID` directly):

```
firebase target:apply hosting TARGET_NAME RESOURCE_IDENTIFIER
```

```
firebase target:apply hosting blog myapp-blog
```

```
firebase target:apply hosting app myapp-app
```

The settings are stored in `.firebaserc`.

### Define the hosting configuration for each site

With multiple sites, use an array:

```
{
  "hosting": [ {
      "target": "blog",  // "blog" is the applied TARGET_NAME for the Hosting site "myapp-blog"
      "public": "blog/dist",  // contents of this folder are deployed to the site "myapp-blog"

      // ...
    },
    {
      "target": "app",  // "app" is the applied TARGET_NAME for the Hosting site "myapp-app"
      "public": "app/dist",  // contents of this folder are deployed to the site "myapp-app"

      // ...

      "rewrites": [...]  // You can define specific Hosting configurations for each site
    }
  ]
}
```

With one site, an object is enough:

```
{
  "hosting": {
      "target": "blog",
      "public": "dist",

      // ...

      "rewrites": [...]
  }
}
```

### Serve and deploy a specific site

`firebase serve --only hosting[:TARGET_NAME]` also serves locally, but `emulators:start` is recommended.

Without a `TARGET_NAME`, local serving and preview deploys cover every `hosting` configuration in `firebase.json` (a single configuration that names no `target` or `site` uses the default site). To limit them to one site, name its target: `--only hosting:TARGET_NAME` for `emulators:start` and `serve`, `--only TARGET_NAME` for `hosting:channel:deploy`.

## Options / Props

| Command | Effect |
|---|---|
| `firebase emulators:start --only hosting` | Emulates ***all*** sites configured in `firebase.json`, each on its own port |
| `firebase emulators:start --only hosting:TARGET_NAME` | Emulates the specified site |
| `firebase hosting:channel:deploy CHANNEL_ID` | Deploys ***all*** sites configured in `firebase.json` to preview URLs |
| `firebase hosting:channel:deploy CHANNEL_ID --only TARGET_NAME` | Deploys the specified site to a preview URL |
| `firebase deploy --only hosting` | Deploys ***all*** sites in `firebase.json` to their live channels |
| `firebase deploy --only hosting:TARGET_NAME` | Deploys the specified site to its live channel |

## Notes

- The official page says the default site has the same `SITE_ID` as the project ID. That is not guaranteed: see [FAQ and troubleshooting](./faq-and-troubleshooting.md) for how default site IDs are chosen.
- Corrected: the official table says that `emulators:start --only hosting` and `hosting:channel:deploy CHANNEL_ID` without a target act on the default site only. `firebase-tools` 16.0.1 (`lib/hosting/config.js`, `lib/serve/hosting.js`, `lib/commands/hosting-channel-deploy.js`) processes every `hosting` configuration in `firebase.json`.
- Corrected: a stray backslash in the official `hosting:channel:deploy` table cells is removed.
- Projects with Realtime Database instances created before August 2018 may have automatically provisioned sites; deleting them does not affect the databases.
- Source: https://firebase.google.com/docs/hosting/multisites (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Configure hosting behavior](./full-config.md)
- [Manage channels, releases, and versions](./manage-hosting-resources.md)
