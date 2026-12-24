---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-connector.html
---

# AWS::Serverless::Connector

## Signature / Usage

Configures permissions between two resources. For an introduction to connectors, see [Managing resource permissions with AWS SAM connectors](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/managing-permissions-connectors.html).

For more information on generated AWS CloudFormation resources, see [CloudFormation resources generated when you specify AWS::Serverless::Connector](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-connector.html).

To provide feedback on connectors, [submit a new issue](https://github.com/aws/serverless-application-model/issues/new?assignees=&labels=area%2Fconnectors,stage%2Fneeds-triage&template=other.md&title=%28Feature%20Request%29) at the *serverless-application-model AWS GitHub repository*.

> [!NOTE]
> When you deploy to AWS CloudFormation, AWS SAM transforms your AWS SAM resources into CloudFormation resources. For more information, see [Generated CloudFormation resources for AWS SAM](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources.html).

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use any of the following syntaxes.

> [!NOTE]
> We recommend using the embedded connectors syntax for most use cases. Being embedded within the source resource makes it easier to read and maintain over time. When you need to reference a source resource that is not within the same AWS SAM template, such as a resource in a nested stack or a shared resource, use the `AWS::Serverless::Connector` syntax.

#### Embedded connectors

Adapted (not in the official docs): the source Markdown twin wraps 6 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
<source-resource-logical-id>:
  Connectors:
    <connector-logical-id:
      Properties:
        Destination: ResourceReference | List of ResourceReference
        Permissions: List
        SourceReference: SourceReference
```

#### AWS::Serverless::Connector

Adapted (not in the official docs): the source Markdown twin wraps 4 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
Type: AWS::Serverless::Connector
Properties:
  Destination: ResourceReference | List of ResourceReference
  Permissions: List
  Source: ResourceReference
```

### Examples

#### Embedded connectors

The following example uses embedded connectors to define a `Write` data connection between an AWS Lambda Event Function and Amazon DynamoDB table:

```yaml
Transform: AWS::Serverless-2016-10-31
...
Resources:
  MyTable:
    Type: AWS::Serverless::SimpleTable
  MyFunction:
    Type: AWS::Serverless::Function
    Connectors:
      MyConn:
        Properties:
          Destination:
            Id: MyTable
          Permissions:
            - Write
    ...
```

The following example uses embedded connectors to define `Read` and `Write` permissions:

```yaml
Transform: AWS::Serverless-2016-10-31
...
Resources:
  MyFunction:
    Type: AWS::Serverless::Function
    Connectors:
      MyConn:
        Properties:
          Destination:
            Id: MyTable
          Permissions:
            - Read
            - Write
  MyTable:
    Type: AWS::DynamoDB::Table
    ...
```

#### AWS::Serverless::Connector

The following example uses the [AWS::Serverless::Connector](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-connector.html) resource to have an AWS Lambda function read from, and write to an Amazon DynamoDB table:

```yaml
MyConnector:
  Type: AWS::Serverless::Connector
  Properties:
    Source:
      Id: MyFunction
    Destination:
      Id: MyTable
    Permissions:
      - Read
      - Write
```

The following example uses the [AWS::Serverless::Connector](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-connector.html) resource to have a Lambda function write to an Amazon SNS topic, with both resources in the same template:

```yaml
MyConnector:
  Type: AWS::Serverless::Connector
  Properties:
    Source:
      Id: MyLambda
    Destination:
      Id: MySNSTopic
    Permissions:
      - Write
```

The following example uses the [AWS::Serverless::Connector](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-connector.html) resource to have an Amazon SNS topic write to a Lambda function, which then writes to an Amazon DynamoDB table, with all resources in the same template:

```yaml
Transform: AWS::Serverless-2016-10-31
Resources:
  Topic:
    Type: AWS::SNS::Topic
    Properties:
      Subscription:
        - Endpoint: !GetAtt Function.Arn
          Protocol: lambda

  Function:
    Type: AWS::Serverless::Function
    Properties:
      Runtime: nodejs16.x
      Handler: index.handler
      InlineCode: |
        const AWS = require('aws-sdk');
        exports.handler = async (event, context) => {
          const docClient = new AWS.DynamoDB.DocumentClient();
          await docClient.put({
            TableName: process.env.TABLE_NAME,
            Item: {
              id: context.awsRequestId,
              event: JSON.stringify(event)
            }
          }).promise();
        };
      Environment:
        Variables:
          TABLE_NAME: !Ref Table

  Table:
    Type: AWS::Serverless::SimpleTable

  TopicToFunctionConnector:
    Type: AWS::Serverless::Connector
    Properties:
      Source:
        Id: Topic
      Destination:
        Id: Function
      Permissions:
        - Write

  FunctionToTableConnector:
    Type: AWS::Serverless::Connector
    Properties:
      Source:
        Id: Function
      Destination:
        Id: Table
      Permissions:
        - Write
```

The following is the transformed AWS CloudFormation template from the example above:

```json
"FunctionToTableConnectorPolicy": {
  "Type": "AWS::IAM::ManagedPolicy",
  "Metadata": {
    "aws:sam:connectors": {
      "FunctionToTableConnector": {
        "Source": {
          "Type": "AWS::Lambda::Function"
        },
        "Destination": {
          "Type": "AWS::DynamoDB::Table"
        }
      }
    }
  },
  "Properties": {
    "PolicyDocument": {
      "Version": "2012-10-17",
      "Statement": [
        {
          "Effect": "Allow",
          "Action": [
            "dynamodb:PutItem",
            "dynamodb:UpdateItem",
            "dynamodb:DeleteItem",
            "dynamodb:BatchWriteItem",
            "dynamodb:PartiQLDelete",
            "dynamodb:PartiQLInsert",
            "dynamodb:PartiQLUpdate"
          ],
          "Resource": [
            {
              "Fn::GetAtt": [
                "MyTable",
                "Arn"
              ]
            },
            {
              "Fn::Sub": [
                "${DestinationArn}/index/*",
                {
                  "DestinationArn": {
                    "Fn::GetAtt": [
                      "MyTable",
                      "Arn"
                    ]
                  }
                }
              ]
            }
          ]
        }
      ]
    },
    "Roles": [
      {
        "Ref": "MyFunctionRole"
      }
    ]
  }
}
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `Destination` | [ResourceReference](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-connector-resourcereference.html) \| List of [ResourceReference](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-connector-resourcereference.html) | Yes | — | The destination resource.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `Permissions` | List | Yes | — | The permission type that the source resource is allowed to perform on the destination resource.<br>`Read` includes AWS Identity and Access Management (IAM) actions that allow reading data from the resource.<br>`Write` inclues IAM actions that allow initiating and writing data to a resource.<br>*Valid values*: `Read` or `Write`<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `Source` | [ResourceReference](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-connector-resourcereference.html) | Conditional | — | The source resource. Required when using the `AWS::Serverless::Connector` syntax.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `SourceReference` | [SourceReference](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-connector-sourcereference.html) | No | — | The source resource.<br>**Note**<br>Use with the embedded connectors syntax when defining additional properties for the source resource.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-connector.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-connector.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Callout labels in "Properties" were restored from the rendered page (the Markdown twin dropped them).
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 10 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Trailing whitespace in code blocks was removed.
- Omitted: the embedded-connector example that defines a source resource with a property other than `Id`, and its introduction, which connect an `AWS::Serverless::Api` source to an `AWS::DynamoDB::Table` destination; https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/reference-sam-connector.html (retrieved 2026-12-24) lists only `AWS::Lambda::Function` and `AWS::Serverless::Function` as destinations for an `AWS::Serverless::Api` source.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Node.js 16 |  nodejs16.x  | Amazon Linux 2 |  Jun 12, 2024  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; `nodejs16.x` is used in an example on this page.
- The transformed CloudFormation template refers to `MyTable` and `MyFunctionRole`, while the logical IDs in the example above it are `Table` and `Function`; the code is kept as published.

## Related

- [resources-other](./README.md)
- [ResourceReference](./sam-property-connector-resourcereference.md)
- [SourceReference](./sam-property-connector-sourcereference.md)
- [CloudFormation resources generated when you specify AWS::Serverless::Connector](../template-specification/sam-specification-generated-resources-connector.md)
- [Managing resource permissions with AWS SAM connectors](../develop/managing-permissions-connectors.md)
- [AWS SAM connector reference](../reference/reference-sam-connector.md)
