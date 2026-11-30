---
source: https://docs.cloud.google.com/architecture/framework/reliability/define-reliability-based-on-user-experience-goals
---

# Define reliability based on user-experience goals

This principle in the reliability pillar helps you assess your users' experience, and then map the findings to reliability goals and metrics. It is relevant to the scoping focus area of reliability.

## Signature / Usage

### Principle overview

- Observability tools provide large amounts of data, but not all of it directly relates to impacts on users. High CPU usage, slow server operations, or crashed tasks are not an outage if they don't affect the user experience.
- Distinguish between internal system behavior and user-facing problems. Focus on metrics like the success ratio of user requests. Don't rely solely on server-centric metrics, like CPU usage, which can lead to misleading conclusions about reliability.
- "True reliability means that users can consistently and effectively use your application or service."

### Measure user experience

- Prioritize metrics that reflect users' actual experience: query success ratio, application latency, and error rates.
- Ideally, collect this data directly from the user's device or browser.
- If direct collection isn't feasible, shift the measurement point progressively further away from the user in the system (for example, the load balancer or frontend service). This helps identify and address issues before they significantly impact users.

### Analyze user journeys

- Use tracing tools like Cloud Trace to follow a user's journey through the application and find bottlenecks and latency issues that might degrade the user experience.
- Trace captures detailed performance data for each hop in the service architecture, which helps identify and address performance issues more efficiently.

## Notes

- Cloud Trace is covered in depth by the `gcp-observability` skill.
- Source: https://docs.cloud.google.com/architecture/framework/reliability/define-reliability-based-on-user-experience-goals (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Cloud Trace overview: https://docs.cloud.google.com/trace/docs/overview

## Related

- [reliability.md](./reliability.md)
- [set-targets.md](./set-targets.md)
- [observability.md](./observability.md)
