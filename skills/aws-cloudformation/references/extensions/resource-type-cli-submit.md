---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-submit.html
---

# submit

## Signature / Usage

### Description

Registers the extension with CloudFormation, in the specified region. Registering a extension makes it available for use in CloudFormation operations.

Registering includes:

- Validating the resource schema.
- Packaging up the resource project files and uploading them to CloudFormation.

  This includes the source code for your resource handlers. These resource handlers run within the CloudFormation account.
- Determining which handlers have been specified for the resource, and running the appropriate contract tests.
- Uploading the resource handlers as functions that CloudFormation calls at the appropriate times in a resource's lifecycle.
- Returning a *registration token* that you can use with the [DescribeTypeRegistration](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DescribeTypeRegistration.html) action to track the status of the registration request.

> [!NOTE]
> The user registering the extension must be able to access the schema handler package in the Amazon S3 bucket. That is, the user needs to have [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html) permissions for the schema handler package. For more information, see [Actions, Resources, and Condition Keys for Amazon S3](https://docs.aws.amazon.com/IAM/latest/UserGuide/list_amazons3.html) in the *AWS Identity and Access Management User Guide*.

### Synopsis

```sh
$ cfn submit
    [--dry-run]
    [--endpoint-url <value>]
    [--region <value>]
    [--role-arn <value>]
    [--no-role]
    [--set-default]
```

### Examples

The following command builds and packages your extension project without registering it.

```sh
$ cfn submit --dry-run
```

The following command registers your extension.

```sh
$ cfn submit --set-default
```

The following command registers your extension in the us-west-2 region.

```sh
$ cfn submit --region us-west-2
```

### Output

Extension registration is an asynchronous operation. You can use the supplied registration token to track the progress of your extension registration request using the [DescribeTypeRegistration](https://docs.aws.amazon.com/AWSCloudFormation/latest/APIReference/API_DescribeTypeRegistration.html) operation of the CloudFormation API.

```json
{‘ProgressStatus’: ‘COMPLETE’}
```

## Options / Props

### Options

| Name | Description |
| --- | --- |
| `--dry-run` | Validate the schema and package up the project files, but doesn't register the extension with CloudFormation. |
| `--endpoint-url <value>` | The CloudFormation endpoint to use. |
| `--region <value>` | The AWS Region in which to register the extension. If no region is specified, the extension is registered in the default region. |
| `--role-arn <value>` | A specific IAM role to use when invoking handler operations.<br>If you don't specify an IAM role, the CloudFormation CLI attempts to create or update an execution role based on the execution role template derived from the extension type's schema, and then passes this execution role to CloudFormation. For more information, see [Accessing AWS APIs from a Resource Type](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-develop.html#resource-type-develop-executionrole).<br>You can't specify both `--role-arn` and `--no-role` arguments. |
| `--no-role` | Prevent the CloudFormation CLI from passing an execution role to CloudFormation.<br>If your resource type calls AWS APIs in any of its handlers, you must either specify a role Amazon Resource Name (ARN), or have the CloudFormation CLI create or update an execution role and pass that execution role to CloudFormation. For more information, see [Accessing AWS APIs from a Resource Type](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-develop.html#resource-type-develop-executionrole).<br>You can't specify both `--role-arn` and `--no-role` arguments. |
| `--set-default` | Upon successful registration of the type version, sets the current type version as the default version. |

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-submit.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-submit.md; retrieved 2026-12-02; guide Document history latest entry 2023-12-08)
- Source inconsistency: the source says registering includes "running the appropriate contract tests" without a condition; the page https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-test.html (retrieved 2026-12-02) says that contract tests are only run during private type registration if the type name includes one of the namespaces `aws`, `amzn`, `alexa`, `amazon`, `awsquickstart`, and also states a v2 contract-test requirement for newly registered types, without reconciling the two (see [test](./resource-type-test.md)). Confirm the current behavior against the official pages before relying on either.
- The Output example is shown as in the source: it uses typographic quotes and is tagged `json`, so it is not valid JSON as written. The actual CLI output format is not stated on this page.

## Related

- [extensions](./README.md)
- [Registering extensions](./resource-type-register.md)
- [generate](./resource-type-cli-generate.md)
- [test](./resource-type-cli-test.md)
