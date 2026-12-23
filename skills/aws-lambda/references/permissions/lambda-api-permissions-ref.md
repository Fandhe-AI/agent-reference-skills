---
source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-api-permissions-ref.html
---

# Fine-tuning the Resources and Conditions sections of policies

## Signature / Usage

You can restrict the scope of a user's permissions by specifying resources and conditions in an AWS Identity and Access Management (IAM) policy. Each action in a policy supports a combination of resource and condition types that varies depending on the behavior of the action.

Every IAM policy statement grants permission to an action that's performed on a resource. When the action doesn't act on a named resource, or when you grant permission to perform the action on all resources, the value of the resource in the policy is a wildcard (`*`). For many actions, you can restrict the resources that a user can modify by specifying the Amazon Resource Name (ARN) of a resource, or an ARN pattern that matches multiple resources.

By resource type, the general design of how to restrict the scope of an action is the following:
- Functions–Actions that operate on a function can be restricted to a specific function by function, version, or alias ARN.
- Event source mappings–Actions can be restricted to specific event source mapping resources by ARN. Event source mappings are always associated with a function. You can also use the `lambda:FunctionArn` condition to restrict actions by associated function.
- Layers–Actions related to layer usage and permissions act on a layer version. Actions that create, view, update, delete, or tag a layer, and the actions that publish and list layer versions, act on the layer. For more information about the actions and ARN formats for layers, see [Permissions reference for layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html#layers-permissions-reference).
- Code signing configuration–Actions can be restricted to specific code signing configuration resources by ARN.
- Tags–Use standard tag conditions. For more information, see [Using attribute-based access control in Lambda](https://docs.aws.amazon.com/lambda/latest/dg/attribute-based-access-control.html).

To restrict permissions by resource, specify the resource by ARN.

**Lambda resource ARN format**
- Function – `arn:aws:lambda:{{us-west-2}}:{{123456789012}}:function:{{my-function}}`
- Function version – `arn:aws:lambda:{{us-west-2}}:{{123456789012}}:function:{{my-function}}:{{1}}`
- Function alias – `arn:aws:lambda:{{us-west-2}}:{{123456789012}}:function:{{my-function}}:{{TEST}}`
- Durable execution – `arn:aws:lambda:{{us-west-2}}:{{123456789012}}:function:{{my-function}}:{{1}}/durable-execution/{{execution-name}}/{{execution-id}}`
- Event source mapping – `arn:aws:lambda:{{us-west-2}}:{{123456789012}}:event-source-mapping:{{fa123456-14a1-4fd2-9fec-83de64ad683de6d47}}`
- Layer – `arn:aws:lambda:{{us-west-2}}:{{123456789012}}:layer:{{my-layer}}`
- Layer version – `arn:aws:lambda:{{us-west-2}}:{{123456789012}}:layer:{{my-layer}}:{{1}}`
- Code signing configuration – `arn:aws:lambda:{{us-west-2}}:{{123456789012}}:code-signing-config:{{my-csc}}`

For example, the following policy allows a user in AWS account `123456789012` to invoke a function named `my-function` in the US West (Oregon) AWS Region.

**Example invoke function policy**

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "Invoke",
            "Effect": "Allow",
            "Action": [
                "lambda:InvokeFunction"
            ],
            "Resource": "arn:aws:lambda:us-west-2:123456789012:function:{{my-function}}"
        }
    ]
}
```

This is a special case where the action identifier (`lambda:InvokeFunction`) differs from the API operation ([Invoke](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html)). For other actions, the action identifier is the operation name prefixed by `lambda:`.

**Topics**
- [Understanding the Condition section in policies](https://docs.aws.amazon.com/lambda/latest/dg/lambda-api-permissions-ref.html#authorization-conditions)
- [Referencing functions in the Resource section of policies](https://docs.aws.amazon.com/lambda/latest/dg/lambda-api-permissions-ref.html#function-resources)
- [Referencing durable executions in the Resource section of policies](https://docs.aws.amazon.com/lambda/latest/dg/lambda-api-permissions-ref.html#durable-execution-resources)
- [Supported IAM actions and function behaviors](https://docs.aws.amazon.com/lambda/latest/dg/lambda-api-permissions-ref.html#permissions-resources)

### Understanding the Condition section in policies

Conditions are an optional policy element that applies additional logic to determine if an action is allowed. In addition to common [conditions](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition.html) that all actions support, Lambda defines condition types that you can use to restrict the values of additional parameters on some actions.

For example, the `lambda:Principal` condition lets you restrict the service or account that a user can grant invocation access to on a function's [resource-based policy](https://docs.aws.amazon.com/lambda/latest/dg/access-control-resource-based.html). The following policy lets a user grant permission to Amazon Simple Notification Service (Amazon SNS) topics to invoke a function named `test`.

**Example manage function policy permissions**

Adapted (not in the official docs): the emphasis braces `{{...}}` around JSON elements of the source example are removed so that the policy is valid JSON.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ManageFunctionPolicy",
            "Effect": "Allow",
            "Action": [
                "lambda:AddPermission",
                "lambda:RemovePermission"
            ],
            "Resource": "arn:aws:lambda:us-west-2:123456789012:function:test:*",
            "Condition": {
                "StringEquals": {
                    "lambda:Principal": "sns.amazonaws.com"
                }
            }
        }
    ]
}
```

The condition requires that the principal is Amazon SNS and not another service or account. The resource pattern requires that the function name is `test` and includes a version number or alias. For example, `test:v1`.

For more information on resources and conditions for Lambda and other AWS services, see [Actions, resources, and condition keys for AWS services](https://docs.aws.amazon.com/service-authorization/latest/reference/reference_policies_actions-resources-contextkeys.html) in the *Service Authorization Reference*.

### Referencing functions in the Resource section of policies

You reference a Lambda Event Function in a policy statement using an Amazon Resource Name (ARN). The format of a function ARN depends on whether you are referencing the whole function (unqualified) or a function [version](https://docs.aws.amazon.com/lambda/latest/dg/configuration-versions.html) or [alias](https://docs.aws.amazon.com/lambda/latest/dg/configuration-aliases.html) (qualified).

When making Lambda API calls, users can specify a version or alias by passing a version ARN or alias ARN in the [GetFunction](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunction.html) `FunctionName` parameter, or by setting a value in the [GetFunction](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunction.html) `Qualifier` parameter. Lambda makes authorization decisions by comparing the resource element in the IAM policy with both the `FunctionName` and `Qualifier` passed in API calls. If there is a mismatch, Lambda denies the request.

Whether you are allowing or denying an action on your function, you must use the correct function ARN types in your policy statement to achieve the results that you expect. For example, if your policy references the unqualified ARN, Lambda accepts requests that reference the unqualified ARN but denies requests that reference a qualified ARN.

> [!NOTE]
> You can't use a wildcard character (\*) to match the account ID. For more information on accepted syntax, see [IAM JSON policy reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies.html) in the *IAM User Guide*.

**Example allowing invocation of an unqualified ARN**

Adapted (not in the official docs): the emphasis braces `{{...}}` around JSON elements of the source example are removed so that the policy is valid JSON.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "lambda:InvokeFunction",
            "Resource": "arn:aws:lambda:us-west-2:123456789012:function:myFunction"
        }
    ]
}
```

If your policy references a specific qualified ARN, Lambda accepts requests that reference that ARN but denies requests that reference the unqualified ARN or a different qualified ARN, for example, `myFunction:2`.

**Example allowing invocation of a specific qualified ARN**

Adapted (not in the official docs): the emphasis braces `{{...}}` around JSON elements of the source example are removed so that the policy is valid JSON.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "lambda:InvokeFunction",
            "Resource": "arn:aws:lambda:us-west-2:123456789012:function:myFunction:1"
        }
    ]
}
```

If your policy references any qualified ARN using `:*`, Lambda accepts any qualified ARN but denies requests that reference the unqualified ARN.

**Example allowing invocation of any qualified ARN**

Adapted (not in the official docs): the emphasis braces `{{...}}` around JSON elements of the source example are removed so that the policy is valid JSON.

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "lambda:InvokeFunction",
            "Resource": "arn:aws:lambda:us-west-2:123456789012:function:myFunction:*"
        }
    ]
}
```

If your policy references any ARN using `*`, Lambda accepts any qualified or unqualified ARN.

### Referencing durable executions in the Resource section of policies

A durable execution is a sub-resource of a function version. For the durable execution ARN structure and policy guidance, see [IAM permissions for durable functions](https://docs.aws.amazon.com/lambda/latest/dg/durable-security.html#durable-iam-permissions).

You can invoke durable functions only with a qualified function name or ARN, so policies that allow invocation of durable functions must match qualified ARNs. For more information, see [Qualified ARNs requirement](https://docs.aws.amazon.com/lambda/latest/dg/durable-invoking.html#durable-invoking-qualified-arns).

If your policy references the unqualified function ARN, Lambda denies requests to durable execution actions. The unqualified ARN never matches a durable execution ARN.

**Example Policy that does not grant access to durable executions**

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "lambda:GetDurableExecution",
            "Resource": "arn:aws:lambda:us-west-2:123456789012:function:myDurableFunction"
        }
    ]
}
```

If your policy references the function ARN with `:*`, Lambda accepts requests to durable executions of every version.

**Example Allowing access to durable executions of any version**

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "lambda:GetDurableExecution",
            "Resource": "arn:aws:lambda:us-west-2:123456789012:function:myDurableFunction:*"
        }
    ]
}
```

If your policy references the function ARN with `:1/durable-execution/*`, Lambda accepts requests to durable executions of version 1 only.

**Example Allowing access to durable executions of a specific version**

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "lambda:GetDurableExecution",
            "Resource": "arn:aws:lambda:us-west-2:123456789012:function:myDurableFunction:1/durable-execution/*"
        }
    ]
}
```

**Alias patterns never match durable execution ARNs**
Alias names never appear in durable execution ARNs. A resource pattern such as `my-function:prod/durable-execution/*` never matches any durable execution because Lambda resolves the alias to a version number when the function executes.

Lambda authorizes the `lambda:ListDurableExecutionsByFunction`, `lambda:StopDurableExecutionsByFunction`, `lambda:ListDurableExecutionJobs`, `lambda:GetDurableExecutionJob`, and `lambda:CancelDurableExecutionJob` actions against the function ARN from the request, not a durable execution ARN. The following rules apply to ARN matching:
- A policy that grants the unqualified function ARN matches only requests that use the unqualified function name.
- A policy that grants a qualified ARN matches only requests that use a qualified function name.

**Example Allowing listing of durable executions with either name form**

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "lambda:ListDurableExecutionsByFunction",
            "Resource": [
                "arn:aws:lambda:us-west-2:123456789012:function:myDurableFunction",
                "arn:aws:lambda:us-west-2:123456789012:function:myDurableFunction:*"
            ]
        }
    ]
}
```

## Options / Props

### Supported IAM actions and function behaviors

 Actions define what can be permitted through IAM policies. For a list of actions supported in Lambda, see [Actions, resources, and condition keys for AWS Lambda](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awslambda.html) in the Service Authorization Reference. In most cases, when an IAM action permits an Lambda API action, the name of the IAM action is the same as the name of the Lambda API action, with the following exceptions:

| API action | IAM action |
| --- | --- |
| [Invoke](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html) | lambda:InvokeFunction |
| [GetLayerVersion](https://docs.aws.amazon.com/lambda/latest/api/API_GetLayerVersion.html)<br />[GetLayerVersionByArn](https://docs.aws.amazon.com/lambda/latest/api/API_GetLayerVersionByArn.html) | lambda:GetLayerVersion |

In addition to the resources and conditions defined in the [Service Authorization Reference](https://docs.aws.amazon.com/service-authorization/latest/reference/list_awslambda.html), Lambda supports the following resources and conditions for certain actions. Many of these are related to referencing functions in the resource section of policies. Actions that operate on a function can be restricted to a specific function by function, version, or alias ARN, as described in the following table.

| Action | Resource | Condition |
| --- | --- | --- |
| [AddPermission](https://docs.aws.amazon.com/lambda/latest/api/API_AddPermission.html)<br />[RemovePermission](https://docs.aws.amazon.com/lambda/latest/api/API_RemovePermission.html)<br />[Invoke](https://docs.aws.amazon.com/lambda/latest/api/API_Invoke.html) (**Permission:** `lambda:InvokeFunction`) | Function version<br />Function alias | N/A |
| [ListDurableExecutionsByFunction](https://docs.aws.amazon.com/lambda/latest/api/API_ListDurableExecutionsByFunction.html) | Function version | N/A |
| [StopDurableExecutionsByFunction](https://docs.aws.amazon.com/lambda/latest/api/API_StopDurableExecutionsByFunction.html) | Function version | `lambda:ExecutionStatuses` | 
| [ListDurableExecutionJobs](https://docs.aws.amazon.com/lambda/latest/api/API_ListDurableExecutionJobs.html)<br />[GetDurableExecutionJob](https://docs.aws.amazon.com/lambda/latest/api/API_GetDurableExecutionJob.html)<br />[CancelDurableExecutionJob](https://docs.aws.amazon.com/lambda/latest/api/API_CancelDurableExecutionJob.html) | Function version | N/A | 
| [UpdateFunctionConfiguration](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionConfiguration.html) | N/A | `lambda:CodeSigningConfigArn` |
| [CreateFunctionUrlConfig](https://docs.aws.amazon.com/lambda/latest/api/API_CreateFunctionUrlConfig.html)<br />[DeleteFunctionUrlConfig](https://docs.aws.amazon.com/lambda/latest/api/API_DeleteFunctionUrlConfig.html)<br />[GetFunctionUrlConfig](https://docs.aws.amazon.com/lambda/latest/api/API_GetFunctionUrlConfig.html)<br />[UpdateFunctionUrlConfig](https://docs.aws.amazon.com/lambda/latest/api/API_UpdateFunctionUrlConfig.html) | Function alias | N/A |

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/lambda-api-permissions-ref.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/lambda-api-permissions-ref.md; retrieved 2026-12-24; guide Document history latest entry 2026-12-17)
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- Adapted from the official docs: the emphasis braces `{{...}}` around JSON elements in the policy examples are removed so the policies are valid JSON.
- Omitted: the policy example "Example allowing invocation of any qualified or unqualified ARN" (`"Resource": "arn:aws:lambda:us-west-2:123456789012:function:myFunction*"`), because the pattern `myFunction*` also matches other functions whose names start with `myFunction`, such as `myFunctionAdmin`.

## Related

- [permissions](./README.md)
- [lambda-intro-execution-role](./lambda-intro-execution-role.md)
- [permissions-executionrole-update](./permissions-executionrole-update.md)
- [permissions-managed-policies](./permissions-managed-policies.md)
- [permissions-source-function-arn](./permissions-source-function-arn.md)
- [permissions-user-function](./permissions-user-function.md)
- [permissions-user-layer](./permissions-user-layer.md)
- [access-control-resource-based](./access-control-resource-based.md)
- [permissions-function-services](./permissions-function-services.md)
- [permissions-function-organization](./permissions-function-organization.md)
- [permissions-function-cross-account](./permissions-function-cross-account.md)
- [permissions-layer-cross-account](./permissions-layer-cross-account.md)
- [attribute-based-access-control](./attribute-based-access-control.md)
- [attribute-based-access-control-example](./attribute-based-access-control-example.md)
