---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codedeploy-commands-secure.html
---

# AWS CodeDeploy secure host commands service IAM actions, resources and condition keys (`codedeploy-commands-secure`)

## Signature / Usage

Use `codedeploy-commands-secure:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `codedeploy-commands-secure` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/codedeploy/latest/userguide/vpc-endpoints.html (lines 82-95 of its Markdown twin https://docs.aws.amazon.com/codedeploy/latest/userguide/vpc-endpoints.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Statement": [
    {
      "Action": [
        "codedeploy-commands-secure:GetDeploymentSpecification",
        "codedeploy-commands-secure:PollHostCommand",
        "codedeploy-commands-secure:PutHostCommandAcknowledgement",
        "codedeploy-commands-secure:PutHostCommandComplete"
      ],
      "Effect": "Allow",
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `codedeploy-commands-secure:GetDeploymentSpecification` | Grants permission to get deployment specification | Read | not listed | not listed |
| `codedeploy-commands-secure:PollHostCommand` | Grants permission to request host agent commands | Read | not listed | not listed |
| `codedeploy-commands-secure:PutHostCommandAcknowledgement` | Grants permission to mark host agent commands acknowledged | Write | not listed | not listed |
| `codedeploy-commands-secure:PutHostCommandComplete` | Grants permission to mark host agent commands completed | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_codedeploy-commands-secure.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/codedeploy/latest/userguide/vpc-endpoints.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/codedeploy/latest/userguide/vpc-endpoints.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
