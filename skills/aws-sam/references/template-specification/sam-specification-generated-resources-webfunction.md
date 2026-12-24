---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-webfunction.html
---

# CloudFormation resources generated when AWS::Serverless::WebFunction is specified

## Signature / Usage

When you specify an `AWS::Serverless::WebFunction`, AWS Serverless Application Model (AWS SAM) generates the following base CloudFormation resources.

| CloudFormation resource | LogicalId | Referenceable property | Resource attributes |
| --- | --- | --- | --- |
| `AWS::Lambda::WebFunction` | `{{<webfunction‑LogicalId>}}` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) | — |
| `AWS::Lambda::WebFunctionRevision` | `{{<webfunction‑LogicalId>}}Revision` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) | `UpdateReplacePolicy: Retain` |
| `AWS::Lambda::WebFunctionEndpoint` | `{{<webfunction‑LogicalId>}}Endpoint` | N/A (you must use the `LogicalId` to reference this CloudFormation resource) | — |

Every property of a revision is create-only, so a change to the function's code or configuration replaces the revision. AWS SAM sets `UpdateReplacePolicy: Retain` so that CloudFormation keeps the replaced revision instead of deleting it. An endpoint can still route traffic to it through `RevisionWeights`, and Lambda doesn't delete a revision that an endpoint uses. The replaced revision is no longer part of the stack. Deleting the function deletes all of its revisions.  
The revision created by an update that fails and rolls back is also kept.  
To override this, set `UpdateReplacePolicy` on the `AWS::Serverless::WebFunction`. AWS SAM then applies your value to every resource that it generates, including the Web Function endpoint.

All three resources use the same function name. If you don't specify the `FunctionName` property, AWS SAM generates a name of the form `{{<webfunction‑LogicalId>}}-{{<stack-id-prefix>}}`, where {{stack-id-prefix}} is the first 8 characters of the stack ID's unique identifier. AWS SAM shortens the logical ID if needed so that the name is at most 64 characters.

In addition to these CloudFormation resources, when `AWS::Serverless::WebFunction` is specified, AWS SAM also generates CloudFormation resources for the following scenarios:

### ExecutionRoleArn property is not specified

When you don't specify the `ExecutionRoleArn` property of an `AWS::Serverless::WebFunction`, AWS SAM generates an `AWS::IAM::Role` CloudFormation resource with the `AWSLambdaBasicExecutionRole` AWS managed policy attached.

The role trust policy allows the `lambda.amazonaws.com` service principal to assume the role.

| CloudFormation resource | LogicalId | Referenceable property | Resource attributes |
| --- | --- | --- | --- |
| `AWS::IAM::Role` | `{{<webfunction‑LogicalId>}}Role` | — | — |

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-webfunction.html

Adapted (not in the official docs): the source Markdown twin wraps 1 placeholder value in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31

Resources:
  MyWebFunction:
    Type: AWS::Serverless::WebFunction
    Properties:
      Runtime: nodejs24.x
      AuthType: IamAuth
      CodeUri:
        Bucket: amzn-s3-demo-bucket
        Key: webfn.zip
        Version: object-version-id
      Timeout: 30

Outputs:
  EndpointUrl:
    Value: !Sub https://${MyWebFunctionEndpoint.DomainName}
```

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-webfunction.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-specification-generated-resources-webfunction.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-resource-webfunction.html (retrieved 2026-12-24): it declares a Web Function without `ExecutionRoleArn`, the scenario on this page.
- Omitted: the Topics link list (page navigation).
- Adapted from the official docs: the source Markdown twin wraps 1 placeholder value in the code on this page in double curly braces (for example `{{object-version-id}}`); only the braces were removed, leaving the values unchanged.
- The `{{...}}` values in the text and tables are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values.

## Related

- [template-specification](./README.md)
- [Generated CloudFormation resources for AWS SAM](./sam-specification-generated-resources.md)
- [Resource attributes supported by AWS SAM](./sam-specification-resource-attributes.md)
