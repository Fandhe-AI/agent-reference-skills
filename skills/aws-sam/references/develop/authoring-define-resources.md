---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/authoring-define-resources.html
---

# Define application resources in your AWS SAM template

## Signature / Usage

You define the AWS resources your serverless application uses in the `Resources` section of your AWS SAM template. When you define a resource, you identify what the resource is, how it interacts with other resources, and how it can be accessed (that is, the permissions of the resource).

The `Resources` section of your AWS SAM template can contain a combination of CloudFormation resources and AWS SAM resources. Additionally, you can use AWS SAM's short-hand syntax for the following resources:

| AWS SAM short-hand syntax | What it does with a related AWS resource |
| --- | --- |
| [AWS::Serverless::Api](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-api.html) | Creates a collection of API Gateway resources and methods that can be invoked through HTTPS endpoints. |
| [AWS::Serverless::Application](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-application.html) | Embeds a serverless application from the [AWS Serverless Application Repository](https://serverlessrepo.aws.amazon.com/applications) or from an Amazon S3 bucket as a nested application. |
| [AWS::Serverless::Connector](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-connector.html) | Configures permissions between two resources. For an introduction to connectors, see [Managing resource permissions with AWS SAM connectors](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/managing-permissions-connectors.html). |
| [AWS::Serverless::Function](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-function.html) | Creates an AWS Lambda Event Function, an AWS Identity and Access Management (IAM) execution role, and event source mappings that trigger the function. |
| [AWS::Serverless::GraphQLApi](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-graphqlapi.html) | creates and configures an AWS AppSync GraphQL API for your serverless application. |
| [AWS::Serverless::HttpApi](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-httpapi.html) | Creates an Amazon API Gateway HTTP API, which enables you to create RESTful APIs with lower latency and lower costs than REST APIs. |
| [AWS::Serverless::LayerVersion](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-layerversion.html) | Creates a Lambda LayerVersion that contains library or runtime code needed by a Lambda Function. |
| [AWS::Serverless::SimpleTable](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-simpletable.html) | Creates a DynamoDB table with a single attribute primary key. |
| [AWS::Serverless::StateMachine](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-statemachine.html) | Creates an AWS Step Functions state machine, which you can use to orchestrate AWS Lambda functions and other AWS resources to form complex and robust workflows. |

The above resources are also listed in [AWS SAM resources and properties](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-resources-and-properties.html).

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-multi-destination.html (retrieved 2026-12-24), a template with both kinds of resources:

```
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
...
Resources:
  MyFunction:
    Type: AWS::Serverless::Function
    Connectors:
      WriteAccessConn:
        Properties:
          Destination:
            - Id: OutputBucket
            - Id: CredentialTable
          Permissions:
            - Write
  ...
  OutputBucket:
    Type: AWS::S3::Bucket
  CredentialTable:
    Type: AWS::DynamoDB::Table
```

For reference information for all the AWS resource and property types CloudFormation and AWS SAM support, see [AWS resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the *AWS CloudFormation User Guide*.

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/authoring-define-resources.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/authoring-define-resources.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; links are written as absolute URLs of the official pages; the wording is unchanged.
- The source page has no code. The snippet above is copied from the page about multi-destination connectors, which defines AWS SAM and CloudFormation resources in one `Resources` section.

## Related

- [README](./README.md)
- [Set up and manage resource access in your AWS SAM template](./sam-permissions.md)
- [Managing resource permissions with AWS SAM connectors](./managing-permissions-connectors.md)
