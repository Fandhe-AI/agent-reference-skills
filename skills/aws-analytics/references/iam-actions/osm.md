---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearchmemory.html
---

# Amazon OpenSearch Memory IAM actions, resources and condition keys (`osm`)

## Signature / Usage

Use `osm:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `osm` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/opensearch-service/latest/developerguide/security-iam-memory.html (lines 216-228 of its Markdown twin https://docs.aws.amazon.com/opensearch-service/latest/developerguide/security-iam-memory.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "osm:CreateEvent", "osm:GetEvent", "osm:BatchGetEvent", "osm:ListEvents", "osm:SearchEvents",
                "osm:CreateMemory", "osm:GetMemory", "osm:ListMemories", "osm:SearchMemories"
            ],
            "Resource": "arn:aws:osm:us-east-1:111122223333:space/sp-02864597b164"
        }
    ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `osm:BatchGetEvent` | Grants permission to retrieve multiple events from a session in an OpenSearch Memory space | Read | space\* | `aws:ResourceTag/${TagKey}`, `osm:actorId`, `osm:sessionId` |
| `osm:CreateEvent` | Grants permission to submit an event to a session within an OpenSearch Memory space | Write | space\* | `aws:ResourceTag/${TagKey}`, `osm:actorId`, `osm:sessionId` |
| `osm:CreateMemory` | Grants permission to submit a pre-formed memory into an OpenSearch Memory space | Write | space\* | `aws:ResourceTag/${TagKey}`, `osm:actorId`, `osm:strategyName` |
| `osm:CreateSpace` | Grants permission to create an OpenSearch Memory space | Write | space\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `osm:DeleteEvent` | Grants permission to delete an event from a session within an OpenSearch Memory space | Write | space\* | `aws:ResourceTag/${TagKey}`, `osm:actorId`, `osm:sessionId` |
| `osm:DeleteMemory` | Grants permission to delete a single memory from an OpenSearch Memory space | Write | space\* | `aws:ResourceTag/${TagKey}`, `osm:actorId`, `osm:strategyName` |
| `osm:DeleteSpace` | Grants permission to delete an OpenSearch Memory space | Write | space\* | `aws:ResourceTag/${TagKey}` |
| `osm:GetEvent` | Grants permission to retrieve a single event from an OpenSearch Memory space | Read | space\* | `aws:ResourceTag/${TagKey}`, `osm:actorId`, `osm:sessionId` |
| `osm:GetMemory` | Grants permission to retrieve a single memory from an OpenSearch Memory space | Read | space\* | `aws:ResourceTag/${TagKey}`, `osm:actorId`, `osm:strategyName` |
| `osm:GetSpace` | Grants permission to retrieve metadata about an OpenSearch Memory space | Read | space\* | `aws:ResourceTag/${TagKey}` |
| `osm:ListEvents` | Grants permission to list event metadata for a session within an OpenSearch Memory space | List | space\* | `aws:ResourceTag/${TagKey}`, `osm:actorId`, `osm:sessionId` |
| `osm:ListMemories` | Grants permission to enumerate the memories in an OpenSearch Memory space | List | space\* | `aws:ResourceTag/${TagKey}`, `osm:actorId`, `osm:strategyName` |
| `osm:ListSpaces` | Grants permission to list the OpenSearch Memory spaces in the account | List | space\* | `aws:ResourceTag/${TagKey}` |
| `osm:ListTagsForResource` | Grants permission to list the tags on an OpenSearch Memory space | Read | space\* | `aws:ResourceTag/${TagKey}` |
| `osm:SearchEvents` | Grants permission to run a relevance search over the raw event index of an OpenSearch Memory space | Read | space\* | `aws:ResourceTag/${TagKey}`, `osm:actorId`, `osm:sessionId` |
| `osm:SearchMemories` | Grants permission to run a relevance search over the memory indexes of an OpenSearch Memory space | Read | space\* | `aws:ResourceTag/${TagKey}`, `osm:actorId`, `osm:strategyName` |
| `osm:TagResource` | Grants permission to add or overwrite tags on an OpenSearch Memory space | Tagging, Write | space\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `osm:UntagResource` | Grants permission to remove tags from an OpenSearch Memory space | Tagging, Write | space\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `osm:UpdateMemory` | Grants permission to update a single memory in an OpenSearch Memory space | Write | space\* | `aws:ResourceTag/${TagKey}`, `osm:actorId`, `osm:strategyName` |
| `osm:UpdateSpace` | Grants permission to update the configuration of an OpenSearch Memory space | Write | space\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `space` | `arn:${Partition}:osm:${Region}:${Account}:space/${SpaceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |
| `osm:actorId` | Filters access by the actor IDs specified in the request | ArrayOfString |
| `osm:sessionId` | Filters access by the session IDs specified in the request | ArrayOfString |
| `osm:strategyName` | Filters access by the memory strategy names specified in the request | ArrayOfString |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_opensearchmemory.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/opensearch-service/latest/developerguide/security-iam-memory.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/opensearch-service/latest/developerguide/security-iam-memory.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 0 entries for this prefix (the rows of "API operations and the actions they authorize"). For 20 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
