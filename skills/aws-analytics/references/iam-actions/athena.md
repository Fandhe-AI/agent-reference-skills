---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_athena.html
---

# Amazon Athena IAM actions, resources and condition keys (`athena`)

## Signature / Usage

Use `athena:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `athena` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/access_forward_access_sessions.html (lines 41-78 of its Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_forward_access_sessions.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the IAM User Guide):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "OnlyAllowMyIPs",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject*",
        "athena:StartQueryExecution",
        "athena:GetQueryResults",
        "athena:GetWorkGroup",
        "athena:StopQueryExecution",
        "athena:GetQueryExecution"
      ],
      "Resource": "*",
      "Condition": {
        "StringEquals": {
          "aws:SourceVPC": [
          "vpc-111bbb22"
          ]
        }
      }
    },
    {
      "Sid": "OnlyAllowFAS",
      "Effect": "Allow",
      "Action": [
        "s3:GetObject*"
      ],
      "Resource": "*",
      "Condition": {
        "ForAnyValue:StringEquals": {
          "aws:CalledVia": "athena.amazonaws.com"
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
| `athena:BatchGetNamedQuery` | Grants permission to get information about one or more named queries | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:BatchGetPreparedStatement` | Grants permission to get information about one or more prepared statements | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:BatchGetQueryExecution` | Grants permission to get information about one or more query executions | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:CancelCapacityReservation` | Grants permission to cancel a capacity reservation | Write | capacity-reservation\* | `aws:ResourceTag/${TagKey}` |
| `athena:CancelQueryExecution` | Grants permission to cancel query execution. Deprecated. Applies only to AWS services and principals that use Athena JDBC driver earlier than 1.1.0. Use StopQueryExecution otherwise | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:CreateCapacityReservation` | Grants permission to create a capacity reservation | Write | capacity-reservation\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `athena:CreateDataCatalog` | Grants permission to create a datacatalog | Write | datacatalog\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `athena:CreateNamedQuery` | Grants permission to create a named query | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:CreateNotebook` | Grants permission to create a notebook | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:CreatePreparedStatement` | Grants permission to create a prepared statement | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:CreatePresignedNotebookUrl` | Grants permission to create a presigned notebook url | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:CreateSystemTableConfiguration` | Grants permission to create a system table configuration | Write | system-table\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `athena:CreateWorkGroup` | Grants permission to create a workgroup | Write | workgroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `athena:DeleteCapacityReservation` | Grants permission to delete a capacity reservation | Write | capacity-reservation\* | `aws:ResourceTag/${TagKey}` |
| `athena:DeleteDataCatalog` | Grants permission to delete a datacatalog | Write | datacatalog\* | `aws:ResourceTag/${TagKey}` |
| `athena:DeleteNamedQuery` | Grants permission to delete a named query specified | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:DeleteNotebook` | Grants permission to delete a notebook | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:DeletePreparedStatement` | Grants permission to delete a prepared statement specified | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:DeleteSystemTableConfiguration` | Grants permission to delete a system table configuration | Write | system-table\* | `aws:ResourceTag/${TagKey}` |
| `athena:DeleteWorkGroup` | Grants permission to delete a workgroup | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:ExportNotebook` | Grants permission to export a notebook | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetCalculationExecution` | Grants permission to get a calculation execution | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetCalculationExecutionCode` | Grants permission to get a calculation execution code | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetCalculationExecutionStatus` | Grants permission to get a calculation execution status | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetCapacityAssignmentConfiguration` | Grants permission to get capacity assignment information for a capacity reservation | Read | capacity-reservation\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetCapacityReservation` | Grants permission to get a capacity reservation | Read | capacity-reservation\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetCatalogs` | Grants permission to enable access to databases and tables. Applies only to AWS services managed policy and principals that use an Athena JDBC driver version 1.1.0 | Read | not listed | not listed |
| `athena:GetDataCatalog` | Grants permission to get a datacatalog | Read | datacatalog\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetDatabase` | Grants permission to get a database for a given datacatalog | Read | datacatalog\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetExecutionEngine` | Grants permission to enable access to the specified database and table. Applies only to AWS services managed policy and principals that use an Athena JDBC driver version 1.1.0 | Read | not listed | not listed |
| `athena:GetExecutionEngines` | Grants permission to enable access to databases and tables. Applies only to AWS services managed policy and principals that use an Athena JDBC driver version 1.1.0 | Read | not listed | not listed |
| `athena:GetNamedQuery` | Grants permission to get information about the specified named query | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetNamespace` | Grants permission to enable access to the specified database and table. Applies only to AWS services managed policy and principals that use an Athena JDBC driver version 1.1.0 | Read | not listed | not listed |
| `athena:GetNamespaces` | Grants permission to enable access to databases and tables. Applies only to AWS services managed policy and principals that use an Athena JDBC driver version 1.1.0 | Read | not listed | not listed |
| `athena:GetNotebookMetadata` | Grants permission to get notebook metadata | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetPreparedStatement` | Grants permission to get information about the specified prepared statement | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetQueryExecution` | Grants permission to get information about the specified query execution | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetQueryExecutions` | Grants permission to get query executions. Deprecated. Applies only to AWS services and principals that use Athena JDBC driver earlier than 1.1.0. Use ListQueryExecutions otherwise | Read | not listed | not listed |
| `athena:GetQueryResultStream` | Grants permission to get the query results stream | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetQueryResults` | Grants permission to get the query results | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetQueryResultsStream` | Grants permission to get the query results stream | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetQueryRuntimeStatistics` | Grants permission to get runtime statistics for the specified query execution | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetResourceDashboard` | Grants permission to get a Live UI/Persistence UI for a session | Read | session, workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetSession` | Grants permission to get a session | Read | session, workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetSessionEndpoint` | Grants permission to get a connection endpoint and authentication token for a given session Id | Write | session, workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetSessionStatus` | Grants permission to get a session status | Read | session, workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetSystemTableConfiguration` | Grants permission to get a system table configuration | Read | system-table\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetTable` | Grants permission to enable access to the specified table. Applies only to AWS services managed policy and principals that use an Athena JDBC driver version 1.1.0 | Read | not listed | not listed |
| `athena:GetTableMetadata` | Grants permission to get a metadata about a table for a given datacatalog | Read | datacatalog\* | `aws:ResourceTag/${TagKey}` |
| `athena:GetTables` | Grants permission to enable access to tables. Applies only to AWS services managed policy and principals that use an Athena JDBC driver version 1.1.0 | Read | not listed | not listed |
| `athena:GetWorkGroup` | Grants permission to get a workgroup | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:ImportNotebook` | Grants permission to import a notebook | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:ListApplicationDPUSizes` | Grants permission to return a list of ApplicationRuntimeIds | List | not listed | not listed |
| `athena:ListCalculationExecutions` | Grants permission to return a list of calculation executions | List | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:ListCapacityReservations` | Grants permission to return a list of capacity reservations for the specified AWS account | List | not listed | not listed |
| `athena:ListDataCatalogs` | Grants permission to return a list of datacatalogs for the specified AWS account | List | not listed | not listed |
| `athena:ListDatabases` | Grants permission to return a list of databases for a given datacatalog | List | datacatalog\* | `aws:ResourceTag/${TagKey}` |
| `athena:ListEngineVersions` | Grants permission to return a list of athena engine versions for the specified AWS account | Read | not listed | not listed |
| `athena:ListExecutors` | Grants permission to return a list of executors | List | not listed | not listed |
| `athena:ListNamedQueries` | Grants permission to return a list of named queries in Amazon Athena for the specified AWS account | List | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:ListNotebookMetadata` | Grants permission to return a list of notebooks for a given workgroup | List | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:ListNotebookSessions` | Grants permission to return a list of sessions for a given notebook | List | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:ListPreparedStatements` | Grants permission to return a list of prepared statements for the specified workgroup | List | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:ListQueryExecutions` | Grants permission to return a list of query executions for the specified AWS account | Read | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:ListSessions` | Grants permission to return a list of sessions for a given workgroup | List | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:ListSystemTableStatuses` | Grants permission to return the statuses of system tables for the specified AWS account | List | not listed | not listed |
| `athena:ListTableMetadata` | Grants permission to return a list of table metadata in a database for a given datacatalog | Read | datacatalog\* | `aws:ResourceTag/${TagKey}` |
| `athena:ListTagsForResource` | Grants permission to return a list of tags for a resource | Read | capacity-reservation\*, datacatalog\*, session\*, system-table\*, workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:ListWorkGroups` | Grants permission to return a list of workgroups for the specified AWS account | List | not listed | not listed |
| `athena:PutCapacityAssignmentConfiguration` | Grants permission to assign capacity from a capacity reservation to queries | Write | capacity-reservation\*, workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:RunQuery` | Grants permission to run a query. Deprecated. Applies only to AWS services and principals that use Athena JDBC driver earlier than 1.1.0. Use StartQueryExecution otherwise | Write | not listed | not listed |
| `athena:StartCalculationExecution` | Grants permission to start a calculation execution | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:StartQueryExecution` | Grants permission to start a query execution using an SQL query provided as a string | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:StartSession` | Grants permission to start a session | Write | session, workgroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `athena:StopCalculationExecution` | Grants permission to stop a calculation execution | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:StopQueryExecution` | Grants permission to stop the specified query execution | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:TagResource` | Grants permission to add a tag to a resource | Tagging, Write | capacity-reservation\*, datacatalog\*, session\*, system-table\*, workgroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `athena:TerminateSession` | Grants permission to terminate a session | Write | session, workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:UntagResource` | Grants permission to remove a tag from a resource | Tagging, Write | capacity-reservation\*, datacatalog\*, session\*, system-table\*, workgroup\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `athena:UpdateCapacityReservation` | Grants permission to update a capacity reservation | Write | capacity-reservation\* | `aws:ResourceTag/${TagKey}` |
| `athena:UpdateDataCatalog` | Grants permission to update a datacatalog | Write | datacatalog\* | `aws:ResourceTag/${TagKey}` |
| `athena:UpdateNamedQuery` | Grants permission to update a named query specified | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:UpdateNotebook` | Grants permission to update a notebook | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:UpdateNotebookMetadata` | Grants permission to update notebook metadata | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:UpdatePreparedStatement` | Grants permission to update a prepared statement | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |
| `athena:UpdateSystemTableConfiguration` | Grants permission to update a system table configuration | Write | system-table\* | `aws:ResourceTag/${TagKey}` |
| `athena:UpdateWorkGroup` | Grants permission to update a workgroup | Write | workgroup\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `capacity-reservation` | `arn:${Partition}:athena:${Region}:${Account}:capacity-reservation/${CapacityReservationName}` | `aws:ResourceTag/${TagKey}` |
| `datacatalog` | `arn:${Partition}:athena:${Region}:${Account}:datacatalog/${DataCatalogName}` | `aws:ResourceTag/${TagKey}` |
| `session` | `arn:${Partition}:athena:${Region}:${Account}:workgroup/${WorkGroupName}/session/${SessionId}` | `aws:ResourceTag/${TagKey}` |
| `system-table` | `arn:${Partition}:athena:${Region}:${Account}:system-table/${TableName}` | `aws:ResourceTag/${TagKey}` |
| `workgroup` | `arn:${Partition}:athena:${Region}:${Account}:workgroup/${WorkGroupName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `BatchGetNamedQuery` | not listed | `athena:BatchGetNamedQuery` |
| `BatchGetPreparedStatement` | not listed | `athena:BatchGetPreparedStatement` |
| `BatchGetQueryExecution` | not listed | `athena:BatchGetQueryExecution` |
| `CancelCapacityReservation` | not listed | `athena:CancelCapacityReservation` |
| `CreateCapacityReservation` | not listed | `athena:CreateCapacityReservation`, `athena:TagResource` |
| `CreateDataCatalog` | not listed | `athena:CreateDataCatalog`, `athena:TagResource` |
| `CreateNamedQuery` | not listed | `athena:CreateNamedQuery` |
| `CreateNotebook` | not listed | `athena:CreateNotebook` |
| `CreatePreparedStatement` | not listed | `athena:CreatePreparedStatement` |
| `CreatePresignedNotebookUrl` | not listed | `athena:CreatePresignedNotebookUrl` |
| `CreateSystemTableConfiguration` | not listed | `athena:CreateSystemTableConfiguration`, `athena:TagResource` |
| `CreateWorkGroup` | not listed | `athena:CreateWorkGroup`, `athena:TagResource`, `iam:PassRole` |
| `DeleteCapacityReservation` | not listed | `athena:DeleteCapacityReservation` |
| `DeleteDataCatalog` | not listed | `athena:DeleteDataCatalog` |
| `DeleteNamedQuery` | not listed | `athena:DeleteNamedQuery` |
| `DeleteNotebook` | not listed | `athena:DeleteNotebook` |
| `DeletePreparedStatement` | not listed | `athena:DeletePreparedStatement` |
| `DeleteSystemTableConfiguration` | not listed | `athena:DeleteSystemTableConfiguration` |
| `DeleteWorkGroup` | not listed | `athena:DeleteWorkGroup` |
| `ExportNotebook` | not listed | `athena:ExportNotebook` |
| `GetCalculationExecution` | not listed | `athena:GetCalculationExecution` |
| `GetCalculationExecutionCode` | not listed | `athena:GetCalculationExecutionCode` |
| `GetCalculationExecutionStatus` | not listed | `athena:GetCalculationExecutionStatus` |
| `GetCapacityAssignmentConfiguration` | not listed | `athena:GetCapacityAssignmentConfiguration` |
| `GetCapacityReservation` | not listed | `athena:GetCapacityReservation` |
| `GetDataCatalog` | not listed | `athena:GetDataCatalog` |
| `GetDatabase` | not listed | `athena:GetDatabase` |
| `GetNamedQuery` | not listed | `athena:GetNamedQuery` |
| `GetNotebookMetadata` | not listed | `athena:GetNotebookMetadata` |
| `GetPreparedStatement` | not listed | `athena:GetPreparedStatement` |
| `GetQueryExecution` | not listed | `athena:GetQueryExecution` |
| `GetQueryResultStream` | not listed | `athena:GetQueryResultStream` |
| `GetQueryResults` | not listed | `athena:GetQueryResults` |
| `GetQueryRuntimeStatistics` | not listed | `athena:GetQueryRuntimeStatistics` |
| `GetResourceDashboard` | not listed | `athena:GetResourceDashboard` |
| `GetSession` | not listed | `athena:GetSession` |
| `GetSessionEndpoint` | not listed | `athena:GetSessionEndpoint` |
| `GetSessionStatus` | not listed | `athena:GetSessionStatus` |
| `GetSystemTableConfiguration` | not listed | `athena:GetSystemTableConfiguration` |
| `GetTableMetadata` | not listed | `athena:GetTableMetadata` |
| `GetWorkGroup` | not listed | `athena:GetWorkGroup` |
| `ImportNotebook` | not listed | `athena:ImportNotebook` |
| `ListApplicationDPUSizes` | not listed | `athena:ListApplicationDPUSizes` |
| `ListCalculationExecutions` | not listed | `athena:ListCalculationExecutions` |
| `ListCapacityReservations` | not listed | `athena:ListCapacityReservations` |
| `ListDataCatalogs` | not listed | `athena:ListDataCatalogs` |
| `ListDatabases` | not listed | `athena:ListDatabases` |
| `ListEngineVersions` | not listed | `athena:ListEngineVersions` |
| `ListExecutors` | not listed | `athena:ListExecutors` |
| `ListNamedQueries` | not listed | `athena:ListNamedQueries` |
| `ListNotebookMetadata` | not listed | `athena:ListNotebookMetadata` |
| `ListNotebookSessions` | not listed | `athena:ListNotebookSessions` |
| `ListPreparedStatements` | not listed | `athena:ListPreparedStatements` |
| `ListQueryExecutions` | not listed | `athena:ListQueryExecutions` |
| `ListSessions` | not listed | `athena:ListSessions` |
| `ListSystemTableStatuses` | not listed | `athena:ListSystemTableStatuses` |
| `ListTableMetadata` | not listed | `athena:ListTableMetadata` |
| `ListTagsForResource` | not listed | `athena:ListTagsForResource` |
| `ListWorkGroups` | not listed | `athena:ListWorkGroups` |
| `PutCapacityAssignmentConfiguration` | not listed | `athena:PutCapacityAssignmentConfiguration` |
| `StartCalculationExecution` | not listed | `athena:StartCalculationExecution` |
| `StartQueryExecution` | not listed | `athena:StartQueryExecution` |
| `StartSession` | not listed | `athena:ListTagsForResource`, `athena:StartSession`, `athena:TagResource`, `iam:PassRole` |
| `StopCalculationExecution` | not listed | `athena:StopCalculationExecution` |
| `StopQueryExecution` | not listed | `athena:StopQueryExecution` |
| `TagResource` | not listed | `athena:TagResource` |
| `TerminateSession` | not listed | `athena:TerminateSession` |
| `UntagResource` | not listed | `athena:UntagResource` |
| `UpdateCapacityReservation` | not listed | `athena:UpdateCapacityReservation` |
| `UpdateDataCatalog` | not listed | `athena:UpdateDataCatalog` |
| `UpdateNamedQuery` | not listed | `athena:UpdateNamedQuery` |
| `UpdateNotebook` | not listed | `athena:UpdateNotebook` |
| `UpdateNotebookMetadata` | not listed | `athena:UpdateNotebookMetadata` |
| `UpdatePreparedStatement` | not listed | `athena:UpdatePreparedStatement` |
| `UpdateSystemTableConfiguration` | not listed | `athena:UpdateSystemTableConfiguration` |
| `UpdateWorkGroup` | not listed | `athena:UpdateWorkGroup`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_athena.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access_forward_access_sessions.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access_forward_access_sessions.md). The policy example in Signature / Usage is copied from this page of the IAM User Guide with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 41-78 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{vpc-111bbb22}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
