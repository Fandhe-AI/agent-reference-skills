---
source: https://firebase.google.com/docs/admob
---

# AdMob with Firebase

Connect Google AdMob, the ad platform for mobile apps, with Firebase and Google Analytics.

## Signature / Usage

Add the Google Mobile Ads SDK to `build.gradle` of an Android app. Snippet taken from https://firebase.google.com/docs/admob/faq-and-troubleshooting

```groovy
implementation 'com.google.android.gms:play-services-ads:25.6.0'
```

## Options / Props

| Feature | Mobile Ads SDK and user metrics | Plus link to Firebase | Plus Analytics SDK |
| --- | --- | --- | --- |
| Automatic events, user metrics in AdMob | Yes | Yes | Yes |
| Key metrics in the Firebase console, conversions, audiences, BigQuery export | No | Yes | Yes |
| Custom events and conversions, Remote Config, A/B Testing | No | No | Yes |

| To link an app you need | Role |
| --- | --- |
| AdMob | Admin |
| Firebase | `firebase.links.create`, in Owner and Firebase Admin |
| Google Analytics | Edit or Manage Users on the property |

## Notes

- AdMob is for mobile apps. There is no Firebase SDK for AdMob on web or Node.js, and Windows apps cannot be linked.
- Link the app in the AdMob console, not in the Firebase console. In a multi-user AdMob account only the user who made the first link can add more.
- `firebase-ads` and `firebase-ads-lite` are no longer published. After moving to `play-services-ads`, add `firebase-analytics` yourself if the app calls Analytics.
- User revenue metrics include `in_app_purchase` automatically. Other purchases need your own events; see [Measure ecommerce](../analytics/measure-ecommerce.md).
- By default, the Mobile Ads SDK collects device information, publisher-provided location information, and general in-app purchase information (such as item purchase price and currency). Its use is subject to the [AdMob terms](https://support.google.com/admob/answer/6128543).
- The Swift, Objective-C, Kotlin, Java, and Unity setup is not copied; see the [iOS](https://firebase.google.com/docs/admob/ios/quick-start) and [Android](https://firebase.google.com/docs/admob/android/quick-start) guides.
- Source: https://firebase.google.com/docs/admob (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/admob/analytics-and-firebase (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/admob/faq-and-troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/admob/terms (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Measure ecommerce](../analytics/measure-ecommerce.md)
- [A/B Testing](../ab-testing/overview.md)
