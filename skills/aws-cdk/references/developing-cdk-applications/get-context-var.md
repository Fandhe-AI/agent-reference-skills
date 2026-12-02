---
source: https://docs.aws.amazon.com/cdk/v2/guide/get-context-var.html
---

# Save and retrieve context variable values

## Signature / Usage

You can specify context variables with the AWS Cloud Development Kit (AWS CDK) CLI or in the `cdk.json` file. Then, use the `TryGetContext` method to retrieve values.

### Specify context variables

You can specify a context variable either as part of an AWS CDK CLI command, or in `cdk.json`.

To create a command line context variable, use the `--context` (`-c`) option, as shown in the following example.

```
cdk synth -c bucket_name=mygroovybucket
```

To specify the same context variable and value in the `cdk.json` file, use the following code.

```json
{
  "context": {
    "bucket_name": "myotherbucket"
  }
}
```

If you specify a context variable using both the AWS CDK CLI and `cdk.json` file, the AWS CDK CLI value takes precedence.

### Retrieve context variable values

To get the value of a context variable in your app, use the `TryGetContext` method in the context of a construct. (That is, when `this`, or `self` in Python, is an instance of some construct.)

In this example, we retrieve the value of the `bucket_name` context variable. If the requested value is not defined, `TryGetContext` returns `undefined` (`None` in Python; `null` in Java and C\#; `nil` in Go) rather than raising an exception.

**Example**

```javascript
const bucket_name = this.node.tryGetContext('bucket_name');
```

```python
bucket_name = self.node.try_get_context("bucket_name")
```

Outside the context of a construct, you can access the context variable from the app object, like this.

**Example**

```javascript
const app = new cdk.App();
const bucket_name = app.node.tryGetContext('bucket_name')
```

```javascript
const app = new cdk.App();
const bucket_name = app.node.tryGetContext('bucket_name');
```

```python
app = cdk.App()
bucket_name = app.node.try_get_context("bucket_name")
```

For more details on working with context variables, see [Context values and the AWS CDK](https://docs.aws.amazon.com/cdk/v2/guide/context.html).

## Notes

- Source: https://docs.aws.amazon.com/cdk/v2/guide/get-context-var.html (Markdown twin https://docs.aws.amazon.com/cdk/v2/guide/get-context-var.md; retrieved 2026-12-02; guide Document history latest entry 2026-10-10)
- Dropped languages: csharp, java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- The Markdown twin flattened the language tabs into consecutive unlabeled blocks. Only the blocks for JavaScript / TypeScript, Python and shell were kept; the blocks of the dropped languages and their one-line labels or prose were omitted.

## Related

- [developing-cdk-applications](./README.md)
- [Configure environments to use with the AWS CDK](./configure-env.md)
- [Customize constructs from the AWS Construct Library](./cfn-layer.md)
- [Define permissions for L2 constructs with the AWS CDK](./define-iam-l2.md)
- [AWS CDK validation at synthesis time](./policy-validation-synthesis.md)
- [Configure constructs with CDK Blueprints](./blueprints.md)
- [Testing AWS CDK applications](./testing.md)
- [Get a value from an environment variable](./get-env-var.md)
- [Use CloudFormation parameters to get a CloudFormation value](./get-cfn-param.md)
- [Import an existing AWS CloudFormation template](./use-cfn-template.md)
- [Get a value from the Systems Manager Parameter Store](./get-ssm-value.md)
- [Get a value from AWS Secrets Manager](./get-secrets-manager-value.md)
- [Set a CloudWatch alarm](./how-to-set-cw-alarm.md)
- [Use resources from the AWS CloudFormation Public Registry](./use-cfn-public-registry.md)
- [Best practices for developing and deploying cloud infrastructure with the AWS CDK](./best-practices.md)
- [Context values and the AWS CDK](../core-concepts/context.md)
