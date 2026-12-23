---
source: https://firebase.google.com/docs/remote-config/personalization
---

# Remote Config personalization

Select the parameter value for each user automatically to optimize an objective measured by Google Analytics.

## Signature / Usage

Inspect the assignments in BigQuery. Snippet taken from https://firebase.google.com/docs/remote-config/personalization/bigquery

```sql
# Select all personalization_assignment events
SELECT *
FROM `PROJECT_ID.analytics_ANALYTICS_PROPERTY_ID.events_DATE_SHARD`
WHERE event_name = 'personalization_assignment'
LIMIT 10
```

## Options / Props

| Objective | Optimizes |
| --- | --- |
| User engagement time | Sum of engagement time |
| Ad clicks | Number of ad click events |
| Ad impressions | Number of ad impressions |
| Custom metric | Count of any Analytics event, or sum of an event parameter: ratings, purchases, level completions, ad revenue, sharing |

| Personalization preferred | A/B Testing preferred |
| --- | --- |
| Each user can benefit from a different experience | You want one best experience for all users or a segment |
| Continuous optimization | A test in a fixed time window |
| The goal is a weighted sum of Analytics events | Several competing metrics need evaluation |
| The objective matters regardless of trade-offs | You need statistical significance before a release |
| No manual review needed | Manual review preferred |

## Notes

- Not available for web apps: the required SDKs are iOS, Android, C++, and Unity (see [Get started](./personalization-get-started.md)). The template, the console, and BigQuery are platform-independent.
- Path: implement two or more alternative experiences, make them configurable with a parameter, then enable personalization for that parameter. Conditions can limit it to user groups.
- Results are compared with a holdout group that keeps a random alternative; the difference is the lift.
- A good candidate has a different optimum per user, a measurable success event, and a low-risk UX change, for example the timing of a rating prompt.
- Case studies: [Ahoy Games](https://firebase.google.com/case-studies/ahoy-games) and [Halfbrick](https://firebase.google.com/case-studies/halfbrick-personalization).
- Source: https://firebase.google.com/docs/remote-config/personalization (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [About personalization](./personalization-about.md)
- [Use cases](./personalization-use-cases.md)
- [BigQuery export](./personalization-bigquery.md)
- [Rollouts](./rollouts.md)
