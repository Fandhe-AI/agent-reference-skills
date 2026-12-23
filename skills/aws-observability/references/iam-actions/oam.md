---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_oam.html
---

# Amazon CloudWatch Observability Access Manager IAM actions, resources and condition keys (`oam`)

## Signature / Usage

Use `oam:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `oam` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account-Setup.html (lines 36-57 of its Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account-Setup.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
  {
      "Version":"2012-10-17",
      "Statement": [
          {
              "Sid": "AllowSinkModification",
              "Effect": "Allow",
              "Action": [
                  "oam:CreateSink",
                  "oam:DeleteSink",
                  "oam:PutSinkPolicy",
                  "oam:TagResource"
              ],
              "Resource": "*"
          },
          {
              "Sid": "AllowReadOnly",
              "Effect": "Allow",
              "Action": ["oam:Get*", "oam:List*"],
              "Resource": "*"
          }
      ]
  }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `oam:CreateLink` | Grants permission to create a link between a monitoring account and a source account for cross-account monitoring | Write | Link\*, Sink\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `oam:ResourceTypes` |
| `oam:CreateSink` | Grants permission to create a sink in an account so that it can be used as a monitoring account for cross-account monitoring | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `oam:DeleteLink` | Grants permission to delete a link between a monitoring account and a source account for cross-account monitoring | Write | Link\* | `aws:ResourceTag/${TagKey}` |
| `oam:DeleteSink` | Grants permission to delete a cross-account monitoring sink in a monitoring account | Write | Sink\* | `aws:ResourceTag/${TagKey}` |
| `oam:GetLink` | Grants permission to retrieve complete information about one cross-account monitoring link | Read | Link\* | `aws:ResourceTag/${TagKey}` |
| `oam:GetSink` | Grants permission to retrieve complete information about one cross-account monitoring sink | Read | Sink\* | `aws:ResourceTag/${TagKey}` |
| `oam:GetSinkPolicy` | Grants permission to retrieve information for the IAM policy for a cross-account monitoring sink | Read | Sink\* | `aws:ResourceTag/${TagKey}` |
| `oam:ListAttachedLinks` | Grants permission to retrieve a list of links that are linked for a cross-account monitoring sink | Read | Sink\* | `aws:ResourceTag/${TagKey}` |
| `oam:ListLinks` | Grants permission to retrieve the ARNs of cross-account monitoring links in this account | Read | not listed | not listed |
| `oam:ListSinks` | Grants permission to retrieve the ARNs of cross-account monitoring sinks in this account | Read | not listed | not listed |
| `oam:ListTagsForResource` | Grants permission to list the tags for a resource | Read | Link, Sink | `aws:ResourceTag/${TagKey}` |
| `oam:PutSinkPolicy` | Grants permission to create or update the IAM policy for a cross-account monitoring sink | Write | Sink\* | `aws:ResourceTag/${TagKey}` |
| `oam:TagResource` | Grants permission to tag a resource | Tagging, Write | Link, Sink | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `oam:UntagResource` | Grants permission to untag a resource | Tagging, Write | Link, Sink | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `oam:UpdateLink` | Grants permission to update an existing link between a monitoring account and a source account | Write | Link\*, Sink\* | `aws:ResourceTag/${TagKey}`, `oam:ResourceTypes` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Link` | `arn:${Partition}:oam:${Region}:${Account}:link/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `Sink` | `arn:${Partition}:oam:${Region}:${Account}:sink/${ResourceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `oam:ResourceTypes` | Filters access by the presence of resource types in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateLink` | not listed | `oam:CreateLink`, `oam:TagResource`, `application-signals:Link`, `applicationinsights:Link`, `cloudwatch:Link`, `internetmonitor:Link`, `logs:Link`, `xray:Link` |
| `CreateSink` | not listed | `oam:CreateSink`, `oam:TagResource` |
| `DeleteLink` | not listed | `oam:DeleteLink` |
| `DeleteSink` | not listed | `oam:DeleteSink` |
| `GetLink` | not listed | `oam:GetLink` |
| `GetSink` | not listed | `oam:GetSink` |
| `GetSinkPolicy` | not listed | `oam:GetSinkPolicy` |
| `ListAttachedLinks` | not listed | `oam:ListAttachedLinks` |
| `ListLinks` | not listed | `oam:ListLinks` |
| `ListSinks` | not listed | `oam:ListSinks` |
| `ListTagsForResource` | not listed | `oam:ListTagsForResource` |
| `PutSinkPolicy` | not listed | `oam:PutSinkPolicy` |
| `TagResource` | not listed | `oam:TagResource` |
| `UntagResource` | not listed | `oam:UntagResource` |
| `UpdateLink` | not listed | `oam:UpdateLink`, `application-signals:Link`, `applicationinsights:Link`, `cloudwatch:Link`, `internetmonitor:Link`, `logs:Link`, `xray:Link` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_oam.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account-Setup.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/AmazonCloudWatch/latest/monitoring/CloudWatch-Unified-Cross-Account-Setup.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
