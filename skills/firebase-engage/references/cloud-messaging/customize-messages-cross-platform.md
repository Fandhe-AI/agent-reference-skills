---
source: https://firebase.google.com/docs/cloud-messaging/customize-messages/cross-platform
---

# Cross-platform customization

Combine common fields with `android`, `apns`, and `webpush` blocks in one send request.

## Signature / Usage

Common notification with platform delivery options.

Adapted (not in the official docs): adds the missing colon after `notification` and removes a trailing comma.

```json
{
  "message":{
     "token":"bk3RNwTe3H0:CI2k_HHwgIpoDKCIZvvDMExUdFQ3P1...",
     "notification":{
       "title":"Match update",
       "body":"Arsenal goal in added time, score is now 3-0"
     },
     "android":{
       "ttl":"86400s",
       "notification": {
         "click_action":"OPEN_ACTIVITY_1"
       }
     },
     "apns": {
       "headers": {
         "apns-priority": "5"
       },
       "payload": {
         "aps": {
           "category": "NEW_MESSAGE_CATEGORY"
         }
       }
     },
     "webpush":{
       "headers":{
         "TTL":"86400"
       }
     }
   }
 }
```

Android icon and color:

```javascript
const topicName = 'industry-tech';

const message = {
  notification: {
    title: '`$FooCorp` up 1.43% on the day',
    body: 'FooCorp gained 11.80 points to close at 835.67, up 1.43% on the day.'
  },
  android: {
    notification: {
      icon: 'stock_ticker_update',
      color: '#7e55c3'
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

Image in the notification.

Adapted (not in the official docs): the web image is set in `webpush.notification.image` instead of `webpush.headers`, the APNs image option uses the Admin SDK type's `fcmOptions.imageUrl`, and the image URL has a path.

```javascript
const topicName = 'industry-tech';

const message = {
  notification: {
    title: 'Sparky says hello!'
  },
  android: {
    notification: {
      imageUrl: 'https://foo.bar/pizza-monster.png'
    }
  },
  apns: {
    payload: {
      aps: {
        'mutable-content': 1
      }
    },
    fcmOptions: {
      imageUrl: 'https://foo.bar/pizza-monster.png'
    }
  },
  webpush: {
    notification: {
      image: 'https://foo.bar/pizza-monster.png'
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

Click action.

Adapted (not in the official docs): the web `link` is an absolute HTTPS URL because click actions accept only HTTPS URLs.

```javascript
const topicName = 'industry-tech';

const message = {
  notification: {
    title: 'Breaking News....'
  },
  android: {
    notification: {
      clickAction: 'news_intent'
    }
  },
  apns: {
    payload: {
      aps: {
        'category': 'INVITE_CATEGORY'
      }
    }
  },
  webpush: {
    fcmOptions: {
      link: 'https://example.com/breakingnews.html'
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

## Options / Props

| Field group | Use |
| --- | --- |
| `notification.title`, `notification.body`, `data` | Common; interpreted by all app instances and usable for topic sends |
| `android`, `apns`, `webpush` | Platform-specific values, or different values per platform (for example TTL is seconds on Android and a date on Apple) |

| Image | Setting |
| --- | --- |
| Android | `android.notification.image` (REST), `imageUrl` (Admin SDK) |
| Apple | `apns.fcm_options.image` (REST); needs a Notification Service Extension, `mutable-content` 1, and a URL with a file extension |
| Web | `webpush.notification.image` (REST and Admin SDK) |

## Notes

- Image limit is 1MB (300KB for uploads from the Notifications composer). Cloud Storage images follow its quota limits.
- Android `color` is `#rrggbb` and `icon` must be a drawable resource of the app.
- The Admin examples need `getMessaging` from `firebase-admin/messaging`.
- Official example corrections: the first JSON example lacks the colon in `"notification"{` under `android` and has a trailing comma after `"apns-priority": "5"`, so it is not valid JSON.
- The official image example writes `apns.fcm_options.image` (the REST names) in Admin SDK code; the `ApnsConfig` type in `firebase-admin` 14.7.0 declares `fcmOptions.imageUrl`.
- Corrected: the official image examples (Node.js and REST) put the web image in `webpush.headers.image`. The REST reference defines `webpush.headers` as Web Push protocol (RFC 8030) HTTP headers and `webpush.notification` as the Web Notification options, and `firebase-admin` 14.7.0 declares `WebpushNotification.image` as the "URL of an image to be displayed in the notification".
- The official Node.js image example uses `https://foo.bar.pizza-monster.png`, which is a host name without a path; the REST example on the same page uses `https://foo.bar/pizza-monster.png`, which is used here.
- The official click action example sets `webpush.fcmOptions.link` to the relative `breakingnews.html`; the `WebpushFcmOptions.link` documentation in `firebase-admin` 14.7.0 states that HTTPS is required, so `https://example.com/breakingnews.html` (a placeholder host) is used.
- Omitted: the REST forms of the same examples (color, image, click action).
- Replace `example.com` in the web `link` with the host that serves your service worker; the web SDK ignores clicks on links to other hosts. See [Receive messages on web](./web-receive-messages.md).
- Admin SDK `android.ttl` is a number in milliseconds; REST `ttl` is a string in seconds such as `4500s`.
- Source: https://firebase.google.com/docs/cloud-messaging/customize-messages/cross-platform (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Message types](./customize-messages-set-message-type.md)
- [Localization](./customize-messages-localize-messages.md)
- [Send with the Admin SDK](./send-admin-sdk.md)
