---
source: https://docs.grok.com/build/agents-window/origin/apps/publish
---

# Publish to the app marketplace

Partners build an Origin app in their own namespace, make it public, and submit it for review. Once Grok Build approves it, the app is listed in the marketplace for every Origin team.

## Signature / Usage

Marketplace install URL (`client_id` is the app ID `app_01…`, not the slug; don't add `scope` or `redirect_uri`):

```text
https://cursor.com/codebase/apps/install?client_id=<APP_ID>&source=app-metadata&returnTo=/codebase/settings/apps
```

Steps:

1. Create a private Origin app in your own namespace at cursor.com/codebase/settings/apps.
2. Build and test it there.
3. Make the app **Public**: click **Edit App** and set the **Visibility** row to Public.
4. Record a demo video (about 5 to 10 minutes) of the flows, then click **Submit to Marketplace** in the **Marketplace Listing** section.
5. After Grok Build approves the app, it's **Listed** and you get an email.

## Options / Props

App visibility:

| Setting | Meaning |
| --- | --- |
| Private | New apps start here. Only your namespace can view and install the app. |
| Public | Any Origin team can install the app from a direct link. Not in the marketplace until approved. Needs at least one default scope. |
| Listed | The public app appears in the marketplace. |

Submission fields:

| Field | Required | Description |
| --- | --- | --- |
| Demo video | Yes | Link to a demo video, about 5 to 10 minutes, covering the flows; viewable without signing in |
| App description | Yes | Detailed description of the app and its main flows |
| Slug | No | Unique identifier used in the marketplace URL; can't be changed after listing |
| Category | No | Pick from listed categories, or suggest others as comma-separated values |

## Notes

- Approval checklist: the app is Public and installs from the direct link; a demo video covers required flows; the app description covers the app and main flows; the app follows the Origin brand guidelines.
- Required in every demo: product flows; install from Origin (redirect to first redirect URI, both sides show Installed, works on personal namespace and team, all repos and selected repos); uninstall from either side. Show if supported: install from your site, new and existing users, link a repository, update scopes.
- Update scopes: send the workspace admin back to `https://cursor.com/codebase/apps/install` with the extra `scope`; pass `include_granted_scopes=true` to keep prior grants. **Manage** in Origin Apps changes repositories only, not scopes. When scopes or repositories change, Origin sends `installation.updated` (no subscription needed).
- Unlisting or making an app Private hides it from the marketplace; existing installs keep working. Making a previously listed Private app Public again doesn't relist it.
- Source: https://docs.grok.com/build/agents-window/origin/apps/publish (retrieved 2026-12-07)

## Related

- [Origin apps](./apps.md)
- [Build an Origin app](./build-app.md)
- [Origin API webhooks](./api-webhooks.md)
