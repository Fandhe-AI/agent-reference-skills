---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-resources-and-properties.html
---

# AWS SAM resources and properties

## Signature / Usage

This section desribes the resource and property types that are specific to AWS SAM. You define these resources and properties using the AWS SAM shorthand syntax. AWS SAM also supports CloudFormation resource and property types. For reference information for all the AWS resource and property types CloudFormation and AWS SAM support, see [AWS resource and property types reference](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/aws-template-resource-type-ref.html) in the *AWS CloudFormation User Guide*.

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-connector.html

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

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-resources-and-properties.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-resources-and-properties.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-connector.html (retrieved 2026-12-24): it declares `AWS::Serverless::SimpleTable` and `AWS::Serverless::Function`, AWS SAM resources listed in the Topics list of the source page (the link list is omitted here).

## Related

- [template-specification](./README.md)
- [AWS SAM template](./sam-specification.md)
- [Generated CloudFormation resources for AWS SAM](./sam-specification-generated-resources.md)
- [AWS SAM template anatomy](./sam-specification-template-anatomy.md)
