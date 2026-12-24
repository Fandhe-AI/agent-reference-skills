---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-other-properties.html
---

# Define resources by using other supported properties in AWS SAM

## Signature / Usage

For both source and destination resources, when defined within the same template, use the `Id` property. Optionally, a `Qualifier` can be added to narrow the scope of your defined resource. When the resource is not within the same template, use a combination of supported properties.
- For a list of supported property combinations for source and destination resources, see [Supported source and destination resource types for connectors](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/reference-sam-connector.html#supported-connector-resource-types).
- For a description of properties that you can use with connectors, see [AWS::Serverless::Connector](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-connector.html).

When you define a source resource with a property other than `Id`, use the `SourceReference` property.

Adapted (not in the official docs): the source Markdown twin wraps 7 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
...
Resources:
  <source-resource-logical-id>:
    Type: <resource-type>
    ...
    Connectors:
      <connector-name>:
        Properties:
          SourceReference:
            Qualifier: <optional-qualifier>
            <other-supported-properties>
          Destination:
            <properties-that-identify-destination-resource>
          Permissions:
            <permission-types-to-provision>
```

Here's an example, using a `Qualifier` to narrow the scope of an Amazon API Gateway resource:

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
...
Resources:
  MyApi:
    Type: AWS::Serverless::Api
    Connectors:
      ApiToLambdaConn:
        Properties:
          SourceReference:
            Qualifier: Prod/GET/foobar
          Destination:
            Id: MyFunction
          Permissions:
            - Write
  ...
```

Here's an example, using a supported combination of `Arn` and `Type` to define a destination resource:

Adapted (not in the official docs): `Permissions` is added to the connector.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
...
Resources:
  MyFunction:
    Type: AWS::Serverless::Function
    Connectors:
      TableConn:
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

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-other-properties.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-other-properties.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; list markers `+` are written as `-` followed by one space; links are written as absolute URLs of the official pages; trailing spaces in the code are removed; the wording is unchanged except for the correction below.
- Adapted from the official docs: the source Markdown twin wraps 7 placeholder values in the code on this page in double curly braces; only the braces were removed, leaving the values unchanged.
- Adapted from the official docs: the last example in the source has no `Permissions`, which https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-connector.html (retrieved 2026-12-24) marks as required; the values are those of the connector with the same destination in https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/connector-usage-single-source.html (retrieved 2026-12-24).
- Corrected from the official docs: the source says "to define a destination resource from another template" before the last example, which uses `!GetAtt MyTable.Arn`; https://docs.aws.amazon.com/AWSCloudFormation/latest/TemplateReference/intrinsic-function-reference-getatt.html (retrieved 2026-12-24) shows "The `Fn::GetAtt` intrinsic function returns the value of an attribute from a resource in the template." The words "from another template" are removed.

## Related

- [README](./README.md)
- [Create multiple connectors from a single source in AWS SAM](./connector-usage-single-source.md)
- [Create multi-destination connectors in AWS SAM](./connector-usage-multi-destination.md)
