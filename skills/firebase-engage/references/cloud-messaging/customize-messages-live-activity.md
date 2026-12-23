---
source: https://firebase.google.com/docs/cloud-messaging/customize-messages/live-activity
---

# Live Activity (server side)

Start, update, and end iOS Live Activities through the HTTP v1 API.

## Signature / Usage

Start (`TIMESTAMP` is a placeholder for a number):

```json
{
"message": {
  "token": "FCM_TOKEN",
  "apns": {
    "live_activity_token": "LIVE_ACTIVITY_PUSH_TO_START_TOKEN",
    "headers": {
      "apns-priority": "10"
    },
    "payload": {
      "aps": {
        "timestamp": TIMESTAMP,
        "event": "start",
        "content-state": {
          "demo": 1
        },
        "attributes-type": "DemoAttributes",
        "attributes": {
          "demoAttribute": 1
        },
        "alert": {
          "title": "test title",
          "body": "test body"
        }
      }
    }
  }
}
}
```

Update:

```json
{
"message": {
  "token": "FCM_TOKEN",
  "apns": {
    "live_activity_token": "LIVE_ACTIVITY_PUSH_TOKEN",
    "headers": {
      "apns-priority": "10"
    },
    "payload": {
      "aps": {
        "timestamp": TIMESTAMP,
        "event": "update",
        "content-state": {
          "test1": 100,
          "test2": "demo"
        },
        "alert": {
          "title": "test title",
          "body": "test body"
        }
      }
    }
  }
}
}
```

End (`DISMISSAL_DATE` is a placeholder):

```json
{
"message": {
  "token": "FCM_TOKEN",
  "apns": {
    "live_activity_token": "LIVE_ACTIVITY_PUSH_TOKEN",
    "headers": {
      "apns-priority": "10"
    },
    "payload": {
      "aps": {
        "timestamp": TIMESTAMP,
        "dismissal-date": DISMISSAL_DATE,
        "event": "end",
        "content-state": {
          "test1": 100,
          "test2": "demo"
        },
        "alert": {
          "title": "test title",
          "body": "test body"
        }
      }
    }
  }
}
}
```

cURL form of the start request:

```bash
curl -X POST -H "Authorization: Bearer OAUTH2_ACCESS_TOKEN" -H "Content-Type: application/json" -d '{
"message": {
"token": "FCM_TOKEN",
"apns": {
  "live_activity_token": "LIVE_ACTIVITY_PUSH_TO_START_TOKEN",
  "headers": {
    "apns-priority": "10"
  },
  "payload": {
    "aps": {
      "timestamp": TIMESTAMP,
      "event": "start",
      "content-state": {
        "demo": 1
      },
      "attributes-type": "DemoAttributes",
      "attributes": {
        "demoAttribute": 1
      },
      "alert": {
        "title": "test title",
        "body": "test body"
      }
    }
  }
}
}
}' https://fcm.googleapis.com/v1/projects/YOUR_PROJECT_ID/messages:send
```

## Options / Props

| Field | Description |
| --- | --- |
| `token` | FCM registration token of the target app |
| `apns.live_activity_token` | Push-to-start token (start) or push token (update, end) from ActivityKit |
| `apns.headers.apns-priority` | `10` in the official examples |
| `aps.event` | `start`, `update`, or `end` |
| `aps.content-state` | Activity state |
| `aps.attributes-type`, `aps.attributes` | Attributes type and values (start only) |
| `aps.dismissal-date` | When the ended activity is dismissed (end) |

## Notes

- Requires iOS 16.1 for Live Activities and iOS 17.2 to start one remotely; the client app must have FCM set up on Apple platforms.
- Apple token acquisition and the client code are outside this skill; see Apple's ActivityKit documentation.
- `TIMESTAMP` and `DISMISSAL_DATE` are kept unquoted as in the official examples, so the bodies are not valid JSON until you replace them with numbers (UNIX time in seconds).
- The update and end cURL forms follow the start form with their JSON bodies.
- Source: https://firebase.google.com/docs/cloud-messaging/customize-messages/live-activity (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Send with the HTTP v1 API](./send-v1-api.md)
- [Message priority](./customize-messages-setting-message-priority.md)
