---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-multi-destination.html
---

# Create multi-destination connectors in AWS SAM

## Signature / Usage

Within a source resource, you can define a single connector with multiple destination resources. Here's an example of a Lambda function source resource connecting to an Amazon Simple Storage Service (Amazon S3) bucket and DynamoDB table:

```yaml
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

For more information on using connectors, refer to [AWS SAM connector reference](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/reference-sam-connector.html).

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-multi-destination.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-multi-destination.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; links are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Define resource attributes with connectors in AWS SAM](./connector-usage-resource-attributes.md)
- [Managing AWS SAM permissions with CloudFormation mechanisms](./sam-permissions-cloudformation.md)
