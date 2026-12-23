---
source: https://firebase.google.com/docs/extensions/manifest
---

# Extensions manifest

A list of extension instances and their configurations. Use it to share or copy a configuration between projects (such as staging to production), deploy all extensions at once, test them in the Local Emulator Suite, commit the configuration to source control, and include extensions in CI/CD.

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but you can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration, after that date. Export the configuration of installed extensions before then, and see the [migration guide](https://firebase.google.com/docs/extensions/users/migrate).

## Signature / Usage

The manifest has two parts: the `extensions` section of `firebase.json` (instance ID to extension version reference), and `.env` files for each instance in the `extensions/` subdirectory of the Firebase project directory.

Adapted (not in the official docs): the trailing comma after the last entry is removed.

```json
{
 "extensions": {
   "my-bigquery-extension": "firebase/firestore-bigquery-export@^0.1.18",
   "my-image-resizer": "firebase/storage-resize-images@^0.1.22"
 }
}
```

An `.env` file for a `storage-resize-images` instance:

```text
IMAGE_TYPE=jpeg
LOCATION=us-central1
IMG_BUCKET=${param:PROJECT_ID}.firebasestorage.app
IMG_SIZES=100x100
DELETE_ORIGINAL_FILE=false
```

### Change the manifest with the CLI

These `ext:` commands update the manifest without changing the project's current configuration.

```bash
firebase ext:install --local firebase/firestore-bigquery-export
```

This prompts you to configure the latest version and saves the result to the manifest, without deploying it.

Adapted (not in the official docs): `--local` is removed from `ext:update`, which rejects it.

```bash
# ext:configure changes the params for an extension instance in your extensions manifest
$ firebase ext:configure my-bigquery-extension --local

# ext:update updates an instance in your extensions manifest
# to the latest version of that extension
$ firebase ext:update my-bigquery-extension

# You can also specify a version if you don't want to update to the latest version
$ firebase ext:update my-bigquery-extension firebase/firestore-bigquery-export@0.1.10

# ext:uninstall --local removes an instance from your extensions manifest
$ firebase ext:uninstall my-bigquery-extension --local
```

### Export a project's configuration

With the [Firebase CLI set up](https://firebase.google.com/docs/cli#setup_update_cli), run this in the project directory (the one with `firebase.json`). It adds the `extensions` section to `firebase.json` and creates an `extensions` directory with an `.env` file for each installed instance.

```bash
firebase ext:export
```

### Deploy the manifest to a project

A deploy installs, updates, and configures **all** instances in the manifest at once. It validates each configuration and **asks whether to delete instances in the destination project that are not listed in `firebase.json`**. Check the target project and review that list before answering; get explicit approval for a production deploy, and don't confirm deletions automatically.

Run it in the directory that contains `firebase.json`; add `--project=` for a project other than the current one.

Adapted (not in the official docs): `–-project` (dash typo) is written as `--project`.

```bash
firebase deploy --only extensions --project=YOUR_PROJECT_ID
```

## Options / Props

| File (under `extensions/`) | Contents |
| --- | --- |
| `EXTENSION_INSTANCE_ID.env` | Parameter values shared by all projects |
| `EXTENSION_INSTANCE_ID.env.YOUR_PROJECT_ID` | Values that differ for a project |
| `EXTENSION_INSTANCE_ID.env.local` | Non-secret values used during emulation |
| `EXTENSION_INSTANCE_ID.secret.local` | Secret values used during emulation (for example a test API key) |

## Notes

- Source: https://firebase.google.com/docs/extensions/manifest (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- Firebase Extensions is a [beta release](./overview.md).
- If you don't want to save configuration for every instance, remove the unneeded entries from the `extensions` section of `firebase.json`. Read the deploy prompt above with that in mind: unlisted instances are candidates for deletion.
- The official `firebase.json` example ends the last entry with a comma, which is not valid JSON.
- In `firebase-tools` 16.0.1, `ext:install`, `ext:configure`, `ext:update`, and `ext:uninstall` change the local manifest by default (since 11.0.0). `--local` is a deprecated no-op for the others, but `ext:update` fails with `unknown option '--local'`. The exception is `ext:uninstall --immediate`, which destroys the deployed resources at once.
- The official deploy command is printed with an en dash followed by a hyphen before `project`, which is not the `--project` option.
- There are three ways to build a manifest: with the CLI, by exporting a project's configuration, or by editing the files manually.

### Test with the Local Emulator Suite

1. [Install and configure](https://firebase.google.com/docs/emulator-suite/install_and_configure) the Local Emulator Suite.
2. [Start it](https://firebase.google.com/docs/emulator-suite/install_and_configure#startup): `firebase emulators:start` (interactive) or `firebase emulators:exec my-test.sh` (run a test script).

It downloads the source of the listed extensions to `~/.cache/firebase/extensions`, then starts; you can trigger their background functions and test your app's integration.

**Warning:** emulated extension instances can potentially make **live calls** to third-party APIs and unemulated Google APIs. Review each extension's post-install instructions before testing.

## Related

- [Install extensions](./install-extensions.md)
- [Manage installed extensions](./manage-installed-extensions.md)
- [Firebase Extensions overview](./overview.md)
