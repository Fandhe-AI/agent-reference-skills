---
source: https://firebase.google.com/docs/ab-testing/ab-concepts
---

# A/B Testing overview and concepts

Compare variants of Remote Config values, notifications, or in-app messages, and read the results.

## Signature / Usage

Experiment membership is a user property on each Analytics event: `firebase_exp_` plus the experiment ID, with the zero-based variant index as value. Count the events per variant:

Adapted (not in the official docs): the date placeholders have eight digits instead of seven.

```sql
  SELECT
    'EXPERIMENT_NAME' AS experimentName,
    CASE userProperty.value.string_value
      WHEN '0' THEN 'Baseline'
      WHEN '1' THEN 'VARIANT_1_NAME'
      WHEN '2' THEN 'VARIANT_2_NAME'
      END AS experimentVariant,
    event_name AS eventName,
    COUNT(*) AS count
  FROM
    `analytics_ANALYTICS_PROPERTY.events_*`,
    UNNEST(user_properties) AS userProperty
  WHERE
    (_TABLE_SUFFIX BETWEEN 'YYYYMMDD' AND 'YYYYMMDD')
    AND userProperty.key = 'firebase_exp_EXPERIMENT_NUMBER'
  GROUP BY
    experimentVariant, eventName
```

## Options / Props

| Experiment type | Platforms | Page |
| --- | --- | --- |
| Remote Config | Web, Android, Apple | [abtest-config](./abtest-config.md) |
| Notifications composer | Android, Apple | [abtest-with-console](./abtest-with-console.md) |
| In-App Messaging | Android, Apple | [abtest-inappmessaging](./abtest-inappmessaging.md) |

| Limit | Value |
| --- | --- |
| Experiments | 300 in total, shared with Remote Config rollouts |
| Running experiments and rollouts | 24 |
| Variants | 8, including the baseline |
| Parameters per variant | 25 |
| Size of an experiment | About 200 KiB |
| Duration | 90 days from publishing, also at 0% exposure |

| Result | Meaning |
| --- | --- |
| Observed data | Totals, rate, and lift from Analytics |
| 95% CI | Interval for the difference in means; no significant difference if it contains 0 |
| p-value | Probability of a difference this large by chance if there is no effect; below 0.05 is significant |
| Leader | Variant with a significant difference on the goal metric; the lowest p-value wins |

## Notes

- The official query has the placeholder `YYYMMDD`. Table suffixes have eight digits, for example `20260202`. See [BigQuery](./bigquery.md).
- All apps of the project need an Analytics stream; otherwise the console reports "Project not linked to Google Analytics". Linking another property hides existing experiments until the old one is linked again.
- Assignment uses the variant weights and a hash of the experiment ID and the Firebase installation ID. A new installation ID means a new assignment.
- The concepts page says that enrolled users keep their variant values even if they no longer meet the targeting. The FAQ for Remote Config experiments says that they stay in the measurement but stop receiving the values. Do not rely on either after editing the targeting.
- Analytics audiences need 24 to 48 hours to fill. Use user properties, country, language, or version for time-critical targeting.
- The leader depends only on the goal metric. Check the secondary metrics before rolling out. Run a Remote Config experiment for at least two weeks.
- P-values are one-tailed: t-test with unequal variances for continuous metrics, z-test of proportions for conversions.
- Results are refreshed once a day.
- Source: https://firebase.google.com/docs/ab-testing/ab-concepts (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/ab-testing (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/ab-testing/faq-and-troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Remote Config experiments](./abtest-config.md)
- [BigQuery](./bigquery.md)
