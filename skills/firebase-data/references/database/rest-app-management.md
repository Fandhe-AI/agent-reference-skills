---
source: https://firebase.google.com/docs/database/rest/app-management
---

# Manage Security Rules over REST

Read and replace the rules of a database through `/.settings/rules.json`.

## Signature / Usage

Read the current rules first:

Adapted (not in the official docs): in both commands the access token is sent in the `Authorization` header instead of the URL.

```bash
curl -H "Authorization: Bearer <ACCESS_TOKEN>" 'https://docs-examples.firebaseio.com/.settings/rules.json'
```

Replace them:

Adapted (not in the official docs): the rule allows reads to signed-in users instead of everyone.

```bash
curl -X PUT -H "Authorization: Bearer <ACCESS_TOKEN>" -d '{ "rules": { ".read": "auth != null" } }' 'https://docs-examples.firebaseio.com/.settings/rules.json'
```

## Notes

- `PUT` overwrites **all** existing rules. Save the output of the first command before replacing them.
- The official example sets `".read": true`, which makes the whole database public. The rule above still lets every signed-in user read everything, so narrow it to the paths your app needs.
- `<ACCESS_TOKEN>` is a Google OAuth2 access token, see [Authenticate requests](./rest-auth.md).
- The Firebase CLI keeps rules under version control and can test them in the emulator. Prefer it for regular deployments.
- Source: https://firebase.google.com/docs/database/rest/auth (`Authorization` header, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/rest/app-management (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Security Rules](./security.md)
- [Manage and deploy Security Rules](../rules/manage-deploy.md)
