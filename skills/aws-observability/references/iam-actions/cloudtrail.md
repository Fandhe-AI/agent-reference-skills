---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudtrail.html
---

# AWS CloudTrail IAM actions, resources and condition keys (`cloudtrail`)

## Signature / Usage

Use `cloudtrail:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `cloudtrail` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_id-based-policy-examples.html (lines 75-88 of its Markdown twin https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim except for the placeholder braces removed as noted below: a policy example from the service's own documentation):

Adapted (not in the official docs): the Markdown twin wraps 1 placeholder value in this policy in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```json
{
  "Version":"2012-10-17",
  "Statement": [
      {
          "Effect": "Deny",
          "Action": [
              "cloudtrail:*"
          ],
          "NotResource": [
              "arn:aws:cloudtrail:us-east-2:123456789012:trail/My-First-Trail"
          ]
      }
  ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `cloudtrail:AddTags` | Grants permission to add one or more tags to a trail, event data store, channel or dashboard, up to a limit of 50 | Tagging, Write | channel, dashboard, eventdatastore, trail | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloudtrail:CancelQuery` | Grants permission to cancel a running query | Write | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:CreateChannel` | Grants permission to create a channel | Write | channel\*, eventdatastore\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloudtrail:CreateDashboard` | Grants permission to create a dashboard | Write | dashboard\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloudtrail:CreateEventDataStore` | Grants permission to create an event data store | Write | eventdatastore\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloudtrail:CreateTrail` | Grants permission to create a trail that specifies the settings for delivery of log data to an Amazon S3 bucket | Write | trail\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloudtrail:DeleteChannel` | Grants permission to delete a channel | Write | channel\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:DeleteDashboard` | Grants permission to delete a dashboard | Write | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:DeleteEventDataStore` | Grants permission to delete an event data store | Write | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:DeleteResourcePolicy` | Grants permission to delete a resource policy from the provided resource | Write | channel, dashboard, eventdatastore | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:DeleteTrail` | Grants permission to delete a trail | Write | trail\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:DeregisterOrganizationDelegatedAdmin` | Grants permission to deregister an AWS Organizations member account as a delegated administrator | Write | not listed | not listed |
| `cloudtrail:DescribeQuery` | Grants permission to list details for the query | Read | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:DescribeTrails` | Grants permission to list settings for the trails associated with the current region for your account | Read | not listed | not listed |
| `cloudtrail:DisableFederation` | Grants permission to disable federation of event data store data by using the AWS Glue Data Catalog | Write | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:EnableFederation` | Grants permission to enable federation of event data store data by using the AWS Glue Data Catalog | Write | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:GenerateQuery` | Grants permission to generate a query for a specified event data store using the CloudTrail Lake query generator | Write | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:GetChannel` | Grants permission to return information about a specific channel | Read | channel\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:GetDashboard` | Grants permission to list settings for the dashboard | Read | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:GetEventConfiguration` | Grants permission to list event configurations that are configured for a trail or an event data store | Read | eventdatastore, trail | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:GetEventDataStore` | Grants permission to list settings for the event data store | Read | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:GetEventDataStoreData` | Grants permission to get data from an event data store by using the AWS Glue Data Catalog | Read | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:GetEventSelectors` | Grants permission to list settings for event selectors configured for a trail | Read | trail\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:GetImport` | Grants permission to return information about a specific import | Read | not listed | not listed |
| `cloudtrail:GetInsightSelectors` | Grants permission to list CloudTrail Insights selectors that are configured for a trail or event data store | Read | eventdatastore, trail | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:GetQueryResults` | Grants permission to fetch results of a complete query | Read | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:GetResourcePolicy` | Grants permission to get the resource policy attached to the provided resource | Read | channel, dashboard, eventdatastore | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:GetTrail` | Grants permission to list settings for the trail | Read | trail\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:GetTrailStatus` | Grants permission to retrieve a JSON-formatted list of information about the specified trail | Read | trail\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:ListChannels` | Grants permission to list the channels in the current account, and their source names | List | not listed | not listed |
| `cloudtrail:ListDashboards` | Grants permission to list dashboards associated with the current region for your account | List | not listed | not listed |
| `cloudtrail:ListEventDataStores` | Grants permission to list event data stores associated with the current region for your account | List | not listed | not listed |
| `cloudtrail:ListImportFailures` | Grants permission to return a list of failures for the specified import | Read | not listed | not listed |
| `cloudtrail:ListImports` | Grants permission to return information on all imports, or a select set of imports by ImportStatus or Destination | List | not listed | not listed |
| `cloudtrail:ListInsightsData` | Grants permission to retrieve data captured by CloudTrail Insights | List | trail\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:ListPublicKeys` | Grants permission to list the public keys whose private keys were used to sign trail digest files within a specified time range | Read | not listed | not listed |
| `cloudtrail:ListQueries` | Grants permission to list queries associated with an event data store | List | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:ListTags` | Grants permission to list the tags for trails, event data stores, channels or dashboards in the current region | Read | channel, dashboard, eventdatastore, trail | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:ListTrails` | Grants permission to list trails associated with the current region for your account | List | not listed | not listed |
| `cloudtrail:LookupEvents` | Grants permission to look up and retrieve metric data for API activity events captured by CloudTrail that create, update, or delete resources in your account | Read | not listed | not listed |
| `cloudtrail:PutEventConfiguration` | Grants permission to create and update event configurations for a trail or an event data store | Write | eventdatastore, trail | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:PutEventSelectors` | Grants permission to create and update event selectors for a trail | Write | trail\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:PutInsightSelectors` | Grants permission to create and update CloudTrail Insights selectors for a trail or event data store | Write | eventdatastore, trail | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:PutResourcePolicy` | Grants permission to attach a resource policy to the provided resource | Write | channel, dashboard, eventdatastore | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:RegisterOrganizationDelegatedAdmin` | Grants permission to register an AWS Organizations member account as a delegated administrator | Write | not listed | not listed |
| `cloudtrail:RemoveTags` | Grants permission to remove tags from a trail, event data store, channel or dashboard | Tagging, Write | channel, dashboard, eventdatastore, trail | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `cloudtrail:RestoreEventDataStore` | Grants permission to restore an event data store | Write | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:SearchSampleQueries` | Grants permission to perform semantic search for CloudTrail Lake sample queries | Read | not listed | not listed |
| `cloudtrail:StartDashboardRefresh` | Grants permission to start a refresh on the specified dashboard | Write | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:StartEventDataStoreIngestion` | Grants permission to start ingestion on an event data store | Write | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:StartImport` | Grants permission to start an import of logged trail events from a source S3 bucket to a destination event data store | Write | not listed | not listed |
| `cloudtrail:StartLogging` | Grants permission to start the recording of AWS API calls and log file delivery for a trail | Write | trail\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:StartQuery` | Grants permission to start a new query on a specified event data store | Write | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:StopEventDataStoreIngestion` | Grants permission to stop ingestion on an event data store | Write | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:StopImport` | Grants permission to stop a specified import | Write | not listed | not listed |
| `cloudtrail:StopLogging` | Grants permission to stop the recording of AWS API calls and log file delivery for a trail | Write | trail\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:UpdateChannel` | Grants permission to update a channel | Write | channel\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:UpdateDashboard` | Grants permission to update a dashboard | Write | dashboard\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:UpdateEventDataStore` | Grants permission to update an event data store | Write | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:UpdateTrail` | Grants permission to update the settings that specify delivery of log files | Write | trail\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:CreateServiceLinkedChannel` | Grants permission to create a service-linked channel that specifies the settings for delivery of log data to an AWS service | Write | channel\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:DeleteServiceLinkedChannel` | Grants permission to delete a service-linked channel | Write | channel\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:GenerateQueryResultsSummary` | Grants permission to generate a results summary for specified queries using the CloudTrail natural language generator | Read | eventdatastore\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:GetServiceLinkedChannel` | Grants permission to list settings for the service-linked channel | Read | channel\* | `aws:ResourceTag/${TagKey}` |
| `cloudtrail:ListServiceLinkedChannels` | Grants permission to list service-linked channels associated with the current region for a specified account | List | not listed | not listed |
| `cloudtrail:UpdateServiceLinkedChannel` | Grants permission to update the service-linked channel settings for delivery of log data to an AWS service | Write | channel\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `channel` | `arn:${Partition}:cloudtrail:${Region}:${Account}:channel/${ChannelId}` | `aws:ResourceTag/${TagKey}` |
| `dashboard` | `arn:${Partition}:cloudtrail:${Region}:${Account}:dashboard/${DashboardName}` | `aws:ResourceTag/${TagKey}` |
| `eventdatastore` | `arn:${Partition}:cloudtrail:${Region}:${Account}:eventdatastore/${EventDataStoreId}` | `aws:ResourceTag/${TagKey}` |
| `trail` | `arn:${Partition}:cloudtrail:${Region}:${Account}:trail/${TrailName}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tags attached to the resource | String |
| `aws:TagKeys` | Filters access by the tag keys in a request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AddTags` | not listed | `cloudtrail:AddTags` |
| `CancelQuery` | not listed | `cloudtrail:CancelQuery` |
| `CreateChannel` | not listed | `cloudtrail:AddTags`, `cloudtrail:CreateChannel` |
| `CreateDashboard` | not listed | `cloudtrail:AddTags`, `cloudtrail:CreateDashboard`, `cloudtrail:StartDashboardRefresh`, `cloudtrail:StartQuery` |
| `CreateEventDataStore` | not listed | `cloudtrail:AddTags`, `cloudtrail:CreateEventDataStore` |
| `CreateTrail` | not listed | `cloudtrail:AddTags`, `cloudtrail:CreateTrail`, `iam:PassRole` |
| `DeleteChannel` | not listed | `cloudtrail:DeleteChannel` |
| `DeleteDashboard` | not listed | `cloudtrail:DeleteDashboard` |
| `DeleteEventDataStore` | not listed | `cloudtrail:DeleteEventDataStore` |
| `DeleteResourcePolicy` | not listed | `cloudtrail:DeleteResourcePolicy` |
| `DeleteTrail` | not listed | `cloudtrail:DeleteTrail` |
| `DeregisterOrganizationDelegatedAdmin` | not listed | `cloudtrail:DeregisterOrganizationDelegatedAdmin` |
| `DescribeQuery` | not listed | `cloudtrail:DescribeQuery` |
| `DescribeTrails` | not listed | `cloudtrail:DescribeTrails` |
| `DisableFederation` | not listed | `cloudtrail:DisableFederation` |
| `EnableFederation` | not listed | `cloudtrail:EnableFederation`, `iam:PassRole` |
| `GenerateQuery` | not listed | `cloudtrail:GenerateQuery` |
| `GetChannel` | not listed | `cloudtrail:GetChannel` |
| `GetDashboard` | not listed | `cloudtrail:GetDashboard` |
| `GetEventConfiguration` | not listed | `cloudtrail:GetEventConfiguration` |
| `GetEventDataStore` | not listed | `cloudtrail:GetEventDataStore` |
| `GetEventSelectors` | not listed | `cloudtrail:GetEventSelectors` |
| `GetImport` | not listed | `cloudtrail:GetImport` |
| `GetInsightSelectors` | not listed | `cloudtrail:GetInsightSelectors` |
| `GetQueryResults` | not listed | `cloudtrail:GetQueryResults` |
| `GetResourcePolicy` | not listed | `cloudtrail:GetResourcePolicy` |
| `GetTrail` | not listed | `cloudtrail:GetTrail` |
| `GetTrailStatus` | not listed | `cloudtrail:GetTrailStatus` |
| `ListChannels` | not listed | `cloudtrail:ListChannels` |
| `ListDashboards` | not listed | `cloudtrail:ListDashboards` |
| `ListEventDataStores` | not listed | `cloudtrail:ListEventDataStores` |
| `ListImportFailures` | not listed | `cloudtrail:ListImportFailures` |
| `ListImports` | not listed | `cloudtrail:ListImports` |
| `ListInsightsData` | not listed | `cloudtrail:ListInsightsData` |
| `ListInsightsMetricData` | not listed | `cloudtrail:ListInsightsData`, `cloudtrail:LookupEvents` |
| `ListPublicKeys` | not listed | `cloudtrail:ListPublicKeys` |
| `ListQueries` | not listed | `cloudtrail:ListQueries` |
| `ListTags` | not listed | `cloudtrail:ListTags` |
| `ListTrails` | not listed | `cloudtrail:ListTrails` |
| `LookupEvents` | not listed | `cloudtrail:LookupEvents` |
| `PutEventConfiguration` | not listed | `cloudtrail:PutEventConfiguration` |
| `PutEventSelectors` | not listed | `cloudtrail:PutEventSelectors` |
| `PutInsightSelectors` | not listed | `cloudtrail:PutInsightSelectors` |
| `PutResourcePolicy` | not listed | `cloudtrail:PutResourcePolicy` |
| `RegisterOrganizationDelegatedAdmin` | not listed | `cloudtrail:RegisterOrganizationDelegatedAdmin` |
| `RemoveTags` | not listed | `cloudtrail:RemoveTags` |
| `RestoreEventDataStore` | not listed | `cloudtrail:RestoreEventDataStore` |
| `SearchSampleQueries` | not listed | `cloudtrail:SearchSampleQueries` |
| `StartDashboardRefresh` | not listed | `cloudtrail:StartDashboardRefresh`, `cloudtrail:StartQuery` |
| `StartEventDataStoreIngestion` | not listed | `cloudtrail:StartEventDataStoreIngestion` |
| `StartImport` | not listed | `cloudtrail:StartImport`, `iam:PassRole` |
| `StartLogging` | not listed | `cloudtrail:StartLogging` |
| `StartQuery` | not listed | `cloudtrail:StartQuery` |
| `StopEventDataStoreIngestion` | not listed | `cloudtrail:StopEventDataStoreIngestion` |
| `StopImport` | not listed | `cloudtrail:StopImport` |
| `StopLogging` | not listed | `cloudtrail:StopLogging` |
| `UpdateChannel` | not listed | `cloudtrail:UpdateChannel` |
| `UpdateDashboard` | not listed | `cloudtrail:StartDashboardRefresh`, `cloudtrail:StartQuery`, `cloudtrail:UpdateDashboard` |
| `UpdateEventDataStore` | not listed | `cloudtrail:UpdateEventDataStore` |
| `UpdateTrail` | not listed | `cloudtrail:UpdateTrail`, `iam:PassRole` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudtrail.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/awscloudtrail/latest/userguide/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation with the change described in the next line (code in the AWS documentation: MIT-0).
- Adapted from the official docs: in lines 75-88 the Markdown twin wraps 1 placeholder value of the policy example in double curly braces (for example `{{My-First-Trail}}`); only the braces were removed, leaving the values unchanged.
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
