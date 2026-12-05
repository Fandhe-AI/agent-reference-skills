---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-invoke.html
---

# invoke

## Signature / Usage

### Description

Performs contract tests on the specified handler of an extension type.

### Synopsis

```sh
$ cfn invoke
    [--endpoint <value>]
    [--function-name <value>]
    [--region <value>]
    [--max-reinvoke <value>]
    action
    request
```

## Options / Props

| Name | Description | Default |
| --- | --- | --- |
| `--endpoint <value>` | The endpoint at which the type can be invoked. Alternately, you can also specify an actual Lambda endpoint and function name in your AWS account. | `http://127.0.0.1.3001` |
| `--function-name <value>` | The logical Lambda function name in the AWS SAM template. Alternately, you can also specify an actual Lambda endpoint and function name in your AWS account. | `TypeFunction` |
| `--region <value>` | The region to configure the client to interact with. | `us-east-1` |
| `--max-reinvoke <value>` | Maximum number of `IN_PROGRESS` re-invocations allowed before exiting. If not specified, will continue to re-invoke until terminal status is reached. | — |
| `action` | Which single handler to invoke.<br>Values: `CREATE` \\| `READ` \\| `UPDATE` \\| `DELETE` \\| `LIST` | — |
| `request` | File path to a JSON file containing the request with which to invoke the function. | — |

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-invoke.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-invoke.md; retrieved 2026-12-02; guide Document history latest entry 2023-12-08)

## Related

- [extensions](./README.md)
- [validate](./resource-type-cli-validate.md)
- [test](./resource-type-cli-test.md)
