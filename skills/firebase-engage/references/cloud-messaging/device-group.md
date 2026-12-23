---
source: https://firebase.google.com/docs/cloud-messaging/device-group
---

# Device group messaging (deprecated)

Deprecated: removed on September 29, 2027, and new projects cannot onboard after December 1, 2026. Migrate off; see [the migration guide](./migrate-off-device-groups.md).

## Signature / Usage

Create a group (`POST`):

```http
https://fcm.googleapis.com/fcm/notification
Content-Type:application/json
access_token_auth: true
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA
project_id:SENDER_ID

{
   "operation": "create",
   "notification_key_name": "appUser-Chris",
   "registration_ids": ["bk3RNwTe3H0:CI2k_HHwgIpoDKCIZvvDMExUdFQ3P1...",
                        "cR1rjyj4_Kc:APA91bGusqbypSuMdsh7jSNrW4nzsM...",
                        ... ]
}
```

```json
{
   "notification_key": "APA91bGHXQBB...9QgnYOEURwm0I3lmyqzk2TXQ"
}
```

Get a notification key by name, then export the tokens (both `GET`):

```http
https://fcm.googleapis.com/fcm/notification?notification_key_name=appUser-Chris
Content-Type:application/json
access_token_auth: true
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA
project_id:SENDER_ID
{}
```

```http
https://fcm.googleapis.com/fcm/notification?notification_key=APA91bGHXQBB...9QgnYOEURwm0I3lmyqzk2TXQ
Content-Type:application/json
access_token_auth: true
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA
project_id:SENDER_ID
{}
```

```json
{
   "notification_key_name": "appUser-Chris",
   "registration_ids": ["token1", "token2"]
}
```

Add or remove devices (`POST`):

```http
https://fcm.googleapis.com/fcm/notification
Content-Type:application/json
access_token_auth: true
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA
project_id:SENDER_ID

{
   "operation": "add",
   "notification_key_name": "appUser-Chris",
   "notification_key": "APA91bGHXQBB...9QgnYOEURwm0I3lmyqzk2TXQ",
   "registration_ids": ["bk3RNwTe3H0:CI2k_HHwgIpoDKCIZvvDMExUdFQ3P1..."]
}
```

Send to the group (`token` holds the notification key):

```http
POST https://fcm.googleapis.com/v1/projects/myproject-b5ae1/messages:send HTTP/1.1

Content-Type: application/json
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA

{
   "message":{
      "token":"APA91bGHXQBB...9QgnYOEURwm0I3lmyqzk2TXQ",
      "data":{
        "hello": "This is a Firebase Cloud Messaging device group message!"
      }
   }
}
```

## Options / Props

| Parameter | Usage | Description |
| --- | --- | --- |
| `operation` | Required, string | `create`, `add`, or `remove` |
| `notification_key_name` | Required, string | User-defined group name, unique per client app of a sender ID |
| `notification_key` | Required except for `create` | Identifier returned by `create` |
| `registration_ids` | Required, array of strings | Tokens to add or remove; removing all deletes the group |

## Notes

- A group holds at most 20 members and is managed only by your servers. Management requests go to `https://fcm.googleapis.com/fcm/notification` with `access_token_auth: true`, a bearer token, and `project_id: SENDER_ID`.
- Invalid tokens are dropped when a group is created. `notification_key_name` is optional for add/remove but guards against a wrong key; the official page is inconsistent here, as its parameter table (kept above) marks it `Required` while a note on the same page says it is not required for adding or removing tokens. Each GET returns a different encoded string that is a valid key.
- The export endpoint also goes away on September 29, 2027; retrieve your group data before then.
- Official pages disagree on onboarding: this page says new projects cannot onboard after December 1, 2026, while [troubleshooting](./troubleshooting.md) says new users can onboard before January 1, 2027. The removal date is the same.
- Source: https://firebase.google.com/docs/cloud-messaging/device-group (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Migrate off device groups](./migrate-off-device-groups.md)
- [Send with the HTTP v1 API](./send-v1-api.md)
- [Topic messaging](./topic-messaging.md)
