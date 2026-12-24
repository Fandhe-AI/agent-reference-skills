---
source: https://firebase.google.com/docs/analytics
---

# Google Analytics for Firebase

App measurement for web and mobile apps: what is collected, where reports appear, and how the property and the Firebase project relate.

## Signature / Usage

Log an event from a web app. Snippet taken from https://firebase.google.com/docs/analytics/web/get-started

```javascript
import { getAnalytics, logEvent } from "firebase/analytics";

const analytics = getAnalytics();
logEvent(analytics, 'notification_received');
```

## Options / Props

| Firebase console page | Report in Google Analytics | Content |
| --- | --- | --- |
| Dashboard | Firebase overview | Engagement, revenue, releases |
| Realtime Analytics | Realtime | Activity of the last 30 minutes |
| Events | Events | Event and user counts |
| Conversions | Conversions | Conversion events |
| Audiences | Audiences | User segments |
| Custom Definitions | Custom definitions | Dimensions and metrics from parameters and user properties |
| Latest Release | Latest release | Adoption, engagement, stability |
| DebugView | DebugView | Raw events of development devices |

| Product | Effect if the Analytics property is deleted |
| --- | --- |
| Cloud Messaging, In-App Messaging | No targeting, campaign metrics, audiences, or analytics labels |
| Remote Config | No targeted configurations or personalization |
| A/B Testing | Not usable |
| Crashlytics (mobile) | No breadcrumb logs or velocity alerts, and no crash-free users on older SDK versions; see the note below |
| BigQuery, Google Ads, AdMob | Analytics export and integrations stop |

| Limit | Value |
| --- | --- |
| Distinct event names, web data stream | No limit |
| Distinct event names, app data stream | 500 per app user (2,000 with Google Analytics 360) |
| User properties | 25 per project |

## Notes

- Platforms other than web (Apple, Android, Flutter, Unity, C++) have their own [get started guides](https://firebase.google.com/docs/analytics/get-started).
- Data lives in the Google Analytics property, not in the Firebase project. Unlinking empties the console reports, relinking the same property restores them. A deleted property first goes to the trash of Google Analytics, where it can be restored for 35 days ([Analytics help](https://support.google.com/analytics/answer/9305176)). After that, the property and its data are gone for good; the Firebase FAQ describes only this final state.
- Data cannot be moved between Firebase projects. Export both to BigQuery to combine them, or link the existing property to the new project.
- To target users who have *not* done something, create an audience of those who have, and exclude it.
- The reports in the console and in Google Analytics are identical. Raw events are available through the [BigQuery export](https://support.google.com/firebase/answer/6318765).
- The official FAQ also lists crash-free users and velocity alerts as lost for Crashlytics. The Crashlytics guides say that current SDKs no longer use Analytics data to calculate crash-free users; they do not say the same for velocity alerts. See [Crash-free metrics](../crashlytics/crash-free-metrics.md).
- Source: https://firebase.google.com/docs/analytics (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/analytics/get-started (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/analytics/reports (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/analytics/faq-and-troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Get started on web](./web-get-started.md)
- [DebugView](./debugview.md)
