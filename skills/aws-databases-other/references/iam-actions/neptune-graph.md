---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_neptune-graph.html
---

# Amazon Neptune Analytics IAM actions, resources and condition keys (`neptune-graph`)

## Signature / Usage

Use `neptune-graph:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `neptune-graph` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/neptune-analytics/latest/userguide/security-iam-awsmanpol-graph-read-only.html (lines 22-79 of its Markdown twin https://docs.aws.amazon.com/neptune-analytics/latest/userguide/security-iam-awsmanpol-graph-read-only.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "AllowReadOnlyPermissionsForNeptuneGraph",
      "Effect": "Allow",
      "Action": [
        "neptune-graph:Get*",
        "neptune-graph:List*",
        "neptune-graph:Read*"
      ],
      "Resource": "*"
    },
    {
      "Sid": "AllowReadOnlyPermissionsForEC2",
      "Effect": "Allow",
      "Action": [
        "ec2:DescribeVpcEndpoints",
        "ec2:DescribeVpcAttribute",
        "ec2:DescribeSecurityGroups",
        "ec2:DescribeSubnets",
        "ec2:DescribeVpcs",
        "ec2:DescribeAvailabilityZones"
      ],
      "Resource": "*"
    },
    {
      "Sid": "AllowReadOnlyPermissionsForKMS",
      "Effect": "Allow",
      "Action": [
        "kms:ListKeys",
        "kms:ListAliases"
      ],
      "Resource": "*"
    },
    {
      "Sid": "AllowReadOnlyPermissionsForCloudwatch",
      "Effect": "Allow",
      "Action": [
        "cloudwatch:GetMetricData",
        "cloudwatch:ListMetrics",
        "cloudwatch:GetMetricStatistics"
      ],
      "Resource": "*"
    },
    {
      "Sid": "AllowReadOnlyPermissionsForLogs",
      "Effect": "Allow",
      "Action": [
        "logs:DescribeLogStreams",
        "logs:GetLogEvents"
      ],
      "Resource": [
        "arn:aws:logs:*:*:log-group:/aws/neptune/*:log-stream:*"
      ]
    }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `neptune-graph:CancelExportTask` | Grants permission to cancel an ongoing export task | Write | export-task\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:CancelImportTask` | Grants permission to cancel an ongoing import task | Write | import-task\* | not listed |
| `neptune-graph:CancelQuery` | Grants permission to cancel a query | Write | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:CreateGraph` | Grants permission to create a new graph | Write | graph\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `neptune-graph:PublicConnectivity` |
| `neptune-graph:CreateGraphSnapshot` | Grants permission to create a new snapshot from an existing graph | Write | graph\*, graph-snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `neptune-graph:CreateGraphUsingImportTask` | Grants permission to create a new graph while importing data into the new graph | Write | graph\*, import-task\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `neptune-graph:PublicConnectivity` |
| `neptune-graph:CreatePrivateGraphEndpoint` | Grants permission to create a new private graph endpoint to access the graph from within a vpc | Write | graph\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `neptune-graph:DeleteDataViaQuery` | Grants permission to delete data via query APIs on the graph | Write | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:DeleteGraph` | Grants permission to delete a graph | Write | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:DeleteGraphSnapshot` | Grants permission to delete a snapshot | Write | graph-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:DeletePrivateGraphEndpoint` | Grants permission to delete a private graph endpoint of a graph | Write | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:GetEngineStatus` | Grants permission to get the engine status of the graph | Read | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:GetExportTask` | Grants permission to get details about an export task | Read | export-task\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:GetGraph` | Grants permission to get details about a graph | Read | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:GetGraphSnapshot` | Grants permission to get details about a snapshot | Read | graph-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:GetGraphSummary` | Grants permission to get the summary for the data in the graph | Read | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:GetImportTask` | Grants permission to get details about an import task | Read | import-task\* | not listed |
| `neptune-graph:GetPrivateGraphEndpoint` | Grants permission to get details about a private graph endpoint of a graph | Read | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:GetQueryStatus` | Grants permission to check the status of a given query | Read | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:GetStatisticsStatus` | Grants permission to get the statistics for the data in the graph | Read | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:ListExportTasks` | Grants permission to list the export tasks in your account | Read | export-task\* | not listed |
| `neptune-graph:ListGraphSnapshots` | Grants permission to list the snapshots in your account | Read | graph-snapshot\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:ListGraphs` | Grants permission to list the graphs in your account | Read | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:ListImportTasks` | Grants permission to list the import tasks in your account | Read | import-task\* | not listed |
| `neptune-graph:ListPrivateGraphEndpoints` | Grants permission to list the private graph endpoints for a given graph | Read | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:ListQueries` | Grants permission to check the status of all active queries | Read | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:ListTagsForResource` | Grants permission to lists tag for a Neptune Analytics resource | Read | graph, graph-snapshot | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:ReadDataViaQuery` | Grants permission to read data via query APIs on the graph | Read | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:ResetGraph` | Grants permission to reset a graph which deletes all data within the graph | Write | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:RestoreGraphFromSnapshot` | Grants permission to create a new graph from an existing snapshot | Write | graph\*, graph-snapshot\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys`, `neptune-graph:PublicConnectivity` |
| `neptune-graph:StartExportTask` | Grants permission to export data from an existing graph | Write | export-task\*, graph\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `neptune-graph:StartGraph` | Grants permission to start a graph | Write | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:StartImportTask` | Grants permission to import data into an existing graph | Write | graph\*, import-task\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:StopGraph` | Grants permission to stop a graph | Write | graph\* | `aws:ResourceTag/${TagKey}` |
| `neptune-graph:TagResource` | Grants permission to tag a Neptune Analytics resource | Tagging, Write | graph, graph-snapshot | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `neptune-graph:UntagResource` | Grants permission to untag a Neptune Analytics resource | Tagging, Write | graph, graph-snapshot | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `neptune-graph:UpdateGraph` | Grants permission to modify a graph | Write | graph\* | `aws:ResourceTag/${TagKey}`, `neptune-graph:PublicConnectivity` |
| `neptune-graph:WriteDataViaQuery` | Grants permission to write data via query APIs on the graph | Write | graph\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `export-task` | `arn:${Partition}:neptune-graph:${Region}:${Account}:export-task/${ResourceId}` | not listed |
| `graph` | `arn:${Partition}:neptune-graph:${Region}:${Account}:graph/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `graph-snapshot` | `arn:${Partition}:neptune-graph:${Region}:${Account}:graph-snapshot/${ResourceId}` | `aws:ResourceTag/${TagKey}` |
| `import-task` | `arn:${Partition}:neptune-graph:${Region}:${Account}:import-task/${ResourceId}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:TagKeys` | Filters access by the tag keys in a request | ArrayOfString |
| `neptune-graph:PublicConnectivity` | Filters access by the value of the public connectivity parameter provided in the request or its default value, if unspecified. All access to graphs is IAM authenticated | Bool |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CancelExportTask` | not listed | `neptune-graph:CancelExportTask` |
| `CancelImportTask` | not listed | `neptune-graph:CancelImportTask` |
| `CreateGraph` | not listed | `neptune-graph:CreateGraph`, `neptune-graph:TagResource` |
| `CreateGraphSnapshot` | not listed | `neptune-graph:CreateGraphSnapshot`, `neptune-graph:TagResource` |
| `CreateGraphUsingImportTask` | not listed | `neptune-graph:CreateGraphUsingImportTask`, `neptune-graph:TagResource`, `iam:PassRole` |
| `CreatePrivateGraphEndpoint` | not listed | `neptune-graph:CreatePrivateGraphEndpoint` |
| `DeleteGraph` | not listed | `neptune-graph:DeleteGraph` |
| `DeleteGraphSnapshot` | not listed | `neptune-graph:DeleteGraphSnapshot` |
| `DeletePrivateGraphEndpoint` | not listed | `neptune-graph:DeletePrivateGraphEndpoint` |
| `GetExportTask` | not listed | `neptune-graph:GetExportTask` |
| `GetGraph` | not listed | `neptune-graph:GetGraph` |
| `GetGraphSnapshot` | not listed | `neptune-graph:GetGraphSnapshot` |
| `GetImportTask` | not listed | `neptune-graph:GetImportTask` |
| `GetPrivateGraphEndpoint` | not listed | `neptune-graph:GetPrivateGraphEndpoint` |
| `ListExportTasks` | not listed | `neptune-graph:ListExportTasks` |
| `ListGraphSnapshots` | not listed | `neptune-graph:ListGraphSnapshots` |
| `ListGraphs` | not listed | `neptune-graph:ListGraphs` |
| `ListImportTasks` | not listed | `neptune-graph:ListImportTasks` |
| `ListPrivateGraphEndpoints` | not listed | `neptune-graph:ListPrivateGraphEndpoints` |
| `ListTagsForResource` | not listed | `neptune-graph:ListTagsForResource` |
| `ResetGraph` | not listed | `neptune-graph:ResetGraph` |
| `RestoreGraphFromSnapshot` | not listed | `neptune-graph:RestoreGraphFromSnapshot`, `neptune-graph:TagResource` |
| `StartExportTask` | not listed | `neptune-graph:StartExportTask`, `neptune-graph:TagResource`, `iam:PassRole` |
| `StartGraph` | not listed | `neptune-graph:StartGraph` |
| `StartImportTask` | not listed | `neptune-graph:StartImportTask`, `iam:PassRole` |
| `StopGraph` | not listed | `neptune-graph:StopGraph` |
| `TagResource` | not listed | `neptune-graph:TagResource` |
| `UntagResource` | not listed | `neptune-graph:UntagResource` |
| `UpdateGraph` | not listed | `neptune-graph:UpdateGraph` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_neptune-graph.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/neptune-analytics/latest/userguide/security-iam-awsmanpol-graph-read-only.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/neptune-analytics/latest/userguide/security-iam-awsmanpol-graph-read-only.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.
- API operations without an entry: the "API operations defined by" section of the reference has 29 entries for this prefix (the rows of "API operations and the actions they authorize"). For 3 further operations of the service API, the actions table links a same-named action to the operation's API Reference page; the section has no entry for them, so they have no row here. The API reference pages generated from the service models show those actions on the operation's `IAM actions` line.

## Related

- [README](README.md)
