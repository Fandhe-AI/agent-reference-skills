---
source: https://docs.aws.amazon.com/lambda/latest/dg/config-codesigning-policies.html
---

# Configuring IAM policies for Lambda code signing configurations

## Signature / Usage

To grant permission for a user to access Lambda code signing API operations, attach one or more policy statements to the user policy. For more information about user policies, see [Identity-based IAM policies for Lambda](https://docs.aws.amazon.com/lambda/latest/dg/access-control-identity-based.html).

The following example policy statement grants permission to create, update, and retrieve code signing configurations.

### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": [
          "lambda:CreateCodeSigningConfig",
          "lambda:UpdateCodeSigningConfig",
          "lambda:GetCodeSigningConfig"
        ],
      "Resource": "*" 
    }
  ]
}
```

Administrators can use the `CodeSigningConfigArn` condition key to specify the code signing configurations that developers must use to create or update your functions.

The following example policy statement grants permission to create a function. The policy statement includes a `lambda:CodeSigningConfigArn` condition to specify the allowed code signing configuration. Lambda blocks `CreateFunction` API requests if the [CodeSigningConfigArn](https://docs.aws.amazon.com/lambda/latest/api/API_CreateFunction.html#lambda-CreateFunction-request-CodeSigningConfigArn) parameter is missing or does not match the value in the condition.

### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "AllowReferencingCodeSigningConfig",
      "Effect": "Allow",
      "Action": [
        "lambda:CreateFunction"
      ],
      "Resource": "*",
      "Condition": {
        "StringEquals": {
          "lambda:CodeSigningConfigArn": "arn:aws:lambda:us-east-1:{{111122223333}}:code-signing-config:csc-0d4518bd353a0a7c6"
        }
      }
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/lambda/latest/dg/config-codesigning-policies.html (Markdown twin https://docs.aws.amazon.com/lambda/latest/dg/config-codesigning-policies.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- The `"Resource": "*"` in both example policies is the wildcard of the source examples. In the Lambda IAM actions reference of this skill (`iam-actions/lambda.md`), `lambda:CreateCodeSigningConfig` lists no resource type, `lambda:UpdateCodeSigningConfig` and `lambda:GetCodeSigningConfig` list the code signing config resource type, and `lambda:CreateFunction` lists the function resource type with `lambda:CodeSigningConfigArn` as a condition key (the condition that the second example uses).

## Related

- [security-governance-and-compliance](./README.md)
- [configuration-codesigning-create](./configuration-codesigning-create.md)
- [tags-csc](./tags-csc.md)
