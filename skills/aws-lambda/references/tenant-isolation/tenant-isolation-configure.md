---
source: https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-configure.html
---

# Enabling tenant isolation for Lambda Event Functions

## Signature / Usage

To activate tenant isolation mode, create a new Lambda Event Function. You cannot enable tenant isolation on existing Event Functions.

### Enabling tenant isolation (console)

**To create a Lambda Event Function using the console**

1. Open the [Event Functions page](https://console.aws.amazon.com/lambda/home#/functions) of the Lambda console.

1. Choose **Create Event Function**.

1. Select **Author from scratch**.

1. In the **Basic information** pane, for **Function name**, enter `image-analysis`.

1. For **Runtime**, choose any of the [supported Lambda runtimes](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtimes-supported).

1. Under additional configurations, **Tenant isolation mode**, select **Enable**.

1. Review your settings, and choose **Create Event Function**.

### Enabling tenant isolation (AWS CLI)

**Create Event Function with tenant isolation**

When creating a new Event Function using the CLI, add the `--tenancy-config '{"TenantIsolationMode": "PER_TENANT"}'` option to your [create-function](https://docs.aws.amazon.com/cli/latest/reference/lambda/create-function.html) request. Example:

Adapted (not in the official docs): fixed the IAM role ARN (`arn:aws:iam::` with an empty Region field).

```bash
aws lambda create-function \
    --function-name {{image-analysis}} \
    --runtime {{nodejs24.x}} \
    --zip-file fileb://image-analysis-function.zip \
    --handler image-analysis-function.handler \
    --role {{arn:aws:iam::123456789012:role/execution-role}} \
    --tenancy-config '{"TenantIsolationMode": "PER_TENANT"}'
```

### Enabling tenant isolation (API)

**To enable tenant isolation using the Lambda API**

1. Create a new Event Function with tenant isolation enabled by using the [CreateFunction](https://docs.aws.amazon.com/lambda/latest/api/API_CreateFunction.html) API action with the `TenancyConfig` parameter.

1. Confirm that tenant isolation is enabled for the Event Function by using the [GetFunctionConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunctionConfiguration.html) action. If the response shows that `TenantIsolationMode` is `PER_TENANT`, then tenant isolation is enabled for the Event Function:

   ```
   "TenancyConfig": { 
           "TenantIsolationMode": "PER_TENANT"
        }
   ```

Invoke the function version with the [Invoke](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html) action. For more information, see [Invoking Lambda Event Functions with tenant isolation](https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-invoke.html).

### Enabling tenant isolation (CloudFormation)

The following CloudFormation template creates a new Lambda Event Function with tenant isolation enabled:

```
MyLambdaFunction:
    Type: AWS::Lambda::Function
    Properties:
      FunctionName: {{my-sample-python-lambda}}
      Runtime: {{python3.14}}
      Role: !GetAtt LambdaExecutionRole.Arn
      Handler: index.lambda_handler
      TenancyConfig:
        TenantIsolationMode: PER_TENANT
      Code:
        ZipFile: |
          import json

          def lambda_handler(event, context):
              return {
                  'statusCode': {{200}},
                  'body': json.dumps(f'Hello from Lambda! Tenant-ID: {context.tenant_id}')
              }
      Timeout: {{10}}
      MemorySize: {{128}}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-configure.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/tenant-isolation-configure.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Adapted (not in the official docs): the IAM role ARN in the `create-function` example was fixed from `arn:aws:iam:123456789012:role/execution-role` to `arn:aws:iam::123456789012:role/execution-role`.
- Corrected from the official docs: the source writes the role ARN with a single colon after `iam`; the Service Authorization Reference (role ARN `arn:${Partition}:iam::${Account}:role/${RoleNameWithPath}`, retrieved 2026-12-01) shows that the Region field is empty, so the ARN has two colons after `iam`.

## Related

- [README](./README.md)
- [Tenant isolation](./tenant-isolation.md)
- [Invoking Lambda Event Functions with tenant isolation](./tenant-isolation-invoke.md)
