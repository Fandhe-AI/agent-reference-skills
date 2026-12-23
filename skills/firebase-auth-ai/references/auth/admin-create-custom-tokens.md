---
source: https://firebase.google.com/docs/auth/admin/create-custom-tokens
---

# Create Custom Tokens (Admin SDK)

Mint signed JWTs on your server, send them to a client, and sign in with `signInWithCustomToken()`. Custom tokens authenticate users against an existing credential system; their contents appear in `auth` / `request.auth` in Security Rules.

## Signature / Usage

```javascript
const uid = 'some-uid';

getAuth()
  .createCustomToken(uid)
  .then((customToken) => {
    // Send token back to client
  })
  .catch((error) => {
    console.log('Error creating custom token:', error);
  });
```

Additional claims:

```javascript
const userId = 'some-uid';
const additionalClaims = {
  premiumAccount: true,
};

getAuth()
  .createCustomToken(userId, additionalClaims)
  .then((customToken) => {
    // Send token back to client
  })
  .catch((error) => {
    console.log('Error creating custom token:', error);
  });
```

Custom tokens expire after one hour.

### Service account for signing

Initialize with Application Default Credentials and no service account ID, so the SDK discovers one in a Google-managed environment:

```javascript
initializeApp();
```

For local testing without a key file, sign in with your own credentials, specify a service account ID, and give your user the **Service Account Token Creator** role on that account:

```bash
gcloud auth application-default login
```

Or specify the service account ID whose Google-managed keys sign the tokens:

```javascript
initializeApp({
  serviceAccountId: 'my-client-id@my-project-id.iam.gserviceaccount.com',
});
```

A service account key file is the third option, only for environments outside Google Cloud where the two methods above are unavailable.

### Sign in on the client

Adapted (not in the official docs): replaced the namespaced `firebase.auth().signInWithCustomToken` with the modular `signInWithCustomToken`.

```javascript
import { getAuth, signInWithCustomToken } from "firebase/auth";

signInWithCustomToken(getAuth(), token)
  .then((userCredential) => {
    // Signed in
    var user = userCredential.user;
    // ...
  })
  .catch((error) => {
    var errorCode = error.code;
    var errorMessage = error.message;
    // ...
  });
```

A user record is created if the account does not exist.

### Use the UID and claims in Security Rules

Realtime Database:

```json
{
  "rules": {
    "premiumContent": {
      ".read": "auth.token.premiumAccount === true"
    }
  }
}
```

Cloud Storage:

```text
service firebase.storage {
  match /b/<your-firebase-storage-bucket>/o {
    match /premiumContent/{filename} {
      allow read, write: if request.auth.token.premiumAccount == true;
    }
  }
}
```

## Options / Props

Claims of a custom token made with a third-party JWT library:

| Claim | Meaning | Value |
| --- | --- | --- |
| `alg` | Algorithm | `"RS256"` |
| `iss` | Issuer | Email of the signing service account |
| `sub` | Subject | Same as `iss` |
| `aud` | Audience | `"https://identitytoolkit.googleapis.com/google.identity.identitytoolkit.v1.IdentityToolkit"` |
| `iat` | Issued at | Current time, seconds since the UNIX epoch |
| `exp` | Expiration | At most 3600 seconds after `iat`. The signed-in session continues until invalidated or signed out |
| `uid` | User ID | String of 1 to 128 characters |
| `claims` (optional) | Custom claims | Available in Security Rules |

## Notes

- Source: https://firebase.google.com/docs/auth/admin/create-custom-tokens (retrieved 2026-12-23)
- Reserved names that cannot be used as additional claims: `acr`, `amr`, `at_hash`, `aud`, `auth_time`, `azp`, `cnf`, `c_hash`, `exp`, `iat`, `iss`, `jti`, `nbf`, `nonce`, `sub`, `firebase`, `user_id`. Without a local key you can have Google sign the payload with the IAM Credentials [`signJwt`](https://cloud.google.com/iam/docs/reference/credentials/rest/v1/projects.serviceAccounts/signJwt) method (requires Service Account Token Creator).
- **Any active service account in the project can mint custom tokens for any UID, even with zero IAM roles.** Anyone holding an exported key of any service account, or `iam.serviceAccounts.signBlob` / `signJwt` on one, can impersonate any user, bypass MFA and blocking functions, and override stored claims. Mitigations: disable service account key creation and upload with the `iam.managed.disableServiceAccountKeyCreation` / `KeyUpload` organization policy constraints, delete exported keys, grant signing roles on specific service accounts only (never project-wide), or isolate Authentication in a dedicated project.
- Never commit key files to version control. Local signing is not recorded in IAM audit logs; consider Workload Identity Federation instead of keys.
- A service account ID is not sensitive, but the identity that calls the signing service (for example `{project-name}@appspot.gserviceaccount.com`, or your user account locally) needs `iam.serviceAccounts.signBlob`. The ID is discovered at the first token creation and cached.
- Troubleshooting:
  - IAM API not enabled: open the URL in the error and click **Enable API**.
  - `Permission iam.serviceAccounts.signBlob is required`: grant **Service Account Token Creator** to the signing account (1st gen Cloud Functions use the App Engine default account, 2nd gen the Compute Engine default account).
  - `Failed to determine service account ID`: the SDK is not initialized properly; run in a Google environment with a metadata server, specify the ID, or use a key file.
- Adapted: the official Web tab uses the namespaced `firebase.auth()` API; `firebase` 13.5.1 provides it only through the compat packages, so the modular function is used.

## Related

- [Custom claims](./admin-custom-claims.md)
- [Verify ID tokens](./admin-verify-id-tokens.md)
- [Admin SDK overview](./admin.md)
