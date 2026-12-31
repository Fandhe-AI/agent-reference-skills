---
source:
  - https://docs.slack.dev/app-management/distribution
  - https://docs.slack.dev/app-management/add-to-slack/technical-considerations
---

# When a reinstall is required

Which manifest changes reach existing installs immediately and which need workspaces to reinstall.

## Signature / Usage

Check `permissions_updated` in the [`apps.manifest.update`](https://docs.slack.dev/reference/methods/apps.manifest.update) response:

```json
{
    "ok": true,
    "app_id": "A12345678",
    "permissions_updated": true
}
```

## Options / Props

| Change | Effect on existing installs |
| --- | --- |
| Add `oauth_config.scopes.bot`, `user`, `bot_optional` or `user_optional` | Reinstall |
| Remove a scope | Config changes at once; issued tokens keep it until revoked or uninstalled |
| `settings.org_deploy_enabled` set to `true` | Reinstall |
| `event_subscriptions.request_url`, `bot_events`, `user_events` on a managed app | Reinstall; old URL and events stay until then |
| Same fields on a non-managed app | Immediate; bot and user events still filtered by installed scopes |
| `event_subscriptions.metadata_subscriptions` | Immediate (flag still set for managed apps) |
| First `features.bot_user` | An install is needed to get a bot token |
| `display_information.*` | Immediate; renaming the app also renames the bot profile, not the reverse |
| Other `features.*`, `settings.interactivity`, `socket_mode_enabled`, `allowed_ip_address_ranges`, `siws_links` | Immediate |
| `redirect_urls`, `pkce_enabled`, `token_management_enabled` | Apply to new OAuth flows or tokens; no reinstall |
| `settings.token_rotation_enabled` | New tokens only; existing ones do not start rotating |

## Notes

- `permissions_updated: true` also appears for redirect URL, PKCE and token management changes, so do not read it as "scopes changed". For managed apps it also covers event subscription changes.
- To reinstall a managed app: `apps.managedInstall` if it uses only bot scopes, otherwise send the user through `oauth_authorize_url`.
- `pkce_enabled` and `token_management_enabled` cannot be turned off once enabled.
- Removing a scope may send affected workspaces a breaking-change notice.
- Manifest updates never alter already-issued tokens. Adding AI features or events needing new scopes therefore requires reinstalling.
- The source's summary list says adding or removing scopes needs a reinstall, while its detail table only lists additions and describes removal as immediate.

## Related

- [Distribution](./distribution.md)
- [Add to Slack](./add-to-slack.md)
- [App manifests](./app-manifests.md)
