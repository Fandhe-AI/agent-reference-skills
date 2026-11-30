---
source: https://docs.cloud.google.com/architecture/framework/reliability/conduct-postmortems
---

# Conduct thorough postmortems

This principle in the reliability pillar provides recommendations to help you conduct effective postmortems after failures and incidents. It is relevant to the learning focus area of reliability.

## Signature / Usage

### Principle overview

- A postmortem is "a written record of an incident, its impact, the actions taken to mitigate or resolve the incident, the root causes, and the follow-up actions to prevent the incident from recurring". Its goal is to learn from mistakes and not assign blame.
- Workflow steps: Create postmortem; Capture the facts; Identify and analyze the root causes; Plan for the future; Execute the plan.
- Conduct postmortems after major events and non-major events like these:
  - User-visible downtimes or degradations beyond a certain threshold.
  - Data losses of any kind.
  - Interventions from on-call engineers, such as a release rollback or rerouting of traffic.
  - Resolution times above a defined threshold.
  - Monitoring failures, which usually imply manual incident discovery.
- Define postmortem criteria before an incident occurs so everyone knows when a postmortem is necessary.

### Conduct blameless postmortems

- Focus on processes, tools, and technologies; don't place blame on individuals or teams. The purpose is to improve technology and the future, not to find who is guilty. Everyone makes mistakes: analyze them and learn.
- Example from the source of blame-assigning feedback: "We need to rewrite the entire complicated backend system! It's been breaking weekly for the last three quarters and I'm sure we're all tired of fixing things piecemeal. Seriously, if I get paged one more time I'll rewrite it myself..."
- Blameless version: "An action item to rewrite the entire backend system might actually prevent these pages from continuing to happen. The maintenance manual for this version is quite long and really difficult to be fully trained up on. I'm sure our future on-call engineers will thank us!"

### Make the postmortem report readable by all the intended audiences

- For each piece of information, assess whether it is important and necessary to help the audience understand what happened. Move supplementary data and explanations to an appendix; reviewers who need more can request it.

### Avoid complex or over-engineered solutions

- Before exploring solutions, evaluate the importance of the problem and the likelihood of recurrence. Adding complexity to solve problems unlikely to recur can lead to increased instability.

### Share the postmortem as widely as possible

- Publish the outcome to a wide audience and get management support so issues don't remain unresolved. The value of a postmortem is proportional to the learning that occurs afterwards; the more people learn, the lower the likelihood of similar failures recurring.

## Notes

- Source: https://docs.cloud.google.com/architecture/framework/reliability/conduct-postmortems (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [reliability.md](./reliability.md)
- [perform-testing-for-recovery-from-failures.md](./perform-testing-for-recovery-from-failures.md)
