---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_greenlight.html
---

# AWS Greenlight IAM actions, resources and condition keys (`greenlight`)

## Signature / Usage

Use `greenlight:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `greenlight` from the Service Authorization Reference.

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `greenlight:AnalyzePolicies` | Grants permission to analyze a policy set for redundant policies, actions that can never be called, and actions that are unrestricted | Read | not listed | not listed |
| `greenlight:CheckAction` | Grants permission to check whether a call, or a class of calls, is always or sometimes permitted or denied by a policy set | Read | not listed | not listed |
| `greenlight:SimulatePolicies` | Grants permission to simulate a set of policies against a sequence of agent tool calls | Write | not listed | `greenlight:SimulationEventSourceBucket`, `greenlight:SimulationResultsBucket` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `greenlight:SimulationEventSourceBucket` | Filters access by the name of the Amazon S3 bucket that SimulatePolicies reads its events from, when the events are an S3 object | String |
| `greenlight:SimulationResultsBucket` | Filters access by the name of the Amazon S3 bucket that SimulatePolicies writes its results to | String |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_greenlight.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- No policy example: none of the searched AWS documentation pages (10 page(s) of the service's own guide, Markdown twins retrieved 2026-12-23, and 655 pages of the IAM User Guide, Markdown twins retrieved 2026-12-01) contains a JSON policy example whose `Action` or `NotAction` names `greenlight:`.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
