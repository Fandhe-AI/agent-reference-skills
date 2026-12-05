---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-test.html
---

# test

## Signature / Usage

### Description

Performs contract tests on the handlers of an extension type.

### Synopsis

```sh
$ cfn test
    [--endpoint <value>]
    [--function-name <value>]
    [--region <value>]
    [--role-arn <value>]
    [-- -k <value>]
    [-- --tb=<value>]
    [--enforce-timeout <value>]
```

### Options

`--endpoint <value>`

The endpoint at which the type can be invoked. Alternately, you can also specify an actual Lambda endpoint and function name in your AWS account.

Default: `http://127.0.0.1:3001`

`--function-name <value>`

The logical Lambda function name in the AWS SAM template. Alternately, you can also specify an actual Lambda endpoint and function name in your AWS account.

Default: `TestEntrypoint`

`--region <value>`

The region to use for temporary credentials.

Default: `us-east-1`

`--role-arn <value>`

The Amazon Resource Name (ARN) of the IAM execution role for the contract tests to assume and use when performing operations.

If you don't specify an execution role, the contract tests use the environment credentials or the credentials specified in the [Boto 3 credentials chain](https://boto3.amazonaws.com/v1/documentation/api/latest/guide/configuration.html).

`-- -k <value>`

Runs a single unit test. For more information, see [Using `-k expr` to select tests based on their name](https://doc.pytest.org/en/latest/example/markers.html#using-k-expr-to-select-tests-based-on-their-name) from the `pytest` documentation.

`-- --tb=<value>`

*Default*: `auto`

The following are valid values for the traceback. For more information, see [Modifying Python traceback printing](https://docs.pytest.org/en/6.2.x/usage.html#modifying-python-traceback-printing) from the `pytest` documentation.
- *auto* – `long` tracebacks for the first and last entry, but `short` tracebacks for all other entries.
- *long* – exhaustive and informative traceback formatting.
- *short* – shorter traceback format.
- *line* – only one line per failure.
- *native* – standard library formatting.
- *no* – no traceback.

`--enforce-timeout <value>`

The value specified is the new timeout threshold for the `read` and `list` handlers. The new threshold for the `create`, `update`, and `delete` handlers is double the value specified.

### Examples

The following command performs contract tests on the handlers of the extension type.

```sh
$ cfn test
```

The following command runs one contract test at a time.

```sh
$ cfn test -- -k {{test-name}}
```

The following command increases the timeout time when running contract tests.

```sh
$ cfn test --enforce-timeout {{60}}
```

The following command combines the contract test and timeout time.

```sh
$ cfn test --enforce-timeout 60 -- -k {{test-name}}
```

The following command starts a Lambda service and uses the test command to perform contract tests.

```sh
$ sam local start-lambda
$ cfn test -v --enforce-timeout 90
```

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-test.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-test.md; retrieved 2026-12-02; guide Document history latest entry 2023-12-08)
- Layout: the source page gives these as a definition list, not a table, so they are kept verbatim in the source form under `### Options` in `## Signature / Usage`; `## Options / Props` is used only for tables that the source page itself contains (rule of issue #1636: "Options / Props: reference tables ... Markdown tables only").
- Corrected from the official docs: the source says "Sets the read and list timeout to 60 seconds and the create, update, and delete handler timeouts to 120 seconds."; https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-troubleshooting.html (retrieved 2026-12-02) shows "The value specified is the new timeout threshold for the `read` and `list` handlers. The new threshold for the `create`, `update`, and `delete` handlers is double the value specified." The examples on this page also pass `60` and `90` as the value.
- Corrected from the official docs: the source says "http://127.0.0.1.3001"; https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-test.html (retrieved 2026-12-02) shows, for the `--endpoint` default, `sam local start-lambda` "Running on http://127.0.0.1:3001/", and the CloudFormation CLI v0.2.41 source (commit 232d2983fcba15ff8f7da026c116efa51f5ae486, `src/rpdk/core/test.py`) sets `DEFAULT_ENDPOINT = "http://127.0.0.1:3001"`. The host and port are separated by `:`.
- The `{{...}}` markers in the code blocks are placeholders from the source (values to replace), so the blocks are not valid as written until the markers are replaced.

## Related

- [extensions](./README.md)
- [invoke](./resource-type-cli-invoke.md)
