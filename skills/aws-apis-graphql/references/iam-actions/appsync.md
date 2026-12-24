---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appsync.html
---

# AWS AppSync IAM actions, resources and condition keys (`appsync`)

## Signature / Usage

Use `appsync:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `appsync` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/appsync/latest/devguide/merged-api.html (lines 433-442 of its Markdown twin https://docs.aws.amazon.com/appsync/latest/devguide/merged-api.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [{
        "Effect": "Allow", 
        "Action": [ "appsync:SourceGraphQL"], 
        "Resource": [ 
            "arn:aws:appsync:us-west-2:123456789012:apis/YourSourceGraphQLApiId/*", 
            "arn:aws:appsync:us-west-2:123456789012:apis/YourSourceGraphQLApiId"] 
    }] 
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `appsync:AssociateApi` | Grants permission to attach a GraphQL API to a custom domain name in AppSync | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `appsync:AssociateMergedGraphqlApi` | Grants permission to associate a merged API to a source API | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:AssociateSourceGraphqlApi` | Grants permission to associate a source API to a merged API | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:CreateApi` | Grants permission to create an API | Write | not listed | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appsync:CreateApiCache` | Grants permission to create an API cache in AppSync | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:CreateApiKey` | Grants permission to create a unique key that you can distribute to clients who are executing your API | Write | api\*, graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:CreateChannelNamespace` | Grants permission to create a channel namespace | Write | channelNamespace\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appsync:CreateDataSource` | Grants permission to create a data source | Write | datasource\* | not listed |
| `appsync:CreateDomainName` | Grants permission to create a custom domain name in AppSync | Write | domain\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appsync:CreateFunction` | Grants permission to create a new function | Write | function\* | not listed |
| `appsync:CreateGraphqlApi` | Grants permission to create a GraphQL API, which is the top level AppSync resource | Write | not listed | `appsync:Visibility`, `aws:RequestTag/${TagKey}`, `aws:TagKeys` |
| `appsync:CreateResolver` | Grants permission to create a resolver. A resolver converts incoming requests into a format that a data source can understand, and converts the data source's responses into GraphQL | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:CreateType` | Grants permission to create a type | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:DeleteApi` | Grants permission to delete a API. This will also clean up every AppSync resource below that API | Write | api\* | `aws:ResourceTag/${TagKey}` |
| `appsync:DeleteApiCache` | Grants permission to delete an API cache in AppSync | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:DeleteApiKey` | Grants permission to delete an API key | Write | api\*, graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:DeleteChannelNamespace` | Grants permission to delete a channel namespace | Write | channelNamespace\* | `aws:ResourceTag/${TagKey}` |
| `appsync:DeleteDataSource` | Grants permission to delete a data source | Write | datasource\* | not listed |
| `appsync:DeleteDomainName` | Grants permission to delete a custom domain name in AppSync | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `appsync:DeleteFunction` | Grants permission to delete a function | Write | function\* | not listed |
| `appsync:DeleteGraphqlApi` | Grants permission to delete a GraphQL Api. This will also clean up every AppSync resource below that API | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:DeleteResolver` | Grants permission to delete a resolver | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:DeleteType` | Grants permission to delete a type | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:DisassociateApi` | Grants permission to detach a GraphQL API to a custom domain name in AppSync | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `appsync:DisassociateMergedGraphqlApi` | Grants permission to remove an associated source API from a merged API identified by the source API | Write | mergedApiAssociation\* | not listed |
| `appsync:DisassociateSourceGraphqlApi` | Grants permission to remove an associated source API from a merged API identified by the merged API | Write | sourceApiAssociation\* | not listed |
| `appsync:EvaluateCode` | Grants permission to evaluate code with a runtime and context | Read | not listed | not listed |
| `appsync:EvaluateMappingTemplate` | Grants permission to evaluate template mapping | Read | not listed | not listed |
| `appsync:EventConnect` | Grants permission to connect to an Event API | Write | api\* | `aws:ResourceTag/${TagKey}` |
| `appsync:EventPublish` | Grants permission to publish events to a channel namespace | Write | channelNamespace\* | `aws:ResourceTag/${TagKey}` |
| `appsync:EventSubscribe` | Grants permission to subscribe to a channel namespace | Write | channelNamespace\* | `aws:ResourceTag/${TagKey}` |
| `appsync:FlushApiCache` | Grants permission to flush an API cache in AppSync | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:GetApi` | Grants permission to retrieve an API | Read | api\* | `aws:ResourceTag/${TagKey}` |
| `appsync:GetApiAssociation` | Grants permission to read custom domain name - GraphQL API association details in AppSync | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `appsync:GetApiCache` | Grants permission to read information about an API cache in AppSync | Read | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:GetChannelNamespace` | Grants permission to retrieve a channel namespace | Read | channelNamespace\* | `aws:ResourceTag/${TagKey}` |
| `appsync:GetDataSource` | Grants permission to retrieve a data source | Read | datasource\* | not listed |
| `appsync:GetDataSourceIntrospection` | Grants permission to retrieve a data source introspection | Read | not listed | not listed |
| `appsync:GetDomainName` | Grants permission to read information about a custom domain name in AppSync | Read | domain\* | `aws:ResourceTag/${TagKey}` |
| `appsync:GetFunction` | Grants permission to retrieve a function | Read | function\* | not listed |
| `appsync:GetGraphqlApi` | Grants permission to retrieve a GraphQL API | Read | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:GetGraphqlApiEnvironmentVariables` | Grants permission to retrieve the environment variables for a GraphQL API | Read | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:GetIntrospectionSchema` | Grants permission to retrieve the introspection schema for a GraphQL API | Read | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:GetResolver` | Grants permission to retrieve a resolver | Read | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:GetSchemaCreationStatus` | Grants permission to retrieve the current status of a schema creation operation | Read | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:GetSourceApiAssociation` | Grants permission to read information about a merged API associated source API | Read | sourceApiAssociation\* | not listed |
| `appsync:GetType` | Grants permission to retrieve a type | Read | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:ListApiKeys` | Grants permission to list the API keys for a given API | List | api\*, graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:ListApis` | Grants permission to list APIs | List | not listed | `aws:ResourceTag/${TagKey}` |
| `appsync:ListChannelNamespaces` | Grants permission to list channel namespace | List | api\* | `aws:ResourceTag/${TagKey}` |
| `appsync:ListDataSources` | Grants permission to list the data sources for a given API | List | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:ListDomainNames` | Grants permission to enumerate custom domain names in AppSync | List | not listed | `aws:ResourceTag/${TagKey}` |
| `appsync:ListFunctions` | Grants permission to list the functions for a given API | List | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:ListGraphqlApis` | Grants permission to list GraphQL APIs | List | not listed | not listed |
| `appsync:ListResolvers` | Grants permission to list the resolvers for a given API and type | List | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:ListResolversByFunction` | Grants permission to list the resolvers that are associated with a specific function | List | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:ListSourceApiAssociations` | Grants permission to list source APIs associated to a given merged API | List | not listed | not listed |
| `appsync:ListTagsForResource` | Grants permission to list the tags for a resource | Read | api, channelNamespace, domain, graphqlapi | `aws:ResourceTag/${TagKey}` |
| `appsync:ListTypes` | Grants permission to list the types for a given API | List | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:ListTypesByAssociation` | Grants permission to list the types for a given merged API and source API association | List | not listed | not listed |
| `appsync:PutGraphqlApiEnvironmentVariables` | Grants permission to update the environment variables for a GraphQL API | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:SetWebACL` | Grants permission to set a web ACL | Permissions management, Write | not listed | not listed |
| `appsync:StartDataSourceIntrospection` | Grants permission to introspect a data source | Write | not listed | not listed |
| `appsync:StartSchemaCreation` | Grants permission to add a new schema to your GraphQL API. This operation is asynchronous - GetSchemaCreationStatus can show when it has completed | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:StartSchemaMerge` | Grants permission to initiate a schema merge for a given merged API and associated source API | Write | sourceApiAssociation\* | not listed |
| `appsync:TagResource` | Grants permission to tag a resource | Tagging, Write | api, channelNamespace, domain, graphqlapi | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appsync:UntagResource` | Grants permission to untag a resource | Tagging, Write | api, channelNamespace, domain, graphqlapi | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `appsync:UpdateApi` | Grants permission to update an API | Write | api\* | `aws:ResourceTag/${TagKey}` |
| `appsync:UpdateApiCache` | Grants permission to update an API cache in AppSync | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:UpdateApiKey` | Grants permission to update an API key for a given API | Write | api\*, graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:UpdateChannelNamespace` | Grants permission to update a channel namespace | Write | channelNamespace\* | `aws:ResourceTag/${TagKey}` |
| `appsync:UpdateDataSource` | Grants permission to update a data source | Write | datasource\* | not listed |
| `appsync:UpdateDomainName` | Grants permission to update a custom domain name in AppSync | Write | domain\* | `aws:ResourceTag/${TagKey}` |
| `appsync:UpdateFunction` | Grants permission to update an existing function | Write | function\* | not listed |
| `appsync:UpdateGraphqlApi` | Grants permission to update a GraphQL API | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:UpdateResolver` | Grants permission to update a resolver | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:UpdateSourceApiAssociation` | Grants permission to update a merged API source API association | Write | sourceApiAssociation\* | not listed |
| `appsync:UpdateType` | Grants permission to update a type | Write | graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:AssociateWebACL` | Grants permission to associate a web ACL and a resource | Write | api, graphqlapi | `aws:ResourceTag/${TagKey}` |
| `appsync:DeleteResourcePolicy` | Grants permission to remove a resource policy | Write | not listed | not listed |
| `appsync:DisassociateWebACL` | Grants permission to disassociate a web ACL and a resource | Write | api, graphqlapi | `aws:ResourceTag/${TagKey}` |
| `appsync:GetResourcePolicy` | Grants permission to read a resource policy | Read | not listed | not listed |
| `appsync:GetWebACLForResource` | Grants permission to get associated web ACLs for a resource | Read | api, graphqlapi | `aws:ResourceTag/${TagKey}` |
| `appsync:GraphQL` | Grants permission to send a GraphQL query to a GraphQL API | Write | field\*, graphqlapi\* | `aws:ResourceTag/${TagKey}` |
| `appsync:ListResourcesForWebACL` | Grants permission to get associated resources for a web ACL | List | not listed | not listed |
| `appsync:PutResourcePolicy` | Grants permission to set a resource policy | Write | not listed | not listed |
| `appsync:SourceGraphQL` | Grants permission to send a GraphQL query to a source API of a merged API | Write | field\*, graphqlapi\* | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `api` | `arn:${Partition}:appsync:${Region}:${Account}:apis/${ApiId}` | `aws:ResourceTag/${TagKey}` |
| `channelNamespace` | `arn:${Partition}:appsync:${Region}:${Account}:apis/${ApiId}/channelNamespace/${ChannelNamespaceName}` | `aws:ResourceTag/${TagKey}` |
| `datasource` | `arn:${Partition}:appsync:${Region}:${Account}:apis/${GraphQLAPIId}/datasources/${DatasourceName}` | not listed |
| `domain` | `arn:${Partition}:appsync:${Region}:${Account}:domainnames/${DomainName}` | `aws:ResourceTag/${TagKey}` |
| `field` | `arn:${Partition}:appsync:${Region}:${Account}:apis/${GraphQLAPIId}/types/${TypeName}/fields/${FieldName}` | not listed |
| `function` | `arn:${Partition}:appsync:${Region}:${Account}:apis/${GraphQLAPIId}/functions/${FunctionId}` | not listed |
| `graphqlapi` | `arn:${Partition}:appsync:${Region}:${Account}:apis/${GraphQLAPIId}` | `aws:ResourceTag/${TagKey}` |
| `mergedApiAssociation` | `arn:${Partition}:appsync:${Region}:${Account}:apis/${SourceGraphQLAPIId}/mergedApiAssociations/${Associationid}` | not listed |
| `sourceApiAssociation` | `arn:${Partition}:appsync:${Region}:${Account}:apis/${MergedGraphQLAPIId}/sourceApiAssociations/${Associationid}` | not listed |
| `type` | `arn:${Partition}:appsync:${Region}:${Account}:apis/${GraphQLAPIId}/types/${TypeName}` | not listed |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `appsync:Visibility` | Filters access by the visibility of an API | String |
| `aws:RequestTag/${TagKey}` | Filters access by the tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AssociateApi` | not listed | `appsync:AssociateApi` |
| `AssociateMergedGraphqlApi` | not listed | `appsync:AssociateMergedGraphqlApi`, `appsync:AssociateSourceGraphqlApi` |
| `AssociateSourceGraphqlApi` | not listed | `appsync:AssociateMergedGraphqlApi`, `appsync:AssociateSourceGraphqlApi` |
| `CreateApi` | not listed | `appsync:CreateApi`, `appsync:TagResource`, `iam:PassRole` |
| `CreateApiCache` | not listed | `appsync:CreateApiCache` |
| `CreateApiKey` | not listed | `appsync:CreateApiKey` |
| `CreateChannelNamespace` | not listed | `appsync:CreateChannelNamespace`, `appsync:TagResource` |
| `CreateDataSource` | not listed | `appsync:CreateDataSource`, `iam:PassRole`, `lambda:PassNetworkConnector` |
| `CreateDomainName` | not listed | `appsync:CreateDomainName`, `appsync:TagResource` |
| `CreateFunction` | not listed | `appsync:CreateFunction` |
| `CreateGraphqlApi` | not listed | `appsync:CreateGraphqlApi`, `appsync:TagResource`, `iam:PassRole` |
| `CreateResolver` | not listed | `appsync:CreateResolver` |
| `CreateType` | not listed | `appsync:CreateType` |
| `DeleteApi` | not listed | `appsync:DeleteApi` |
| `DeleteApiCache` | not listed | `appsync:DeleteApiCache` |
| `DeleteApiKey` | not listed | `appsync:DeleteApiKey` |
| `DeleteChannelNamespace` | not listed | `appsync:DeleteChannelNamespace` |
| `DeleteDataSource` | not listed | `appsync:DeleteDataSource` |
| `DeleteDomainName` | not listed | `appsync:DeleteDomainName` |
| `DeleteFunction` | not listed | `appsync:DeleteFunction` |
| `DeleteGraphqlApi` | not listed | `appsync:DeleteGraphqlApi` |
| `DeleteResolver` | not listed | `appsync:DeleteResolver` |
| `DeleteType` | not listed | `appsync:DeleteType` |
| `DisassociateApi` | not listed | `appsync:DisassociateApi` |
| `DisassociateMergedGraphqlApi` | not listed | `appsync:DisassociateMergedGraphqlApi` |
| `DisassociateSourceGraphqlApi` | not listed | `appsync:DisassociateSourceGraphqlApi` |
| `EvaluateCode` | not listed | `appsync:EvaluateCode` |
| `EvaluateMappingTemplate` | not listed | `appsync:EvaluateMappingTemplate` |
| `FlushApiCache` | not listed | `appsync:FlushApiCache` |
| `GetApi` | not listed | `appsync:GetApi` |
| `GetApiAssociation` | not listed | `appsync:GetApiAssociation` |
| `GetApiCache` | not listed | `appsync:GetApiCache` |
| `GetChannelNamespace` | not listed | `appsync:GetChannelNamespace` |
| `GetDataSource` | not listed | `appsync:GetDataSource` |
| `GetDataSourceIntrospection` | not listed | `appsync:GetDataSourceIntrospection` |
| `GetDomainName` | not listed | `appsync:GetDomainName` |
| `GetFunction` | not listed | `appsync:GetFunction` |
| `GetGraphqlApi` | not listed | `appsync:GetGraphqlApi` |
| `GetGraphqlApiEnvironmentVariables` | not listed | `appsync:GetGraphqlApiEnvironmentVariables` |
| `GetIntrospectionSchema` | not listed | `appsync:GetIntrospectionSchema` |
| `GetResolver` | not listed | `appsync:GetResolver` |
| `GetSchemaCreationStatus` | not listed | `appsync:GetSchemaCreationStatus` |
| `GetSourceApiAssociation` | not listed | `appsync:GetSourceApiAssociation` |
| `GetType` | not listed | `appsync:GetType` |
| `ListApiKeys` | not listed | `appsync:ListApiKeys` |
| `ListApis` | not listed | `appsync:ListApis` |
| `ListChannelNamespaces` | not listed | `appsync:ListChannelNamespaces` |
| `ListDataSources` | not listed | `appsync:ListDataSources` |
| `ListDomainNames` | not listed | `appsync:ListDomainNames` |
| `ListFunctions` | not listed | `appsync:ListFunctions` |
| `ListGraphqlApis` | not listed | `appsync:ListGraphqlApis` |
| `ListResolvers` | not listed | `appsync:ListResolvers` |
| `ListResolversByFunction` | not listed | `appsync:ListResolversByFunction` |
| `ListSourceApiAssociations` | not listed | `appsync:ListSourceApiAssociations` |
| `ListTagsForResource` | not listed | `appsync:ListTagsForResource` |
| `ListTypes` | not listed | `appsync:ListTypes` |
| `ListTypesByAssociation` | not listed | `appsync:ListTypesByAssociation` |
| `PutGraphqlApiEnvironmentVariables` | not listed | `appsync:PutGraphqlApiEnvironmentVariables` |
| `StartDataSourceIntrospection` | not listed | `appsync:StartDataSourceIntrospection` |
| `StartSchemaCreation` | not listed | `appsync:StartSchemaCreation` |
| `StartSchemaMerge` | not listed | `appsync:StartSchemaMerge` |
| `TagResource` | not listed | `appsync:TagResource` |
| `UntagResource` | not listed | `appsync:UntagResource` |
| `UpdateApi` | not listed | `appsync:UpdateApi`, `iam:PassRole` |
| `UpdateApiCache` | not listed | `appsync:UpdateApiCache` |
| `UpdateApiKey` | not listed | `appsync:UpdateApiKey` |
| `UpdateChannelNamespace` | not listed | `appsync:UpdateChannelNamespace` |
| `UpdateDataSource` | not listed | `appsync:UpdateDataSource`, `iam:PassRole`, `lambda:PassNetworkConnector` |
| `UpdateDomainName` | not listed | `appsync:UpdateDomainName` |
| `UpdateFunction` | not listed | `appsync:UpdateFunction` |
| `UpdateGraphqlApi` | not listed | `appsync:UpdateGraphqlApi`, `iam:PassRole` |
| `UpdateResolver` | not listed | `appsync:UpdateResolver` |
| `UpdateSourceApiAssociation` | not listed | `appsync:UpdateSourceApiAssociation` |
| `UpdateType` | not listed | `appsync:UpdateType` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_appsync.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/appsync/latest/devguide/merged-api.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/appsync/latest/devguide/merged-api.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
