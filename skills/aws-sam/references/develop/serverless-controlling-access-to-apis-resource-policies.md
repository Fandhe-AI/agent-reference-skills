---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-controlling-access-to-apis-resource-policies.html
---

# Resource policy example for AWS SAM

## Signature / Usage

You can control access to your APIs by attaching a resource policy within your AWS SAM template. To do this, you use the [ApiAuth](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-api-apiauth.html) data type.

The following is an example AWS SAM template for a private API. A private API must have a resource policy to deploy.

Adapted (not in the official docs): the `Deny` statement has a `Condition`, so that it applies only to requests from outside the VPC.

```yaml
AWSTemplateFormatVersion: '2010-09-09'
Transform: AWS::Serverless-2016-10-31
Resources:
  MyPrivateApi:
    Type: AWS::Serverless::Api
    Properties:
      StageName: Prod
      EndpointConfiguration: PRIVATE  # Creates a private API. Resource policies are required for all private APIs.
      Auth:
        ResourcePolicy:
          CustomStatements:
            - Effect: 'Allow'
              Action: 'execute-api:Invoke'
              Resource: ['execute-api:/*/*/*']
              Principal: '*'
            - Effect: 'Deny'
              Action: 'execute-api:Invoke'
              Resource: ['execute-api:/*/*/*']
              Principal: '*'
              Condition:
                StringNotEquals:
                  aws:SourceVpc: vpc-1a2b3c4d
  MyFunction:
    Type: 'AWS::Serverless::Function'
    Properties:
      InlineCode: |
        def handler(event, context):
          return {'body': 'Hello World!', 'statusCode': 200}
      Handler: index.handler
      Runtime: python3.10
      Events:
        AddItem:
          Type: Api
          Properties:
            RestApiId:
              Ref: MyPrivateApi
            Path: /
            Method: get
```

For more information about resource policies, see [Controlling access to an API with API Gateway resource policies](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-resource-policies.html) in the *API Gateway Developer Guide*. For more information about private APIs, see [Creating a private API in Amazon API Gateway](https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-private-apis.html) in the *API Gateway Developer Guide*.

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-controlling-access-to-apis-resource-policies.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/serverless-controlling-access-to-apis-resource-policies.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; links are written as absolute URLs of the official pages; trailing spaces in the code are removed; the wording is unchanged.
- Adapted from the official docs: the source `Deny` statement has no `Condition` and has the same action, resource, and principal as the `Allow` statement, so it would deny every request. The condition `"StringNotEquals": {"aws:SourceVpc": "vpc-1a2b3c4d"}` is the one in the private API example of https://docs.aws.amazon.com/apigateway/latest/developerguide/apigateway-resource-policies-examples.html (retrieved 2026-12-24). Replace `vpc-1a2b3c4d` with your VPC ID.
- Deprecated: https://docs.aws.amazon.com/lambda/latest/dg/runtime-support-policy.html (retrieved 2026-12-24) states "| Python 3.10 |  python3.10  | Amazon Linux 2 |  Oct 31, 2026  |  Jul 29, 2027  |  Aug 31, 2027  |" in its "Deprecated runtimes" table; `python3.10` is used in the example on this page.

## Related

- [README](./README.md)
- [OAuth 2.0/JWT authorizer example for AWS SAM](./serverless-controlling-access-to-apis-oauth2-authorizer.md)
- [Customized response example for AWS SAM](./serverless-controlling-access-to-apis-customize-response.md)
