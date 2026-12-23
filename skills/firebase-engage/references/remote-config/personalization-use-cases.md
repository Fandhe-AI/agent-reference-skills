---
source: https://firebase.google.com/docs/remote-config/personalization/use-cases
---

# Personalization use cases

Example parameters, alternative values, objectives, and metrics for four common personalizations.

## Signature / Usage

Compare the assigned values after launch. Snippet taken from https://firebase.google.com/docs/remote-config/personalization/bigquery

```sql
# Select all personalization_assignment events
SELECT *
FROM `PROJECT_ID.analytics_ANALYTICS_PROPERTY_ID.events_DATE_SHARD`
WHERE event_name = 'personalization_assignment'
LIMIT 10
```

## Options / Props

| Use case | Parameter | Alternative values | Objective | Additional metric |
| --- | --- | --- | --- | --- |
| [Ad impression revenue](https://firebase.google.com/docs/remote-config/personalization/use-cases/optimize-ad-revenue) | `minigame` (default `no_game`) | `tictactoe`, `word_scramble`, `race` | Ad Impression, SUM of `value` | User engagement time |
| [Ad placement](https://firebase.google.com/docs/remote-config/personalization/use-cases/ad-placement) | `ad_placement` | `top-left`, `bottom`, `middle-panel`, `full-screen` | `ad_clicks` | `user_engagement` |
| [Ad frequency](https://firebase.google.com/docs/remote-config/personalization/use-cases/ad-frequency) | `ad_display_freq_in_min` | `2`, `10`, `50` | `user_engagement` | `ad_click` |
| [Difficulty selection](https://firebase.google.com/docs/remote-config/personalization/use-cases/difficulty-selection) | `level_difficulty` | `easy`, `medium`, `difficult`, `impossible` | `user_engagement` | `level_complete` |

## Notes

- Choose an event that triggers often and values that should lead to clearly different outcomes. Best results need at least 10,000 users and more than 1,000 triggering events per week.
- Ad revenue: log `ad_impression` with `currency` and `value`, always in the same base currency, or limit the personalization to one region with a condition. Up to five alternative values are possible.
- When optimizing for ad clicks, track `user_engagement` so that you notice a drop in engagement.
- Difficulty selection can also optimize ad impression revenue or `in_app_purchase`.
- The official pages spell the ad click event `ad_clicks` in one table and `ad_click` in another. Check the exact name in Analytics, Events.
- Let a personalization run for 14 days or longer; a value stays with a user for 24 hours.
- The four official use case pages are merged here because they consist of small tables and console steps.
- Source: https://firebase.google.com/docs/remote-config/personalization/use-cases/optimize-ad-revenue, https://firebase.google.com/docs/remote-config/personalization/use-cases/ad-placement, https://firebase.google.com/docs/remote-config/personalization/use-cases/ad-frequency, https://firebase.google.com/docs/remote-config/personalization/use-cases/difficulty-selection (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/remote-config/personalization/use-cases (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Personalization](./personalization.md)
- [Get started](./personalization-get-started.md)
- [BigQuery export](./personalization-bigquery.md)
