---
source: https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-invoke.html
---

# Invoking Lambda Event Functions with tenant isolation

## Signature / Usage

When invoking an Event Function that has tenant isolation enabled, you must provide a `tenant-id` parameter. This parameter ensures that your Event Function invocation is processed in an execution environment dedicated to that specific tenant.

### Invoking Event Functions with tenant isolation (AWS CLI)

**Synchronous invocation**

For synchronous invocations, add the `--tenant-id` parameter to your [Invoke](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html) command:

```bash
aws lambda invoke \
    --function-name {{image-analysis}} \
    --tenant-id {{blue}} \
    response.json
```

**Asynchronous invocation**

For asynchronous invocations, include both the `--tenant-id` and `--invocation-type Event` parameters:

```bash
aws lambda invoke \
    --function-name {{image-analysis}} \
    --tenant-id {{blue}} \
    --invocation-type Event \
    response.json
```

### Invoking Event Functions with tenant isolation (API)

When using the [Invoke](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html) API action directly, include the tenant identifier using the `X-Amz-Tenant-Id` parameter in your request.

**Example API request**

```
POST /2015-03-31/functions/{{image-analysis}}/invocations HTTP/1.1
Host: lambda.{{us-east-1}}.amazonaws.com
Content-Type: application/json
Authorization: AWS4-HMAC-SHA256 Credential=...
X-Amz-Tenant-Id: {{blue}}

{
    "key1": "value1",
    "key2": "value2"
}
```

### Invoking Event Functions with tenant isolation (API Gateway)

When using API Gateway REST APIs to trigger tenant-isolated Lambda Event Functions, you must configure API Gateway to map client request properties to the `X-Amz-Tenant-Id` header that Lambda expects. API Gateway uses Lambda's [Invoke](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html) API action, which requires the tenant ID to be passed using the `X-Amz-Tenant-Id` HTTP header. You can configure API Gateway to inject this HTTP header into the Lambda invocation request with a value obtained from client request properties such as HTTP headers, query parameters, or path parameters. You must first map the client request property before you can override the `X-Amz-Tenant-Id` header.

> [!NOTE]
> You cannot use HTTP APIs to invoke tenant-isolated Lambda Event Functions because it is not possible to override the `X-Amz-Tenant-Id` header.

**Using request headers**

Configure your API Gateway integration to map a custom header from the client request to the `X-Amz-Tenant-Id` header. The following example shows a client request with an `x-tenant-id` header:

```
POST /api/process HTTP/1.1
Host: {{your-api-id}}.execute-api.{{us-east-1}}.amazonaws.com
Content-Type: application/json
x-tenant-id: {{blue}}

{
    "data": "sample payload"
}
```

In your API Gateway method configuration, you must:

1. Enable the client request header parameter (for example, `method.request.header.x-tenant-id`)

1. Map the client header to the Lambda integration header using `integration.request.header.X-Amz-Tenant-Id`

**Using query parameters**

Similarly, you can map query parameters to the `X-Amz-Tenant-Id` header:

```
GET /api/process?tenant-id={{blue}}&data={{sample}} HTTP/1.1
Host: {{your-api-id}}.execute-api.{{us-east-1}}.amazonaws.com
```

Configure the method to enable the query parameter and map it to the integration header.

### Invoking Event Functions with tenant isolation (SDK)

When using AWS SDKs to invoke tenant-isolated Event Functions, include the tenant identifier in your invocation request.

#### Python

```python
import boto3
import json

lambda_client = boto3.client('lambda')

response = lambda_client.invoke(
    FunctionName='{{image-analysis}}',
    TenantId='{{blue}}',
    Payload=json.dumps({
        'key1': 'value1',
        'key2': 'value2'
    })
)

result = json.loads(response['Payload'].read())
```

#### Node.js

```javascript
import { LambdaClient, InvokeCommand } from '@aws-sdk/client-lambda';

const client = new LambdaClient({});

const command = new InvokeCommand({
    FunctionName: '{{image-analysis}}',
    TenantId: '{{blue}}',
    Payload: JSON.stringify({
        key1: 'value1',
        key2: 'value2'
    })
});

try {
    const data = await client.send(command);
    const result = JSON.parse(new TextDecoder().decode(data.Payload));
    console.log(result);
} catch (err) {
    console.error(err);
}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-invoke.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-invoke.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted (not in the official docs): the Node.js example used `require('aws-sdk')` (AWS SDK for JavaScript v2, end of support), whose Invoke does not accept `TenantId`; it now uses `LambdaClient` and `InvokeCommand` from `@aws-sdk/client-lambda` (SDK v3).
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Corrected from the official docs: the source says "using the `X-Amzn-Tenant-Id` parameter"; the example request on the same page, the API Gateway section and the Smithy model (aws/api-models-aws commit 5f67801665323ce243c208079783ed895324e99a, Invoke `TenantId`, retrieved 2026-12-01) use the header `X-Amz-Tenant-Id`, so the header name was changed.
- Caution: in the API Gateway examples the tenant ID is copied from a client request header or query parameter into `X-Amz-Tenant-Id`; Lambda uses the tenant identifier to serve invocations only from the specified end-user or tenant (see the tenant isolation page), so map only a value that your own API has authenticated, not a value a client can choose freely.

## Related

- [README](./README.md)
- [Enabling tenant isolation for Lambda Event Functions](./tenant-isolation-configure.md)
- [Accessing tenant identifier in Lambda Event Function code](./tenant-isolation-context.md)
