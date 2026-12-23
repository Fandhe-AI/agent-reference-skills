---
source: https://firebase.google.com/docs/remote-config/pricing
---

# Remote Config pricing

Usage-based pricing for fetch requests, in effect since September 1, 2026, with grace periods for existing projects.

## Signature / Usage

A longer minimum fetch interval lowers the number of billable fetches. Snippet taken from https://firebase.google.com/docs/remote-config/optimization-best-practices

```javascript
// Set a 24-hour minimum fetch interval (86,400,000 ms)
remoteConfig.settings.minimumFetchIntervalMillis = 86400000;
```

## Options / Props

| Fetch requests per project and day | Spark plan | Blaze plan |
| --- | --- | --- |
| Up to 100,000 | No cost | No cost |
| 100,001 to 10,000,000 | Throttled after the grace period | $0.06 per 10,000 requests |
| Over 10,000,000 | Throttled after the grace period | $0.01 per 10,000 requests |

Personalization, rollouts, and A/B Testing integration are included in both plans.

| Project | Grace period |
| --- | --- |
| Remote Config enabled before September 1, 2026, Spark | 3 months; enforcement from December 1, 2026. Upgrading to Blaze before November 15, 2026 extended it to February 1, 2027 |
| Remote Config enabled before September 1, 2026, Blaze | 5 months; standard pricing from February 1, 2027, no action required |
| Enabled on or after September 1, 2026, or transition period expired, Spark | 30 days from the first day over 100,000 requests, then throttling from day 31. The countdown does not pause or reset |
| Same, Blaze | No throttling; usage over 100,000 per day is charged |

| Counts as a fetch request | Does not count |
| --- | --- |
| `fetchConfig()` or `fetchAndActivate()` calls that reach the server | Reads from the cache, `activate()`, `getString()` |
| Template retrieval with the REST API or an Admin SDK | Opening a real-time connection |
| The fetch triggered by a real-time invalidation | Calls made internally by other Firebase services |

## Notes

- No billing account is needed to start; it is needed for Blaze. No code or SDK change is needed when switching plans.
- Optimize: avoid low minimum fetch intervals in production (default 12 hours; consider 24 or 48 hours for stable values), do not fetch on every screen transition or render, remove fetches from background jobs, and set billing alerts near 100,000 requests a day.
- Project administrators receive email and console notifications as usage approaches and reaches the limit.
- Usage: the Usage and billing dashboard in the Firebase console, Cloud Billing reports (Blaze), and Quotas & System Limits in the Google Cloud console for `firebaseremoteconfig.googleapis.com`.
- Billing report SKU "Fetch Requests": `37B1-4623-6F54` for projects created on or after September 1, 2026, `598C-0184-404A` for older projects.
- The official text was written before the start date and uses the future tense. Check the official page for current prices.
- Source: https://firebase.google.com/docs/remote-config/pricing (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Fetch optimization](./optimization-best-practices.md)
- [Quotas and limits](./quotas-limits.md)
