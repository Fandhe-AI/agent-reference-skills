---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker-data-science-assistant.html
---

# Amazon SageMaker data science assistant IAM actions, resources and condition keys (`sagemaker-data-science-assistant`)

## Signature / Usage

Use `sagemaker-data-science-assistant:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `sagemaker-data-science-assistant` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/sagemaker/latest/dg/security-iam-awsmanpol-canvas.html (lines 1390-1421 of its Markdown twin https://docs.aws.amazon.com/sagemaker/latest/dg/security-iam-awsmanpol-canvas.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "SageMakerDataScienceAssistantAccess",
            "Effect": "Allow",
            "Action": [
                "sagemaker-data-science-assistant:SendConversation"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "aws:ResourceAccount": "${aws:PrincipalAccount}"
                }
            }
        },
        {
            "Sid": "AmazonQDeveloperAccess",
            "Effect": "Allow",
            "Action": [
                "q:SendMessage",
                "q:StartConversation"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "aws:ResourceAccount": "${aws:PrincipalAccount}"
                }
            }
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `sagemaker-data-science-assistant:SendConversation` | Grants permission to start a conversation with SageMaker data science assistant | Write | not listed | not listed |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_sagemaker-data-science-assistant.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/sagemaker/latest/dg/security-iam-awsmanpol-canvas.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/sagemaker/latest/dg/security-iam-awsmanpol-canvas.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
