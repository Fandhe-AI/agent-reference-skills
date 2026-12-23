---
source: https://docs.aws.amazon.com/lambda/latest/dg/permissions-user-layer.html
---

# Granting users access to a Lambda layer

## Signature / Usage

Use [identity-based policies](https://docs.aws.amazon.com/lambda/latest/dg/access-control-identity-based.html) to allow users, user groups, or roles to perform operations on Lambda layers. The following policy grants a user permission to create, get, and tag layers, list layers, publish and delete layer versions, and get layer versions to add to functions. To add a layer to a function, the user also needs permission for `lambda:CreateFunction` or `lambda:UpdateFunctionConfiguration`. The resource patterns allow the user to work in any AWS Region and with any layer version, as long as the name of the layer starts with `test-`. The exception is `lambda:ListLayers`, which supports only the `*` resource, so the user can list all layers in the account.

**Example layer development policy**

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Sid": "ManageLayers",
            "Effect": "Allow",
            "Action": [
                "lambda:CreateLayer",
                "lambda:TagResource",
                "lambda:GetLayer",
                "lambda:PublishLayerVersion"
            ],
            "Resource": "arn:aws:lambda:*:*:layer:test-*"
        },
        {
            "Sid": "ManageLayerVersions",
            "Effect": "Allow",
            "Action": [
                "lambda:GetLayerVersion",
                "lambda:DeleteLayerVersion"
            ],
            "Resource": "arn:aws:lambda:*:*:layer:test-*:*"
        },
        {
            "Sid": "ListLayers",
            "Effect": "Allow",
            "Action": "lambda:ListLayers",
            "Resource": "*"
        }
    ]
}
```

You can also enforce layer use during function creation and configuration with the `lambda:Layer` condition. For example, you can prevent users from using layers published by other accounts. The following policy adds a condition to the `CreateFunction` and `UpdateFunctionConfiguration` actions to require that any layers specified come from account `123456789012`.

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ConfigureFunctions",
            "Effect": "Allow",
            "Action": [
                "lambda:CreateFunction",
                "lambda:UpdateFunctionConfiguration"
            ],
            "Resource": "*",
            "Condition": {
                "ForAllValues:StringLike": {
                    "lambda:Layer": [
                        "arn:aws:lambda:*:{{123456789012}}:layer:*:*"
                    ]
                }
            }
        }
    ]
}
```

To ensure that the condition applies, verify that no other statements grant the user permission to these actions.

For more information about permissions for layers and layer versions, and about tag-based access control for layers, see [Controlling access to Lambda layers](https://docs.aws.amazon.com/lambda/latest/dg/layers-permissions.html).

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/permissions-user-layer.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/permissions-user-layer.md; retrieved 2026-12-23; guide Document history latest entry 2026-12-17)
- The `{{...}}` values in the commands, code and text are placeholders as written in the source page (the replaceable values of the Markdown twin), not literal values; replace them before running the commands or building the code.
- The policy example uses `"Resource": "*"` (for the `lambda:CreateFunction` and `lambda:UpdateFunctionConfiguration` actions, which are restricted by the `lambda:Layer` condition) as in the source; it is intentionally broad and must be narrowed to your own function or layer ARNs for real use.
- The layer development policy also uses `"Resource": "*"`, for `lambda:ListLayers` only; the source states that this action supports only the `*` resource, so the statement lets the user list all layers in the account.

## Related

- [permissions](./README.md)
- [lambda-intro-execution-role](./lambda-intro-execution-role.md)
- [permissions-executionrole-update](./permissions-executionrole-update.md)
- [permissions-managed-policies](./permissions-managed-policies.md)
- [permissions-source-function-arn](./permissions-source-function-arn.md)
- [permissions-user-function](./permissions-user-function.md)
- [access-control-resource-based](./access-control-resource-based.md)
- [permissions-function-services](./permissions-function-services.md)
- [permissions-function-organization](./permissions-function-organization.md)
- [permissions-function-cross-account](./permissions-function-cross-account.md)
- [permissions-layer-cross-account](./permissions-layer-cross-account.md)
- [attribute-based-access-control](./attribute-based-access-control.md)
- [attribute-based-access-control-example](./attribute-based-access-control-example.md)
- [lambda-api-permissions-ref](./lambda-api-permissions-ref.md)
