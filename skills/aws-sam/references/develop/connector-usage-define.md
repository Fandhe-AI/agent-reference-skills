---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-define.html
---

# Define Read and Write permissions in AWS SAM

## Signature / Usage

In AWS SAM, `Read` and `Write` permissions can be provisioned within a single connector:

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
...
Resources:
  MyFunction:
    Type: AWS::Lambda::Function
    Connectors:
      MyTableConn:
        Properties:
          Destination:
            Id: MyTable
          Permissions:
            - Read
            - Write
  MyTable:
    Type: AWS::DynamoDB::Table
```

For more information on using connectors, refer to [AWS SAM connector reference](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/reference-sam-connector.html).

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-define.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-define.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; links are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Define resources by using other supported properties in AWS SAM](./connector-usage-other-properties.md)
- [Create multiple connectors from a single source in AWS SAM](./connector-usage-single-source.md)
