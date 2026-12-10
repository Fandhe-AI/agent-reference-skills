---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/api-gateway/service/2015-07-09/api-gateway-2015-07-09.json
---

# Amazon API Gateway (`api-gateway`)

## Signature / Usage

- Amazon API Gateway helps developers deliver robust, secure, and scalable mobile and web application back ends.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/api-gateway/service/2015-07-09/api-gateway-2015-07-09.json#L801-L808 (the `aws.api#service` trait of `BackplaneControlService`, lines 801-808 of the model file, verbatim):

```json
        "aws.api#service": {
          "sdkId": "API Gateway",
          "arnNamespace": "apigateway",
          "cloudFormationName": "ApiGateway",
          "cloudTrailEventSource": "apigateway.amazonaws.com",
          "docId": "apigateway-2015-07-09",
          "endpointPrefix": "apigateway"
        },
```

## Options / Props

| Item | Value |
|---|---|
| Model id | `api-gateway` |
| sdkId | `API Gateway` |
| API version | `2015-07-09` |
| CLI namespace | `aws apigateway` |
| IAM prefix | `apigateway`, `execute-api` |
| Skill | Not yet covered (planned: `aws-apis-graphql`) |
| Guides | API Reference: https://docs.aws.amazon.com/apigateway/latest/api/<br>Developer Guide: https://docs.aws.amazon.com/apigateway/latest/developerguide/<br>API Reference: https://docs.aws.amazon.com/apigatewayv2/latest/api-reference/ |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/api-gateway/service/2015-07-09/api-gateway-2015-07-09.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). The overview is the first sentence of the service's `smithy.api#documentation`.
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigateway.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewayv2.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_apigatewaymanagementapi.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). The IAM prefix is the prefix of the sections that map this service's operations, plus the section named like the model's ARN namespace and the sections whose service name equals the model title.
- Source: https://docs.aws.amazon.com/cli/latest/reference/apigateway/index.html (AWS CLI v2 2.42.7, retrieved 2026-12-01).
- Guides are the `llms.txt` lists on docs.aws.amazon.com whose product name equals the model title (retrieved 2026-12-01); other guides for the service may exist.

## Related

- [README](README.md)
