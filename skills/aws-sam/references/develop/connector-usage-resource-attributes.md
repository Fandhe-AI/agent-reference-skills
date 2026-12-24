---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-resource-attributes.html
---

# Define resource attributes with connectors in AWS SAM

## Signature / Usage

Resource attributes can be defined for resources to specify additional behaviors and relationships. To learn more about resource attributes, see [Resource attribute reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-product-attribute-reference.html) in the *AWS CloudFormation User Guide*.

You can add resource attributes to your embedded connector by defining them on the same level as your connector properties. When your AWS SAM template is transformed at deployment, attributes will pass through to the generated resources.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
...
Resources:
  MyFunction:
    Type: AWS::Serverless::Function
    Connectors:
      MyConn:
        DeletionPolicy: Retain
        DependsOn: AnotherFunction
        Properties:
          ...
```

For more information on using connectors, refer to [AWS SAM connector reference](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/reference-sam-connector.html).

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-resource-attributes.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-resource-attributes.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; links are written as absolute URLs of the official pages; the wording is unchanged.

## Related

- [README](./README.md)
- [Managing AWS SAM permissions with CloudFormation mechanisms](./sam-permissions-cloudformation.md)
- [Control API access with your AWS SAM template](./serverless-controlling-access-to-apis.md)
