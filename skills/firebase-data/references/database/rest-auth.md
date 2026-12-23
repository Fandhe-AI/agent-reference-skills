---
source: https://firebase.google.com/docs/database/rest/auth
---

# Authenticate REST requests

Send a Google OAuth2 access token for server access, or a Firebase ID token to act as a user.

## Signature / Usage

### Google OAuth2 access token

Adapted (not in the official docs): `google.auth.JWT` receives an options object instead of positional arguments.

```js
var {google} = require("googleapis");

// Load the service account key JSON file.
var serviceAccount = require("path/to/serviceAccountKey.json");

// Define the required scopes.
var scopes = [
  "https://www.googleapis.com/auth/userinfo.email",
  "https://www.googleapis.com/auth/firebase.database"
];

// Authenticate a JWT client with the service account.
var jwtClient = new google.auth.JWT({
  email: serviceAccount.client_email,
  key: serviceAccount.private_key,
  scopes: scopes
});

// Use the JWT client to generate an access token.
jwtClient.authorize(function(error, tokens) {
  if (error) {
    console.log("Error making request to generate access token:", error);
  } else if (tokens.access_token === null) {
    console.log("Provided service account does not have permission to generate access tokens");
  } else {
    var accessToken = tokens.access_token;

    // See the "Using the access token" section below for information
    // on how to use the access token to send authenticated requests to
    // the Realtime Database REST API.
  }
});
```

Adapted (not in the official docs): the token is sent in the documented `Authorization` header instead of the URL.

```bash
curl -H "Authorization: Bearer <ACCESS_TOKEN>" "https://<DATABASE_NAME>.firebaseio.com/users/ada/name.json"
```

### Firebase ID token

```bash
curl "https://<DATABASE_NAME>.firebaseio.com/users/ada/name.json?auth=<ID_TOKEN>"
```

Both return `200 OK` and the data:

```json
{"first":"Ada","last":"Lovelace"}
```

## Options / Props

| Credential | How to send it | Access |
| --- | --- | --- |
| Google OAuth2 access token | `Authorization: Bearer <ACCESS_TOKEN>` header or `access_token=` parameter | Full read and write; bypasses Security Rules |
| Firebase ID token | `auth=` parameter | Evaluated by Security Rules as that user |
| Database secret (legacy) | `auth=` parameter | Long-lived; migrate to one of the methods above |

| Required OAuth2 scope |
| --- |
| `https://www.googleapis.com/auth/userinfo.email` |
| `https://www.googleapis.com/auth/firebase.database` |

## Notes

- Never commit a service account key, put it in a client app or log it.
- Tokens in a URL can end up in proxy and server logs and in shell history. Use the header for access tokens. The page documents only the `auth=` parameter for ID tokens, which expire after a short time.
- Generate a new database secret and revoke the old one when someone with access to it leaves the project.
- Corrected: the official example calls `new google.auth.JWT(email, null, key, scopes)`. The constructors in `google-auth-library` 10.5.0 and 11.4.1, which `googleapis` 191.0.0 depends on, accept only an options object.
- Source: https://www.npmjs.com/package/google-auth-library/v/11.4.1 (`JWT` constructor, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/database/rest/auth (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Save data](./rest-save-data.md)
- [Manage Security Rules over REST](./rest-app-management.md)
- [Security Rules](./security.md)
