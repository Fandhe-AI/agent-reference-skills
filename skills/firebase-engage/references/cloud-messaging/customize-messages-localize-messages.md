---
source: https://firebase.google.com/docs/cloud-messaging/customize-messages/localize-messages
---

# Localize messages

Send `*_loc_key` and `*_loc_args` so each device renders text in its own language.

## Signature / Usage

Payload with localization keys (comments are part of the official example):

```jsonc
{
  "message": {
    "token": "DEVICE_REGISTRATION_TOKEN",

    "android": {
      "notification": {
        // Android keys match strings.xml resource names
        "title_loc_key": "welcome_title",
        "title_loc_args": ["Alice"],
        "body_loc_key": "new_message_body",
        "body_loc_args": ["3", "Bob"]
      }
    },

    "apns": {
      "payload": {
        "aps": {
          "alert": {
            // iOS uses 'title-loc-key' and 'loc-key' (for the body)
            "title-loc-key": "WELCOME_TITLE",
            "title-loc-args": ["Alice"],
            "loc-key": "NEW_MESSAGE_BODY",
            "loc-args": ["3", "Bob"]
          }
        }
      }
    }
  }
}
```

Admin SDK:

```javascript
var topicName = 'industry-tech';

var message = {
  android: {
    ttl: 3600000,
    notification: {
      bodyLocKey: 'STOCK_NOTIFICATION_BODY',
      bodyLocArgs: ['FooCorp', '11.80', '835.67', '1.43']
    }
  },
  apns: {
    payload: {
      aps: {
        alert: {
          locKey: 'STOCK_NOTIFICATION_BODY',
          locArgs: ['FooCorp', '11.80', '835.67', '1.43']
        }
      }
    }
  },
  topic: topicName,
};

getMessaging().send(message)
  .then((response) => {
    // Response is a message ID string.
    console.log('Successfully sent message:', response);
  })
  .catch((error) => {
    console.log('Error sending message:', error);
  });
```

REST.

Adapted (not in the official docs): the stray `'` after the final brace is removed.

```http
POST https://fcm.googleapis.com/v1/projects/myproject-b5ae1/messages:send HTTP/1.1

Content-Type: application/json
Authorization: Bearer ya29.ElqKBGN2Ri_Uz...HnS_uNreA
{
  "message": {
    "topic":"Tech",
    "android": {
      "ttl":"3600s",
      "notification": {
        "body_loc_key": "STOCK_NOTIFICATION_BODY",
        "body_loc_args": ["FooCorp", "11.80", "835.67", "1.43"]
      }
    },
    "apns": {
      "payload": {
        "aps": {
          "alert": {
            "loc-key": "STOCK_NOTIFICATION_BODY",
            "loc-args": ["FooCorp", "11.80", "835.67", "1.43"]
          }
        }
      }
    }
  }
}
```

## Options / Props

| FCM field | Description |
| --- | --- |
| `title_loc_key`, `body_loc_key` | String resource keys in the client app |
| `title_loc_args`, `body_loc_args` | Array of strings substituted into the format specifiers, in placeholder order |
| `apns.payload.aps.alert` `title-loc-key`, `loc-key`, `title-loc-args`, `loc-args` | Apple equivalents |

## Notes

- Define the keys in the app: Android `res/values/strings.xml` (and `values-<lang>` directories), Apple `Localizable.strings` or a String Catalog. Those resource files are omitted here.
- All `*_loc_args` elements must be strings, even numbers. They reach the client formatter as strings, so use string specifiers in the resources: `%1$s` on Android, not `%1$d`, and `%@` (or the positional `%1$@`) on Apple.
- Corrected: the official text says that the client formatter converts the strings by the format specifier (`%ld` or `%1$d`), and its sample resources use those specifiers. The Android SDK (`NotificationParams.getLocalizationArgsForKey`) builds a `String[]` and passes it to `Resources.getString()`, where `%d` does not accept a string.
- Apple documents `title-loc-args` and `loc-args` as arrays of strings whose items replace each `%@` in the localized string, and also lists the positional form `%n$@`. Apple's payload pages do not say what happens with `%ld`, which the official FCM sample uses for the message count.
- The Admin SDK uses `bodyLocKey` / `bodyLocArgs` under `android.notification` and `locKey` / `locArgs` under `apns.payload.aps.alert`; its Android `ttl` is in milliseconds, the REST `ttl` is a string such as `3600s`.
- Official example correction: the REST example ends with `}'`; the `'` has no opening quote in this request-line form (it is not a `curl` command) and would make the body invalid JSON.
- Source: https://firebase.google.com/docs/cloud-messaging/customize-messages/localize-messages (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://developer.apple.com/documentation/usernotifications/generating-a-remote-notification (retrieved 2026-12-23; facts only)
- Source: https://developer.apple.com/library/archive/documentation/NetworkingInternet/Conceptual/RemoteNotificationsPG/PayloadKeyReference.html (archived; retrieved 2026-12-23; facts only)

## Related

- [Cross-platform customization](./customize-messages-cross-platform.md)
