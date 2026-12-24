---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-single-source.html
---

# Create multiple connectors from a single source in AWS SAM

## Signature / Usage

Within a source resource, you can define multiple connectors, each with a different destination resource.

Adapted (not in the official docs): the logical ID of the bucket is written as `MyBucket`.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
...
Resources:
  MyFunction:
    Type: AWS::Serverless::Function
    Connectors:
      BucketConn:
        Properties:
          Destination:
            Id: MyBucket
          Permissions:
            - Read
            - Write
      SQSConn:
        Properties:
          Destination:
            Id: MyQueue
          Permissions:
            - Read
            - Write
      TableConn:
        Properties:
          Destination:
            Id: MyTable
          Permissions:
            - Read
            - Write
      TableConnWithTableArn:
        Properties:
          Destination:
            Type: AWS::DynamoDB::Table
            Arn: !GetAtt MyTable.Arn
          Permissions:
            - Read
            - Write
...
```

For more information on using connectors, refer to [AWS SAM connector reference](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/reference-sam-connector.html).

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-single-source.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-single-source.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; links are written as absolute URLs of the official pages; the wording is unchanged.
- Adapted from the official docs: the source writes `Id: amzn-s3-demo-bucket`, but `Id` takes a logical ID; https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/resources-section-structure.html (retrieved 2026-12-24) states "These names must be alphanumeric (A-Za-z0-9) and unique within the template." The name `MyBucket` follows `MyQueue` and `MyTable` in the same example.

## Related

- [README](./README.md)
- [Create multi-destination connectors in AWS SAM](./connector-usage-multi-destination.md)
- [Define resource attributes with connectors in AWS SAM](./connector-usage-resource-attributes.md)
