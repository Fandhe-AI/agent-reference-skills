---
source: https://docs.slack.dev/app-manifests
---

# App manifests

A manifest is a YAML or JSON bundle of an app's configuration, used to create, update, export and share apps.

## Signature / Usage

Share a manifest as a link (URL-encode the content):

```
https://api.slack.com/apps?new_app=1&manifest_yaml=<manifest_here>
https://api.slack.com/apps?new_app=1&manifest_json=<manifest_here>
```

A manifest that fails the schema returns `invalid_manifest` with an `errors` array; `pointer` locates the problem:

```json
{
	"ok": false,
	"error": "invalid_manifest",
	"errors": [
		{
			"message": "Interactivity requires a Request URL",
			"pointer": "/settings/interactivity"
		}
	]
}
```

Rotate a configuration token with [`tooling.tokens.rotate`](https://docs.slack.dev/reference/methods/tooling.tokens.rotate) and `refresh_token`:

```json
{
	"ok": true,
	"token": "xoxe.xoxp-...",
	"refresh_token": "xoxe-...",
	"team_id": "...",
	"user_id": "...",
	"iat": 1633095660,
	"exp": 1633138860
}
```

## Options / Props

| API method | Purpose |
| --- | --- |
| [`apps.manifest.create`](https://docs.slack.dev/reference/methods/apps.manifest.create) | Create an app from a JSON manifest |
| [`apps.manifest.update`](https://docs.slack.dev/reference/methods/apps.manifest.update) | Change an existing app |
| [`apps.manifest.delete`](https://docs.slack.dev/reference/methods/apps.manifest.delete) | Delete an app |
| [`apps.manifest.export`](https://docs.slack.dev/reference/methods/apps.manifest.export) | Export an app's manifest |
| [`apps.manifest.validate`](https://docs.slack.dev/reference/methods/apps.manifest.validate) | Validate a JSON manifest |

| Version | Who can use it |
| --- | --- |
| 1 | Default when `_metadata.major_version` is unset |
| 2 | Other apps may use it; Deno Slack SDK apps must |

| Slack CLI `manifest.source` (`.slack/config.json`) | Behavior |
| --- | --- |
| `local` | Project `manifest.json` is authoritative; the CLI reinstalls when it changes |
| `remote` | Manage the manifest in app settings |

## Notes

- UI creation: [Create new app](https://api.slack.com/apps?new_app=1), choose the manifest option, paste, pick a workspace, review and create. Later edits go through **App Manifest** in app settings.
- These API methods need an app configuration access token (**Your App Configuration Tokens** > **Generate Token**). One token is per user and workspace, covering all your apps there, and adds the "Slack Tooling Tokens Vendor" app.
- Config tokens expire 12 hours after generation; rotate before expiry. The response holds a new refresh token.
- Some changes, such as new scopes, need reinstallation for existing installs ([when to reinstall](./reinstall.md)).
- With `local` source, settings-page edits are detected, and confirming the CLI's next manifest update overwrites them. Stick to one source.
- Exported manifests hold no secrets, though you may prefer to keep request URLs private.
- Deno Slack SDK apps keep custom types, steps, datastores and workflows in `manifest.ts` or `manifest.js`.

## Related

- [Manifest reference: metadata, listing, display, settings](./manifest-basics.md)
- [Manifest reference: features and OAuth](./manifest-features-oauth.md)
- [Manifest reference: functions, workflows, providers](./manifest-workflow-objects.md)
