---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resource-explorer.html
---

# Tag Editor IAM actions, resources and condition keys (`resource-explorer`)

## Signature / Usage

Use `resource-explorer:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `resource-explorer` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/ARG/latest/userguide/security_iam_id-based-policy-examples.html (lines 40-59 of its Markdown twin https://docs.aws.amazon.com/ARG/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
        "resource-groups:*",
        "cloudformation:DescribeStacks",
        "cloudformation:ListStackResources",
        "tag:GetResources",
        "tag:TagResources",
        "tag:UntagResources",
        "tag:getTagKeys",
        "tag:getTagValues",
        "resource-explorer:List*"
      ],
      "Resource": "*"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `resource-explorer:ListResourceTypes` | Grants permission to retrieve the resource types currently supported by Tag Editor | List | not listed | not listed |
| `resource-explorer:ListResources` | Grants permission to retrieve the identifiers of the resources in the AWS account | List | not listed | not listed |
| `resource-explorer:ListTags` | Grants permission to retrieve the tags attached to the specified resource identifiers | Read | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_resource-explorer.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/ARG/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/ARG/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
