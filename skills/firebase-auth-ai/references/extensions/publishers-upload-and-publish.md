---
source: https://firebase.google.com/docs/extensions/publishers/upload-and-publish
---

# Upload and publish extensions

Upload versions of an extension to Extensions Hub, submit them for review, and deprecate versions. Needs a registered [publisher ID](./publishers-register.md). **New extension submissions are temporarily paused.**

**Warning:** the Firebase Extensions service is deprecated and will shut down on **March 31, 2027**. Installed extensions keep running, but users can no longer update, reconfigure, or uninstall them with the console or the CLI, or download their configuration, after that date. Extension authors: see [migrate for publishers](./publishers-migrate.md).

## Signature / Usage

Published extensions need a publicly verifiable source (a public GitHub repository); Hub downloads and builds it. Pre-release versions can be uploaded from local source and are not listed.

Test from local source in a real project. `ext:install` records the instance in the local [manifest](./manifest.md); `deploy` then creates or changes instances in the project, so confirm the project first (deploy asks before deleting instances absent from the manifest).

```bash
firebase ext:install /path/to/extension
firebase deploy --only extensions
```

Uploading publishes a version under your publisher ID; confirm the ID, extension ID, and source first. A `stable` upload starts a review and, if passed, publishes publicly. From GitHub:

```bash
firebase ext:dev:upload your_publisher_id/your_extension_id
```

From local source:

```bash
cd /path/to/extension
firebase ext:dev:upload your_publisher_id/your_extension_id --local
```

Testers install a pre-release with this link or command (the command records it in their manifest):

```
https://console.firebase.google.com/project/_/extensions/install?ref=your_publisher_id/your_extension_id@version
```

```
firebase ext:install your_publisher_id/your_extension_id@version \
    --project=destination_project_id
```

List uploads and view usage:

```bash
firebase ext:dev:list your_publisher_id
```

```bash
firebase ext:dev:usage your_publisher_id
```

Deprecating blocks new installs of the matched versions; confirm the publisher, extension, and versions first. Brackets mark an optional argument; `versions` is a version or range.

```bash
firebase ext:dev:deprecate your_publisher_id/your_extension_id versions \
    [--message "deprecation_message"]
```

Reversing a deprecation makes those versions available again (dashboard, or):

```
firebase ext:dev:undeprecate your_publisher_id/your_extension_id versions
```

## Options / Props

| `ext:dev:upload` prompt or option | Meaning |
| --- | --- |
| Repository URL (`--repo`) | GitHub repo; registered as canonical source on first upload. May hold several extensions, each with its own root |
| Extension directory (`--root`) | Directory containing the extension |
| Git ref (`--ref`) | Commit hash, tag, or branch to build from |
| Release stage (`--stage`) | `alpha`, `beta`, `rc` for testers (use one for the first upload); `stable` for public release |
| `--local` | Upload from local source |

| Version predicate example | Matches |
| --- | --- |
| `1.0.2` | One version |
| `1.1.0-1.1.7` | Range |
| `<1.2.0` | Older versions (quote it in a shell) |
| `1.1.*` | Wildcard (quote it in a shell) |

## Notes

- Source: https://firebase.google.com/docs/extensions/publishers/upload-and-publish (retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/extensions/faq-and-troubleshooting (retrieved 2026-12-23; the shutdown date and its effects)
- Name extensions like `firebase-product-description-of-tasks-performed`, for example `firestore-bigquery-export`.
- The version comes from `extension.yaml`; pre-releases get stage and upload number (`1.0.1-rc.0`, then `1.0.1-rc.1`). Increment it for the next version.
- Updates: repository and root are remembered; change them with `--root` and `--repo`. Users of older versions are prompted in the console to upgrade.
- Upload flags were checked against firebase-tools 16.0.1.

### Submit for publication

1. Commit to a public Git repository (required for public releases).
2. Run `ext:dev:upload` with stage `stable`.
3. With an already published version, a new stable upload is submitted automatically. For the first stable release, click **Publish to Extensions Hub** on the [publisher dashboard](https://console.firebase.google.com/project/_/publisher/dashboard).

Review can take a few days; on rejection you get the reason and can fix and resubmit. Before submitting, check:

- Extension and installation tested; documentation complete, correct, and renders in the console.
- Publisher name, branding, extension name, description, icon, and tags are accurate.
- `extension.yaml` declares all Google and non-Google APIs used and all emitted event types.
- Only necessary roles are requested, and the need is explained to users.
- Source files are clearly licensed under `Apache-2.0`.

### Deprecation

- On the dashboard: open the extension, select the version, click **Deprecate version**.
- Deprecated versions aren't listed or installable. Existing installs see an upgrade message and can still be used and reconfigured.
- If every version is deprecated, the extension is delisted; uploading a new version starts a review again and republishes it on acceptance.

### Build errors

The backend checks out the ref, runs `npm clean-install` in every function source directory (`sourceDirectory` in [resources](https://firebase.google.com/docs/extensions/reference/extension-yaml#resources)), then `npm run build` there.

- Each `package.json` needs a matching `package-lock.json` ([npm ci](https://docs.npmjs.com/cli/v9/commands/npm-ci#example)).
- Post-install scripts don't run; refactor builds that depend on them.
- Only the extension's root directory is kept in the package.
- Reproduce the steps locally in a fresh directory until error-free, then retry.

## Related

- [Register as a publisher](./publishers-register.md)
- [User documentation](./publishers-user-documentation.md)
- [Migrate for publishers](./publishers-migrate.md)
