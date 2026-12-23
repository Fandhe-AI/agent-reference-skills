---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-graphqlapi.html
---

# CloudFormation resources generated when AWS::Serverless::GraphQLApi is specified

## Signature / Usage

When you specify an `AWS::Serverless::GraphQLApi` resource in an AWS Serverless Application Model (AWS SAM) template, AWS SAM always creates the following base AWS CloudFormation resources.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::AppSync::DataSource` | `{{<graphqlapi-LogicalId><datasource-RelativeId><datasource-Type>}}DataSource` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::AppSync::FunctionConfiguration` | `{{<graphqlapi-LogicalId><function-RelativeId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::AppSync::GraphQLApi` | `{{<graphqlapi-LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::AppSync::GraphQLSchema` | `{{<graphqlapi-LogicalId>}}Schema` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::AppSync::Resolver` | `{{<graphqlapi-LogicalId><OperationType><resolver-RelativeId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

In addition to these CloudFormation resources, when `AWS::Serverless::GraphQLApi` is specified, AWS SAM may also generate the following CloudFormation resources.

| CloudFormation resource | LogicalId | Referenceable property |
| --- | --- | --- |
| `AWS::AppSync::ApiCache` | `{{<graphqlapi-LogicalId>}}ApiCache` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::AppSync::ApiKey` | `{{<graphqlapi-LogicalId><apikey-RelativeId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::AppSync::DomainName` | `{{<graphqlapi-LogicalId>}}DomainName` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |
| `AWS::AppSync::DomainNameApiAssociation` | `{{<graphqlapi-LogicalId>}}DomainNameApiAssociation` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) |

AWS SAM may also use the `AWS::Serverless::Connector` resource to provision permissions. For more information, see [CloudFormation resources generated when you specify AWS::Serverless::Connector](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-connector.html).

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-graphqlapi.html

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
...
Resources:
  DynamoDBPostsTable:
    Type: AWS::Serverless::SimpleTable

  MyGraphQLAPI:
    Type: AWS::Serverless::GraphQLApi
    Properties:
      SchemaUri: ./sam_graphql_api/schema.graphql
      Auth:
        Type: AWS_IAM
      DataSources:
        DynamoDb:
          PostsDataSource:
            TableName: !Ref DynamoDBPostsTable
            TableArn: !GetAtt DynamoDBPostsTable.Arn
      Functions:
        preprocessPostItem:
          Runtime:
            Name: APPSYNC_JS
            Version: 1.0.0
          DataSource: NONE
          CodeUri: ./sam_graphql_api/preprocessPostItem.js
        createPostItem:
          Runtime:
            Name: APPSYNC_JS
            Version: "1.0.0"
          DataSource: PostsDataSource
          CodeUri: ./sam_graphql_api/createPostItem.js
        getPostFromTable:
          Runtime:
            Name: APPSYNC_JS
            Version: "1.0.0"
          DataSource: PostsDataSource
          CodeUri: ./sam_graphql_api/getPostFromTable.js
      Resolvers:
        Mutation:
          addPost:
            Runtime:
              Name: APPSYNC_JS
              Version: "1.0.0"
            Pipeline:
            - preprocessPostItem
            - createPostItem
        Query:
          getPost:
            CodeUri: ./sam_graphql_api/getPost.js
            Runtime:
              Name: APPSYNC_JS
              Version: "1.0.0"
            Pipeline:
            - getPostFromTable
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-graphqlapi.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-graphqlapi.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-graphqlapi.html (retrieved 2026-12-24): it declares the `AWS::Serverless::GraphQLApi` resource that this page is about.
- The `{{...}}` values in the text and tables are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values.

## Related

- [template-specification](./README.md)
- [Generated CloudFormation resources for AWS SAM](./sam-specification-generated-resources.md)
- [Resource attributes supported by AWS SAM](./sam-specification-resource-attributes.md)
- [CloudFormation resources generated when you specify AWS::Serverless::Connector](./sam-specification-generated-resources-connector.md)
