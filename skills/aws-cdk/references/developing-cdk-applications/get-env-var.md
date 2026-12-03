---
source: https://docs.aws.amazon.com/cdk/v2/guide/get-env-var.html
---

# Get a value from an environment variable

## Signature / Usage

To get the value of an environment variable, use code like the following. This code gets the value of the environment variable `amzn-s3-demo-bucket`.

**Example**

Adapted (not in the official docs): `process.env.amzn-s3-demo-bucket` is parsed as a subtraction in JavaScript, so the property is read with bracket notation; the two declarations are renamed so they do not redeclare the same variable.

```javascript
// Sets bucket_name to undefined if environment variable not set
var bucket_name = process.env["amzn-s3-demo-bucket"];

// Sets bucket_name to a default if env var doesn't exist
var bucket_name_with_default = process.env["amzn-s3-demo-bucket"] || "DefaultName";
```

```python
import os

# Raises KeyError if environment variable doesn't exist
bucket_name = os.environ["amzn-s3-demo-bucket"]

# Sets bucket_name to None if environment variable doesn't exist
bucket_name = os.getenv("amzn-s3-demo-bucket")

# Sets bucket_name to a default if env var doesn't exist
bucket_name = os.getenv("amzn-s3-demo-bucket", "DefaultName")
```

### Common Tasks

This section contains examples of common tasks that developers of the AWS Cloud Development Kit (AWS CDK) might need to perform.

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/get-env-var.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/get-env-var.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Source: https://docs.aws.amazon.com/cdk/v2/guide/common-tasks.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/common-tasks.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10): merged as "Common Tasks" (decision 2026-12-02).
- Dropped languages: csharp, java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The Markdown twin flattened the language tabs into consecutive unlabeled blocks. Only the blocks for JavaScript / TypeScript, Python and shell were kept; the blocks of the dropped languages and their one-line labels or prose were omitted.
- Corrected from the official docs: `process.env.amzn-s3-demo-bucket` is parsed as the subtraction `process.env.amzn - s3 - demo - bucket` in JavaScript and throws a ReferenceError, so the property is read as `process.env["amzn-s3-demo-bucket"]`; the second declaration is renamed `bucket_name_with_default` so the two statements can run together. The Python block is unchanged.

## Related

- [developing-cdk-applications](./README.md)
- [Configure environments to use with the AWS CDK](./configure-env.md)
- [Customize constructs from the AWS Construct Library](./cfn-layer.md)
- [Define permissions for L2 constructs with the AWS CDK](./define-iam-l2.md)
- [AWS CDK validation at synthesis time](./policy-validation-synthesis.md)
- [Configure constructs with CDK Blueprints](./blueprints.md)
- [Testing AWS CDK applications](./testing.md)
- [Use CloudFormation parameters to get a CloudFormation value](./get-cfn-param.md)
- [Import an existing AWS CloudFormation template](./use-cfn-template.md)
- [Get a value from the Systems Manager Parameter Store](./get-ssm-value.md)
- [Get a value from AWS Secrets Manager](./get-secrets-manager-value.md)
- [Set a CloudWatch alarm](./how-to-set-cw-alarm.md)
- [Save and retrieve context variable values](./get-context-var.md)
- [Use resources from the AWS CloudFormation Public Registry](./use-cfn-public-registry.md)
- [Best practices for developing and deploying cloud infrastructure with the AWS CDK](./best-practices.md)
- [Environments for the AWS CDK](../core-concepts/environments.md)
