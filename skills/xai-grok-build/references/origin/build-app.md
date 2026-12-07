---
source: https://docs.grok.com/build/agents-window/origin/apps/build-app
---

# Build an Origin app

Register a private Origin app with an Ed25519 signing key, then install it on the owner that holds your repositories. You must be a workspace admin to install the app.

## Signature / Usage

Generate an Ed25519 key pair (only Ed25519 keys are accepted):

```bash
openssl genpkey -algorithm ED25519 -out origin-app-private.pem
openssl pkey -in origin-app-private.pem -pubout -out origin-app-public.pem
```

Steps:

1. In Origin app settings, create the app and add the contents of `origin-app-public.pem` as a signing key. An app holds up to 10 active signing keys. Apps are private until you publish them.
2. Copy the App ID from the app's page. App IDs start with `app_`.
3. From the app's install page, install the app on the owner that holds the repositories you clone, and select those repositories.
4. Copy the **Installation ID** from the app's page. Installation ids start with `i_`.

## Notes

- To read installation ids programmatically, call List App Installations with an app JWT as the bearer. The response includes each installation's `id`, `target.slug`, `scopes`, and `repoSelectionMode`.
- The app settings URL is `https://cursor.com/codebase/settings/apps`.
- Source: https://docs.grok.com/build/agents-window/origin/apps/build-app (retrieved 2026-12-07)

## Related

- [Origin apps](./apps.md)
- [Publish to the app marketplace](./publish-app.md)
- [Origin API authentication](./api-authentication.md)
