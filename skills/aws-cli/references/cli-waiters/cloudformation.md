---
source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/index.html
---

# aws cloudformation wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### change-set-create-complete

Wait until change set status is CREATE_COMPLETE. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/DescribeChangeSet)

`change-set-create-complete` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Changes`

#### Synopsis

```
  change-set-create-complete
--change-set-name <value>
[--stack-name <value>]
[--include-property-values | --no-include-property-values]
[--starting-token <value>]
[--max-items <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**To wait for a change set to finish creating**

The following `wait change-set-create-complete` example pauses and resumes only after it can confirm that the specified change set in the specified stack is ready to run.

```bash
aws cloudformation wait change-set-create-complete \
    --stack-name my-stack \
    --change-set-name my-change-set
```

This command produces no output.

For more information, see [Create a change set for a CloudFormation stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-changesets-create.html) in the *AWS CloudFormation User Guide*.

#### Output

None

### stack-create-complete

Wait until stack status is CREATE_COMPLETE. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/DescribeStacks)

`stack-create-complete` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Stacks`

#### Synopsis

```
  stack-create-complete
[--stack-name <value>]
[--starting-token <value>]
[--max-items <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**To wait for CloudFormation to finish creating a stack**

The following `wait stack-create-complete` example pauses and resumes only after it can confirm that CloudFormation has successfully created the specified stack.

```bash
aws cloudformation wait stack-create-complete \
    --stack-name "arn:aws:cloudformation:us-west-2:123456789012:stack/my-stack-1234/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
```

This command produces no output.

For more information, see [Managing AWS resources as a single unit with CloudFormation stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacks.html) in the *AWS CloudFormation User Guide*.

#### Output

None

### stack-delete-complete

Wait until stack status is DELETE_COMPLETE. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/DescribeStacks)

`stack-delete-complete` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Stacks`

#### Synopsis

```
  stack-delete-complete
[--stack-name <value>]
[--starting-token <value>]
[--max-items <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**To wait for CloudFormation to finish deleting a stack**

The following `wait stack-delete-complete` example pauses and resumes only after it can confirm that CloudFormation has deleted the specified stack.

```bash
aws cloudformation wait stack-delete-complete \
    --stack-name "arn:aws:cloudformation:us-west-2:123456789012:stack/my-stack-1234/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
```

This command produces no output.

For more information, see [Managing AWS resources as a single unit with CloudFormation stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacks.html) in the *AWS CloudFormation User Guide*.

#### Output

None

### stack-exists

Wait until 200 response is received when polling with `describe-stacks`. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 20 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/DescribeStacks)

`stack-exists` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Stacks`

#### Synopsis

```
  stack-exists
[--stack-name <value>]
[--starting-token <value>]
[--max-items <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**To wait for confirmation that a stack exists**

The following `wait stack-exists` example pauses and resumes only after it can confirm that the specified stack actually exists.

```bash
aws cloudformation wait stack-exists \
    --stack-name "arn:aws:cloudformation:us-west-2:123456789012:stack/my-stack-1234/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
```

This command produces no output.

For more information, see [Managing AWS resources as a single unit with CloudFormation stacks](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stacks.html) in the *AWS CloudFormation User Guide*.

#### Output

None

### stack-import-complete

Wait until stack status is IMPORT_COMPLETE. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/DescribeStacks)

`stack-import-complete` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Stacks`

#### Synopsis

```
  stack-import-complete
[--stack-name <value>]
[--starting-token <value>]
[--max-items <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**To wait for confirmation that resources have been imported into a stack**

The following `wait stack-import-complete` example pauses and resumes only after it can confirm that the import operation successfully completed for all resources in the stack that support resource import.

```bash
aws cloudformation wait stack-import-complete \
    --stack-name "arn:aws:cloudformation:us-west-2:123456789012:stack/my-stack-1234/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
```

This command produces no output.

For more information, see [Import AWS resources into a CloudFormation stack](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/import-resources.html) in the *AWS CloudFormation User Guide*.

#### Output

None

### stack-refactor-create-complete

Wait until the stack refactor status is CREATE_COMPLETE. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/DescribeStackRefactor)

#### Synopsis

```
  stack-refactor-create-complete
--stack-refactor-id <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### stack-refactor-execute-complete

Wait until the stack refactor status is EXECUTE_COMPLETE. It will poll every 15 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/DescribeStackRefactor)

#### Synopsis

```
  stack-refactor-execute-complete
--stack-refactor-id <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Output

None

### stack-rollback-complete

Wait until stack status is UPDATE_ROLLBACK_COMPLETE. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/DescribeStacks)

`stack-rollback-complete` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Stacks`

#### Synopsis

```
  stack-rollback-complete
[--stack-name <value>]
[--starting-token <value>]
[--max-items <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**To wait for CloudFormation to finish rolling back a stack**

The following `wait stack-rollback-complete` example pauses and resumes only after it can confirm that CloudFormation has completed a rollback operation on the specified stack.

```bash
aws cloudformation wait stack-rollback-complete \
    --stack-name "arn:aws:cloudformation:us-west-2:123456789012:stack/my-stack-1234/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
```

This command produces no output.

For more information, see [Choose how to handle failures when provisioning resources](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/stack-failure-options.html) in the *AWS CloudFormation User Guide*.

#### Output

None

### stack-update-complete

Wait until stack status is UPDATE_COMPLETE. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/DescribeStacks)

`stack-update-complete` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Stacks`

#### Synopsis

```
  stack-update-complete
[--stack-name <value>]
[--starting-token <value>]
[--max-items <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**To wait for CloudFormation to finish updating a stack**

The following `wait stack-update-complete` example pauses and resumes only after it can confirm that CloudFormation has updated the specified stack.

```bash
aws cloudformation wait stack-update-complete \
    --stack-name "arn:aws:cloudformation:us-west-2:123456789012:stack/my-stack-1234/a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
```

This command produces no output.

For more information, see [Update stacks directly](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/using-cfn-updating-stacks-direct.html) in the *AWS CloudFormation User Guide*.

#### Output

None

### type-registration-complete

Wait until type registration is COMPLETE. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 120 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/cloudformation-2010-05-15/DescribeTypeRegistration)

#### Synopsis

```
  type-registration-complete
--registration-token <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

#### Examples

**To wait for CloudFormation to register a resource type**

The following `wait type-registration-complete` example pauses and resumes only after it can confirm that CloudFormation has registered the specified resource type.

```bash
aws cloudformation wait type-registration-complete \
    --registration-token "a1b2c3d4-5678-90ab-cdef-EXAMPLE11111"
```

This command produces no output.

For more information, see [Managing extensions with the CloudFormation registry](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry.html) in the *AWS CloudFormation User Guide*.

#### Output

None

## Options / Props

### change-set-create-complete

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--change-set-name` | string | yes | The name or Amazon Resource Name (ARN) of the change set that you want to describe.<br>Constraints:<br>- min: `1`<br>- max: `1600`<br>- pattern: `[a-zA-Z][-a-zA-Z0-9]*\|arn:[-a-zA-Z0-9:/]*` |
| `--stack-name` | string | no | If you specified the name of a change set, specify the stack name or ID (ARN) of the change set you want to describe.<br>Constraints:<br>- min: `1`<br>- pattern: `([a-zA-Z][-a-zA-Z0-9]*)\|(arn:\b(aws\|aws-us-gov\|aws-cn)\b:[-a-zA-Z0-9:/._+]*)` |
| `--include-property-values` \| `--no-include-property-values` | boolean | no | If `true` , the returned changes include detailed changes in the property values. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### stack-create-complete

Adapted (not in the official docs): the IAM policy example in the `--stack-name` description is rewritten with straight quotes and a whitespace-free `NotResource` ARN so that it is valid JSON; the source rendering has typographic quotes and spaces inside the ARN.

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--stack-name` | string | no | NOTE<br>If you don’t pass a parameter to `StackName` , the API returns a response that describes all resources in the account, which can impact performance. This requires `ListStacks` and `DescribeStacks` permissions.<br>Consider using the  ListStacks API if you’re not passing a parameter to `StackName` .<br>The IAM policy below can be added to IAM policies when you want to limit resource-level permissions and avoid returning a response when no parameter is sent in the request:<br>`{ "Version": "2012-10-17", "Statement": [{ "Effect": "Deny", "Action": "cloudformation:DescribeStacks", "NotResource": "arn:aws:cloudformation:*:*:stack/*/*" }] }`<br>The name or the unique stack ID that’s associated with the stack, which aren’t always interchangeable:<br>- Running stacks: You can specify either the stack’s name or its unique stack ID.<br>- Deleted stacks: You must specify the unique stack ID. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### stack-delete-complete

Adapted (not in the official docs): the IAM policy example in the `--stack-name` description is rewritten with straight quotes and a whitespace-free `NotResource` ARN so that it is valid JSON; the source rendering has typographic quotes and spaces inside the ARN.

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--stack-name` | string | no | NOTE<br>If you don’t pass a parameter to `StackName` , the API returns a response that describes all resources in the account, which can impact performance. This requires `ListStacks` and `DescribeStacks` permissions.<br>Consider using the  ListStacks API if you’re not passing a parameter to `StackName` .<br>The IAM policy below can be added to IAM policies when you want to limit resource-level permissions and avoid returning a response when no parameter is sent in the request:<br>`{ "Version": "2012-10-17", "Statement": [{ "Effect": "Deny", "Action": "cloudformation:DescribeStacks", "NotResource": "arn:aws:cloudformation:*:*:stack/*/*" }] }`<br>The name or the unique stack ID that’s associated with the stack, which aren’t always interchangeable:<br>- Running stacks: You can specify either the stack’s name or its unique stack ID.<br>- Deleted stacks: You must specify the unique stack ID. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### stack-exists

Adapted (not in the official docs): the IAM policy example in the `--stack-name` description is rewritten with straight quotes and a whitespace-free `NotResource` ARN so that it is valid JSON; the source rendering has typographic quotes and spaces inside the ARN.

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--stack-name` | string | no | NOTE<br>If you don’t pass a parameter to `StackName` , the API returns a response that describes all resources in the account, which can impact performance. This requires `ListStacks` and `DescribeStacks` permissions.<br>Consider using the  ListStacks API if you’re not passing a parameter to `StackName` .<br>The IAM policy below can be added to IAM policies when you want to limit resource-level permissions and avoid returning a response when no parameter is sent in the request:<br>`{ "Version": "2012-10-17", "Statement": [{ "Effect": "Deny", "Action": "cloudformation:DescribeStacks", "NotResource": "arn:aws:cloudformation:*:*:stack/*/*" }] }`<br>The name or the unique stack ID that’s associated with the stack, which aren’t always interchangeable:<br>- Running stacks: You can specify either the stack’s name or its unique stack ID.<br>- Deleted stacks: You must specify the unique stack ID. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### stack-import-complete

Adapted (not in the official docs): the IAM policy example in the `--stack-name` description is rewritten with straight quotes and a whitespace-free `NotResource` ARN so that it is valid JSON; the source rendering has typographic quotes and spaces inside the ARN.

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--stack-name` | string | no | NOTE<br>If you don’t pass a parameter to `StackName` , the API returns a response that describes all resources in the account, which can impact performance. This requires `ListStacks` and `DescribeStacks` permissions.<br>Consider using the  ListStacks API if you’re not passing a parameter to `StackName` .<br>The IAM policy below can be added to IAM policies when you want to limit resource-level permissions and avoid returning a response when no parameter is sent in the request:<br>`{ "Version": "2012-10-17", "Statement": [{ "Effect": "Deny", "Action": "cloudformation:DescribeStacks", "NotResource": "arn:aws:cloudformation:*:*:stack/*/*" }] }`<br>The name or the unique stack ID that’s associated with the stack, which aren’t always interchangeable:<br>- Running stacks: You can specify either the stack’s name or its unique stack ID.<br>- Deleted stacks: You must specify the unique stack ID. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### stack-refactor-create-complete

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--stack-refactor-id` | string | yes | The ID associated with the stack refactor created from the  CreateStackRefactor action. |

### stack-refactor-execute-complete

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--stack-refactor-id` | string | yes | The ID associated with the stack refactor created from the  CreateStackRefactor action. |

### stack-rollback-complete

Adapted (not in the official docs): the IAM policy example in the `--stack-name` description is rewritten with straight quotes and a whitespace-free `NotResource` ARN so that it is valid JSON; the source rendering has typographic quotes and spaces inside the ARN.

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--stack-name` | string | no | NOTE<br>If you don’t pass a parameter to `StackName` , the API returns a response that describes all resources in the account, which can impact performance. This requires `ListStacks` and `DescribeStacks` permissions.<br>Consider using the  ListStacks API if you’re not passing a parameter to `StackName` .<br>The IAM policy below can be added to IAM policies when you want to limit resource-level permissions and avoid returning a response when no parameter is sent in the request:<br>`{ "Version": "2012-10-17", "Statement": [{ "Effect": "Deny", "Action": "cloudformation:DescribeStacks", "NotResource": "arn:aws:cloudformation:*:*:stack/*/*" }] }`<br>The name or the unique stack ID that’s associated with the stack, which aren’t always interchangeable:<br>- Running stacks: You can specify either the stack’s name or its unique stack ID.<br>- Deleted stacks: You must specify the unique stack ID. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### stack-update-complete

Adapted (not in the official docs): the IAM policy example in the `--stack-name` description is rewritten with straight quotes and a whitespace-free `NotResource` ARN so that it is valid JSON; the source rendering has typographic quotes and spaces inside the ARN.

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--stack-name` | string | no | NOTE<br>If you don’t pass a parameter to `StackName` , the API returns a response that describes all resources in the account, which can impact performance. This requires `ListStacks` and `DescribeStacks` permissions.<br>Consider using the  ListStacks API if you’re not passing a parameter to `StackName` .<br>The IAM policy below can be added to IAM policies when you want to limit resource-level permissions and avoid returning a response when no parameter is sent in the request:<br>`{ "Version": "2012-10-17", "Statement": [{ "Effect": "Deny", "Action": "cloudformation:DescribeStacks", "NotResource": "arn:aws:cloudformation:*:*:stack/*/*" }] }`<br>The name or the unique stack ID that’s associated with the stack, which aren’t always interchangeable:<br>- Running stacks: You can specify either the stack’s name or its unique stack ID.<br>- Deleted stacks: You must specify the unique stack ID. |
| `--starting-token` | string | no | A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |
| `--max-items` | integer | no | The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.<br>For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* . |

### type-registration-complete

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--registration-token` | string | yes | The identifier for this registration request.<br>This registration token is generated by CloudFormation when you initiate a registration request using  RegisterType .<br>Constraints:<br>- min: `1`<br>- max: `128`<br>- pattern: `[a-zA-Z0-9][-a-zA-Z0-9]*` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/change-set-create-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/change-set-create-complete.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-create-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-create-complete.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-delete-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-delete-complete.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-exists.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-exists.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-import-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-import-complete.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-refactor-create-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-refactor-create-complete.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-refactor-execute-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-refactor-execute-complete.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-rollback-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-rollback-complete.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-update-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/stack-update-complete.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/type-registration-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/cloudformation/wait/type-registration-complete.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/cloudformation/2010-05-15/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

- Adapted from the official docs: the IAM policy example in the `--stack-name` description of the stack waiters is rewritten with straight quotes and a whitespace-free `NotResource` ARN (`arn:aws:cloudformation:*:*:stack/*/*`) so that it is valid JSON.

## Related

- [cli-waiters](./README.md)
