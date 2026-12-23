---
source: https://firebase.google.com/docs/hosting/test-preview-deploy
---

# Test locally, preview, and deploy

View and test changes locally, share a temporary preview URL, then deploy to the live channel. Complete the [quickstart](./quickstart.md) first, and use a separate Firebase project for development.

## Signature / Usage

### Test locally

From the project root, run the following and open the URL that the CLI returns (usually `http://localhost:5000`).

```bash
firebase emulators:start
```

By default the locally hosted app uses *real* project resources. Connect it to [emulated resources](../emulator-suite/connect_and_prototype.md) if you do not want that.

To reach the emulator from other devices on the network, set `host` in `firebase.json`:

```json
"emulators": {
    // ...

    "hosting": {
      "port": 5000,
      "host": "0.0.0.0"
    }
  }
```

`firebase serve` is not recommended. With it, Hosting (and optionally functions) is emulated and every other resource is real.

```bash
firebase serve --only hosting
```

Add `--only hosting,functions` to emulate functions too. To accept requests from other devices:

Adapted (not in the official docs): the trailing `//` comment is removed because a shell passes it to the command as arguments.
```bash
firebase serve --host 0.0.0.0
```

### Preview and share

Deploy to a preview channel. `CHANNEL_ID` is a string with no spaces (for example, `feature_mission-2-mars`) and becomes part of the preview URL. Run the command again with the same ID to update it.

```bash
firebase hosting:channel:deploy CHANNEL_ID
```

The URL looks like `PROJECT_ID--CHANNEL_ID-RANDOM_HASH.web.app`. See [channels and expiration](./manage-hosting-resources.md), or create preview URLs from pull requests with the [GitHub integration](./github-integration.md).

### Deploy live

Clone the exact content and config that you tested in a preview channel:

```bash
firebase hosting:clone SOURCE_SITE_ID:SOURCE_CHANNEL_ID TARGET_SITE_ID:live
```

Use the site IDs that contain the channels (in the same or different projects). Use `live` as the channel ID of a live channel.

Or deploy from the local directory:

```bash
firebase deploy --only hosting
```

To deploy other resources too, use a comma-separated list such as `--only hosting,storage`. You can attach a comment that appears on the Hosting dashboard:

```bash
firebase deploy --only hosting -m "Deploying the best new feature ever."
```

The deploy goes to `SITE_ID.web.app`, `SITE_ID.firebaseapp.com`, and connected custom domains. To deploy to one site, use a [deploy target](./multisites.md).

## Notes

- Preview URLs are hard to guess but **public**: anyone who knows the URL can open it, and the app uses your real backend resources (except "pinned" functions in the rewrites).
- `--host 0.0.0.0` and `"host": "0.0.0.0"` expose the emulator to every device that can reach the machine. Use them only on a trusted network.
- The channel ID appears in the URL after the CLI replaces `/`, `:`, `_`, and `#` with `-` (`normalizeName` in `firebase-tools` 16.0.1).
- `firebase hosting:channel:deploy` deploys only Hosting content and config, plus pinned functions; `--only hosting` is not needed.
- Deploys can run scripts through `predeploy` and `postdeploy` [hooks](https://firebase.google.com/docs/cli#hooks).
- A redeploy clears all cached static content on the CDN. Content is served only over HTTPS, so load external resources over HTTPS.
- To delete files from a deployed site, delete them locally and redeploy.
- On the Spark plan, Firebase blocks some executable file types (EXE, DLL, BAT, APK, IPA); see the [FAQ](./faq-and-troubleshooting.md).
- Corrected: the official text says to use your project ID as the site ID of the default site. The default site ID is not guaranteed to equal the project ID; see [Default Hosting site](./default-site.md).
- Adapted: the official `firebase serve --host 0.0.0.0` line ends with a `//` comment, which a shell passes as arguments; it is removed.
- Source: https://firebase.google.com/docs/hosting/test-preview-deploy (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started with Firebase Hosting](./quickstart.md)
- [Manage live and preview channels, releases, and versions](./manage-hosting-resources.md)
- [Prototype with the Hosting emulator](../emulator-suite/use_hosting.md)
