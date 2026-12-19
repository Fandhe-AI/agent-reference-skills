---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_osis.html
---

# Amazon OpenSearch Ingestion IAM actions, resources and condition keys (`osis`)

## Signature / Usage

Use `osis:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `osis` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/opensearch-service/latest/developerguide/configure-client.html (lines 39-48 of its Markdown twin https://docs.aws.amazon.com/opensearch-service/latest/developerguide/configure-client.md, retrieved 2026-12-17, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 3 placeholder values in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "osis:Ingest",
      "Resource": "arn:aws:osis:us-east-1:111122223333:pipeline/pipeline-name"
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `osis:CreatePipeline` | Grants permission to create an OpenSearch Ingestion pipeline | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `osis:CreatePipelineEndpoint` | Grants permission to create an OpenSearch Ingestion pipeline endpoint | Write | pipeline\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `osis:DeletePipeline` | Grants permission to delete an OpenSearch Ingestion pipeline | Write | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `osis:DeletePipelineEndpoint` | Grants permission to delete an OpenSearch Ingestion pipeline endpoint in the current account | Write | pipeline-endpoint\* | `aws:ResourceTag/${TagKey}` |
| `osis:DeleteResourcePolicy` | Grants permission to delete a resource policy for an OpenSearch Ingestion resource | Write | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `osis:GetPipeline` | Grants permission to retrieve configuration information for an OpenSearch Ingestion pipeline | Read | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `osis:GetPipelineBlueprint` | Grants permission to get the contents of an OpenSearch Ingestion pipeline blueprint | Read | pipeline-blueprint\* | not listed |
| `osis:GetPipelineChangeProgress` | Grants permission to get granular information about the status of an OpenSearch Ingestion pipeline | Read | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `osis:GetResourcePolicy` | Grants permission to get a resource policy for an OpenSearch Ingestion resource | Read | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `osis:Ingest` | Grants permission to ingest data through an OpenSearch Ingestion pipeline | Write | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `osis:ListPipelineBlueprints` | Grants permission to list the names of available blueprints for an OpenSearch Ingestion pipeline configuration | List | not listed | not listed |
| `osis:ListPipelineEndpointConnections` | Grants permission to list OpenSearch Ingestion pipeline endpoint connections to pipelines in the current account | List | not listed | not listed |
| `osis:ListPipelineEndpoints` | Grants permission to list OpenSearch Ingestion pipeline endpoints in the current account | List | not listed | not listed |
| `osis:ListPipelines` | Grants permission to list basic configuration for each OpenSearch Ingestion pipeline in the current account and Region | List | not listed | not listed |
| `osis:ListTagsForResource` | Grants permission to list all resource tags associated with an OpenSearch Ingestion pipeline | Read | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `osis:PutResourcePolicy` | Grants permission to put a resource policy for an OpenSearch Ingestion resource | Write | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `osis:RevokePipelineEndpointConnections` | Grants permission to revoke an OpenSearch Ingestion pipeline endpoint connection from a pipeline in the current account | Write | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `osis:StartPipeline` | Grants permission to start an OpenSearch Ingestion pipeline | Write | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `osis:StopPipeline` | Grants permission to stop an OpenSearch Ingestion pipeline | Write | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `osis:TagResource` | Grants permission to attach resource tags to an OpenSearch Ingestion pipeline | Tagging, Write | pipeline\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `osis:UntagResource` | Grants permission to remove resource tags from an OpenSearch Ingestion Service pipeline | Tagging, Write | pipeline\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `osis:UpdatePipeline` | Grants permission to modify the configuration of an OpenSearch Ingestion pipeline | Write | pipeline\* | `aws:ResourceTag/${TagKey}` |
| `osis:ValidatePipeline` | Grants permission to validate the configuration of an OpenSearch Ingestion pipeline | Read | not listed | not listed |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `pipeline` | `arn:${Partition}:osis:${Region}:${Account}:pipeline/${PipelineName}` | `aws:ResourceTag/${TagKey}` |
| `pipeline-blueprint` | `arn:${Partition}:osis:${Region}:${Account}:blueprint/${BlueprintName}` | not listed |
| `pipeline-endpoint` | `arn:${Partition}:osis:${Region}:${Account}:endpoint/${EndpointId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tags that are passed in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags associated with the resource | String |
| `aws:TagKeys` | Filters access by the tag keys that are passed in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreatePipeline` | not listed | `osis:CreatePipeline`, `osis:TagResource`, `iam:PassRole` |
| `CreatePipelineEndpoint` | not listed | `osis:CreatePipelineEndpoint` |
| `DeletePipeline` | not listed | `osis:DeletePipeline` |
| `DeletePipelineEndpoint` | not listed | `osis:DeletePipelineEndpoint` |
| `DeleteResourcePolicy` | not listed | `osis:DeleteResourcePolicy` |
| `GetPipeline` | not listed | `osis:GetPipeline` |
| `GetPipelineBlueprint` | not listed | `osis:GetPipelineBlueprint` |
| `GetPipelineChangeProgress` | not listed | `osis:GetPipelineChangeProgress` |
| `GetResourcePolicy` | not listed | `osis:GetResourcePolicy` |
| `ListPipelineBlueprints` | not listed | `osis:ListPipelineBlueprints` |
| `ListPipelineEndpointConnections` | not listed | `osis:ListPipelineEndpointConnections` |
| `ListPipelineEndpoints` | not listed | `osis:ListPipelineEndpoints` |
| `ListPipelines` | not listed | `osis:ListPipelines` |
| `ListTagsForResource` | not listed | `osis:ListTagsForResource` |
| `PutResourcePolicy` | not listed | `osis:PutResourcePolicy` |
| `RevokePipelineEndpointConnections` | not listed | `osis:RevokePipelineEndpointConnections` |
| `StartPipeline` | not listed | `osis:StartPipeline` |
| `StopPipeline` | not listed | `osis:StopPipeline` |
| `TagResource` | not listed | `osis:TagResource` |
| `UntagResource` | not listed | `osis:UntagResource` |
| `UpdatePipeline` | not listed | `osis:UpdatePipeline`, `iam:PassRole` |
| `ValidatePipeline` | not listed | `osis:ValidatePipeline` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_osis.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/opensearch-service/latest/developerguide/configure-client.html (retrieved 2026-12-17 as the Markdown twin https://docs.aws.amazon.com/opensearch-service/latest/developerguide/configure-client.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 39-48 the Markdown twin wraps 3 placeholder values of the policy example in double curly braces (for example `{{us-east-1}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
