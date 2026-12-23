---
source: https://firebase.google.com/docs/auth/limits
---

# Authentication Limits

Frequency and account limits of Firebase Authentication operations. If you need higher thresholds, contact Firebase support at least two weeks in advance.

## Signature / Usage

Operations such as sending phone verification codes are subject to these limits.

Snippet taken from <https://firebase.google.com/docs/auth/web/phone-auth>.

```javascript
import { getAuth, signInWithPhoneNumber } from "firebase/auth";

const phoneNumber = getPhoneNumberFromUserInput();
const appVerifier = window.recaptchaVerifier;

const auth = getAuth();
signInWithPhoneNumber(auth, phoneNumber, appVerifier)
    .then((confirmationResult) => {
      // SMS sent. Prompt user to type the code from the message, then sign the
      // user in with confirmationResult.confirm(code).
      window.confirmationResult = confirmationResult;
      // ...
    }).catch((error) => {
      // Error; SMS not sent
      // ...
    });
```

## Options / Props

| Operation | Limit |
| --- | --- |
| Tier 1 / Tier 2 daily active users (Identity Platform, Spark plan) | 3000 / 2 per day |
| New account creation | 100 accounts/hour per IP address (temporary increases can be scheduled in the console) |
| Account deletion / batch account deletion | 10 accounts/second / 1 request/second |
| Account configuration updates | 10 requests/second |
| Anonymous / registered accounts | 100 million / unlimited |
| Address verification emails (Spark / Blaze) | 1000 / 100,000 per day |
| Address change emails (Spark / Blaze) | 1000 / 10,000 per day |
| Password reset emails (Spark / Blaze) | 150 / 10,000 per day |
| Email link sign-in emails (Spark / Blaze) | 5 / 25,000 per day |
| Address verification links (Spark / Blaze) | 10,000 / 1,000,000 per day |
| Password reset links (Spark / Blaze) | 1500 / 100,000 per day |
| Sign-in links (Spark / Blaze) | 20,000 / 250,000 per day |
| Phone user sign-ins | 1600/minute, plus pricing limits |
| Verification code SMS messages | Blaze plan only; Firebase Authentication 3000 sent/day, with Identity Platform no limit |
| Verification requests | 150 requests/IP address/hour |
| Verification SMS per phone number | 5 SMS / 4 hours (subject to change) |
| Verification SMS sending | 900 sent/minute, 3,000 sent/day (upgrade to Identity Platform for higher SMS limits) |
| Verification SMS per IP address | 50 sent/minute, 500 sent/hour |

### Identity Toolkit and token service APIs

| Operation | Limit |
| --- | --- |
| Queries per user / per project | 30,000 / 180,000 requests/minute |
| Account uploads / downloads per project (admin only) | 3,600 / 21,000 requests/minute |
| UserInfo queries per project (admin only) | 900 requests/minute |
| Configuration updates per project, and per project and user (admin only) | 300 requests/minute |
| Bulk delete accounts per project (admin only) | 60 requests/minute |
| Custom token sign-ins per project | 45,000 sign-ins/minute |
| `createAuthURI` calls per IP address | 120 requests/hour |
| Blocking function invocations per project | 4,000 requests/minute |
| `GetAccountInfo` per project (admin only) | 500,000 requests/minute |
| Token exchange per project | 18,000 exchanges/minute |

## Notes

- Source: https://firebase.google.com/docs/auth/limits (retrieved 2026-12-23)
- Limits apply per customer and can change without notice. Abuse protections may be enabled without warning on accounts with suspicious traffic patterns.
- The limits for email link sign-in emails were recently changed; add a billing instrument to go beyond 5 per day.
- `fetchSignInMethodsForEmail(email)` and `fetchProvidersForEmail()` use the `createAuthURI` endpoint.
- To stay within SMS limits during testing, use [fictional phone numbers](./web-phone-auth.md) or several devices. [Activity Logging](https://cloud.google.com/identity-platform/docs/activity-logging) lets you track codes sent per number.

## Related

- [Phone sign-in](./web-phone-auth.md)
- [FAQ and troubleshooting](./faq-and-troubleshooting.md)
