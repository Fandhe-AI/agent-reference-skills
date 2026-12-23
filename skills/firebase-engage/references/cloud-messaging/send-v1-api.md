---
source: https://firebase.google.com/docs/cloud-messaging/send/v1-api
---

# Send with the FCM HTTP v1 API

Authorize requests with ADC or a service account and `POST` to `messages:send`.

## Signature / Usage

Request and cURL form:

```http
POST https://fcm.googleapis.com/v1/projects/myproject-b5ae1/messages:send HTTP/1.1

Content-Type: application/json
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA

{
   "message":{
      "token":"bk3RNwTe3H0:CI2k_HHwgIpoDKCIZvvDMExUdFQ3P1...",
      "notification":{
        "body":"This is an FCM notification message!",
        "title":"FCM Message"
      }
   }
}
```

```bash
curl -X POST -H "Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA" -H "Content-Type: application/json" -d '{
"message":{
   "notification":{
     "title":"FCM Message",
     "body":"This is an FCM Message"
   },
   "token":"bk3RNwTe3H0:CI2k_HHwgIpoDKCIZvvDMExUdFQ3P1..."
}}' https://fcm.googleapis.com/v1/projects/myproject-b5ae1/messages:send
```

Initialize the Admin SDK with Application Default Credentials. Snippet taken from https://firebase.google.com/docs/cloud-messaging/send/admin-sdk

```javascript
import { initializeApp, applicationDefault } from 'firebase-admin/app';

initializeApp({
  // The credential is configured to be the sender project's service
  // account key via the environment variable GOOGLE_APPLICATION_CREDENTIALS
  credential: applicationDefault(),
  projectId: '<TARGET_PROJECT_ID>',
});
```

Set the key file path for ADC outside Google environments:

```bash
export GOOGLE_APPLICATION_CREDENTIALS="KEY_FILE_PATH"
```

Mint an access token without the Admin SDK.

Adapted (not in the official docs): the positional `google.auth.JWT` constructor is replaced with the options object accepted by current google-auth-library versions, and the key file path is replaced with a neutral placeholder.

```javascript
 function getAccessToken() {
  return new Promise(function(resolve, reject) {
    const key = require('./service-account.json');
    const jwtClient = new google.auth.JWT({
      email: key.client_email,
      key: key.private_key,
      scopes: SCOPES,
    });
    jwtClient.authorize(function(err, tokens) {
      if (err) {
        reject(err);
        return;
      }
      resolve(tokens.access_token);
    });
  });
}
```

```javascript
headers: {
  'Authorization': 'Bearer ' + accessToken
}
```

Send to the target project when using another project's token.

Adapted (not in the official docs): `projects/` is added to the path.

```http
POST https://fcm.googleapis.com/v1/projects/TARGET_PROJECT_ID/messages:send
```

Test notification body for a registration token, topic, or condition.

Adapted (not in the official docs): `projects/` is added to the URL.

```http
POST https://fcm.googleapis.com/v1/projects/projectId/messages:send
```

```javascript
{
  "message": {
    "token": REGISTRATION_TOKEN,
    "notification": {
      "title": "FCM API test",
      "body": "This is the body of the notification.",
      "image": "https://firebase.google.com/static/images/products/cloud-messaging/cloud-messaging-hero_1x.png"
    }
  }
}
```

## Options / Props

| Authorization strategy | Use when |
| --- | --- |
| Application Default Credentials | Compute Engine, GKE, App Engine, Cloud Functions; combine with the Admin SDK for full automation |
| Service account JSON file | Non-Google servers; set `GOOGLE_APPLICATION_CREDENTIALS` (preferred over passing a path in code) |
| Short-lived OAuth 2.0 token | Calling the REST API directly; scope `https://www.googleapis.com/auth/firebase.messaging` |

| `message` target | Notes |
| --- | --- |
| `fid` | Firebase Installation ID (recommended) |
| `token` | Deprecated; also accepts FIDs during the transition |
| `topic`, `condition` | See [send to topics](./send-topic-messages.md) |

## Notes

- ADC lookup order: (1) the file that `GOOGLE_APPLICATION_CREDENTIALS` points to, (2) the local ADC file created by `gcloud auth application-default login`, (3) the service account attached to the runtime, returned by the metadata server. If none is usable, the call fails.
- Corrected: the official FCM page omits step 2. On a developer machine a leftover local ADC file is used before any attached service account, so check which identity is active before sending. Order from https://docs.cloud.google.com/docs/authentication/application-default-credentials (retrieved 2026-12-23).
- Generate a key file in Settings, Service accounts, Generate New Private Key, and store it securely; referencing it from code risks exposing credentials.
- Cross-project: enable the API in the sender project, create the service account there, grant Firebase Cloud Messaging API Admin in the target project, and use the sender's token against the target project's endpoint. Workload Identity can replace a downloaded key.
- The success response is `{"name": "projects/<project>/messages/<id>"}`.
- The official URLs `v1/TARGET_PROJECT_ID/messages:send` and `v1/projectId/messages:send` lack `projects/`; the discovery document (revision 20261211) defines `v1/projects/{projectsId}/messages:send`.
- The official ADC example uses `admin.credential.applicationDefault()`, which `firebase-admin` 14.7.0 does not export from the root; the modular example above is used instead.
- `./service-account.json` stands for your own downloaded key file. Keep it out of version control; the official example uses `../placeholders/service-account.json`.
- The token-minting example needs `google` from `googleapis` and a `SCOPES` value; `REGISTRATION_TOKEN` in the sample body is a placeholder to quote and replace.
- The official token-minting example passes positional arguments to `google.auth.JWT`; `google-auth-library` 11.4.1 declares only an options-object constructor.
- The official examples target `token` only. The discovery document marks `token` as deprecated and provides `fid`.
- Source: https://firebase.google.com/docs/cloud-messaging/send/v1-api (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Send with the Admin SDK](./send-admin-sdk.md)
- [Send with AndroidConfigV2](./send-v2-api.md)
- [Error codes](./error-codes.md)
