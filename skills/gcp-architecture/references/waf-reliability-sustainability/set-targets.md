---
source: https://docs.cloud.google.com/architecture/framework/reliability/set-targets
---

# Set realistic targets for reliability

This principle in the reliability pillar helps you define reliability goals that are technically feasible for your workloads in Google Cloud. It is relevant to the scoping focus area of reliability.

## Signature / Usage

### Principle overview

- Design systems to be "just reliable enough for user happiness". A goal of 100% reliability is often not the most effective strategy: higher reliability might significantly raise cost, both in financial investment and in potential limits on innovation.
- If users are already happy with the current service level, further efforts to increase happiness might yield a low return on investment; resources can be better spent elsewhere.
- Determine the level of reliability at which users are happy, and the point where the cost of incremental improvements begins to outweigh the benefits. With this level of *sufficient reliability*, allocate resources strategically and focus on features and improvements that deliver greater value.

### Accept some failure and prioritize components

- Aim for high availability such as 99.99% uptime, but don't set a target of 100% uptime. Acknowledge that some failures are inevitable.
- The gap between 100% uptime and a 99.99% target is the allowance for failure, often called the *error budget*. The error budget can help you take risks and innovate, which is fundamental to staying competitive.
- Prioritize the reliability of the most critical components. Less critical components can have a higher tolerance for failure.

### Balance reliability and cost

- Conduct thorough cost-benefit analyses to determine the optimal reliability level.
- Consider system requirements, the consequences of failures, and the organization's risk tolerance for the specific application.
- Consider disaster recovery metrics such as the recovery time objective (RTO) and recovery point objective (RPO). Decide what level of reliability is acceptable within the budget and other constraints.
- Look for ways to improve efficiency and reduce costs without compromising essential reliability features.

## Notes

- The source links DR planning basics: https://docs.cloud.google.com/architecture/dr-scenarios-planning-guide#basics_of_dr_planning
- Source: https://docs.cloud.google.com/architecture/framework/reliability/set-targets (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [reliability.md](./reliability.md)
- [define-reliability-based-on-user-experience-goals.md](./define-reliability-based-on-user-experience-goals.md)
- [build-highly-available-systems.md](./build-highly-available-systems.md)
