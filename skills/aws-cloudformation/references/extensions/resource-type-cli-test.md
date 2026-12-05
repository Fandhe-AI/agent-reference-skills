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

## Options / Props

| Name | Description | Default |
| --- | --- | --- |
| `--endpoint <value>` | The endpoint at which the type can be invoked. Alternately, you can also specify an actual Lambda endpoint and function name in your AWS account. | `http://127.0.0.1.3001` |
| `--function-name <value>` | The logical Lambda function name in the AWS SAM template. Alternately, you can also specify an actual Lambda endpoint and function name in your AWS account. | `TestEntrypoint` |
| `--region <value>` | The region to use for temporary credentials. | `us-east-1` |
| `--role-arn <value>` | The Amazon Resource Name (ARN) of the IAM execution role for the contract tests to assume and use when performing operations.<br>If you don't specify an execution role, the contract tests use the environment credentials or the credentials specified in the [Boto 3 credentials chain](https://boto3.amazonaws.com/v1/documentation/api/latest/guide/configuration.html). | — |
| `-- -k <value>` | Runs a single unit test. For more information, see [Using `-k expr` to select tests based on their name](https://doc.pytest.org/en/latest/example/markers.html#using-k-expr-to-select-tests-based-on-their-name) from the `pytest` documentation. | — |
| `-- --tb=<value>` | The following are valid values for the traceback. For more information, see [Modifying Python traceback printing](https://docs.pytest.org/en/6.2.x/usage.html#modifying-python-traceback-printing) from the `pytest` documentation.<br>- *auto* – `long` tracebacks for the first and last entry, but `short` tracebacks for all other entries.<br>- *long* – exhaustive and informative traceback formatting.<br>- *short* – shorter traceback format.<br>- *line* – only one line per failure.<br>- *native* – standard library formatting.<br>- *no* – no traceback. | `auto` |
| `--enforce-timeout <value>` | Sets the timeout threshold, in seconds, for the read and list handlers to the specified value. The create, update, and delete handler thresholds are double that value (for example, `--enforce-timeout 60` gives 60 seconds for read and list and 120 seconds for create, update, and delete). | — |

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-test.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-test.md; retrieved 2026-12-02; guide Document history latest entry 2023-12-08)
- Corrected from the official docs: the source describes `--enforce-timeout <value>` as fixed 60 and 120 second timeouts, which contradicts the examples on this page (`60` and `90`) and the troubleshooting page (the value is the read and list threshold, and create, update, and delete use double the value); the description follows the argument-dependent behavior.
- The `{{...}}` markers in the code blocks are placeholders from the source (values to replace), so the blocks are not valid as written until the markers are replaced.

## Related

- [extensions](./README.md)
- [invoke](./resource-type-cli-invoke.md)
