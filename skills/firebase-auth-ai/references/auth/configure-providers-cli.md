---
source: https://firebase.google.com/docs/auth/configure-providers-cli
---

# Configure Providers with the Firebase CLI

Enable and configure Authentication providers in `firebase.json`, to manage the setup as code and deploy it with your other Firebase assets.

## Signature / Usage

Run in your project directory; the command asks which providers to enable:

```bash
firebase init auth
```

The `firebase.json` file then has an `auth` section, which you can also edit:

```json
{
  "auth": {
    "providers": {
      "anonymous": true,
      "emailPassword": true,
      "googleSignIn": {
        "oAuthBrandDisplayName": "My App",
        "supportEmail": "support@myapp.com",
        "authorizedRedirectUris": [
          "https://myapp.com",
          "http://localhost:4000"
        ]
      }
    }
  }
}
```

Deploy it:

```bash
firebase deploy --only auth
```

## Options / Props

| Field | Description |
| --- | --- |
| `anonymous` | Boolean. Enables Anonymous authentication |
| `emailPassword` | Boolean. Enables Email/Password authentication |
| `googleSignIn` | Object. Google Sign-In configuration |
| `googleSignIn.oAuthBrandDisplayName` | Display name of the OAuth brand |
| `googleSignIn.supportEmail` | Support email registered for the OAuth brand |
| `googleSignIn.authorizedRedirectUris` | Authorized redirect URIs. The default Firebase Hosting domain is authorized automatically |

## Notes

- Source: https://firebase.google.com/docs/auth/configure-providers-cli (retrieved 2026-12-23)
- The CLI configures Google Sign-In, Email/Password, and Anonymous authentication.
- The `http://localhost:4000` entry is for development; don't keep `localhost` URIs in a production project.
- The `firebase-tools` version verified for this skill is listed in the skill's `SKILL.md`.

## Related

- [Password-based accounts](./web-password-auth.md)
- [Google Sign-In](./web-google-signin.md)
