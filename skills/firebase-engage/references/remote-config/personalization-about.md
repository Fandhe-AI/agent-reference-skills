---
source: https://firebase.google.com/docs/remote-config/personalization/about
---

# About Remote Config personalization

How the contextual multi-armed bandit algorithm assigns values, how to read results, and what deletes a personalization.

## Signature / Usage

Inspect the assigned values in BigQuery. Snippet taken from https://firebase.google.com/docs/remote-config/personalization/bigquery

```sql
# Select all personalization_assignment events
SELECT *
FROM `PROJECT_ID.analytics_ANALYTICS_PROPERTY_ID.events_DATE_SHARD`
WHERE event_name = 'personalization_assignment'
LIMIT 10
```

## Options / Props

| Term | Meaning |
| --- | --- |
| Alternative values (arms, variants) | Values that the algorithm can choose |
| Objective | Number, or total parameter value, of an Analytics event |
| Stickiness window | 24 hours, during which a user keeps one alternative |
| Baseline group | About 20% of the size of the personalized group. Each user keeps one value permanently; results are scaled for comparison |
| Total lift | Percentage difference in performance compared with the baseline |
| Additional metrics | Up to two, tracked for context; they do not influence the algorithm |

| Action | Effect on personalizations |
| --- | --- |
| Delete in the console, or remove from the template with the API | Deleted, cannot be restored |
| Roll back to a template without them | Deleted |
| Import a template without them | Deleted |

## Notes

- Let a personalization run for about 14 days or longer, ideally without an end, so that each alternative is explored several times and the model adapts.
- No positive result after 14 days usually means that the alternatives are too similar. End the personalization and choose any alternative.
- Several personalizations can run; each learns independently.
- After a rollback, a reference to the deleted personalization can remain. Remove it by editing the parameter in the console.
- Results: Remote Config, Personalizations page. The list can be searched by name or objective and sorted by name, start time, or total lift.
- Source: https://firebase.google.com/docs/remote-config/personalization/about (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Personalization](./personalization.md)
- [Get started](./personalization-get-started.md)
- [Templates and versioning](./templates.md)
