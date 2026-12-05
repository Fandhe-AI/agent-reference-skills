---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-invoke.html
---

# invoke

## Signature / Usage

### Description

Use the `invoke` command to test a single handler.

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

### Options

`--endpoint <value>`

The endpoint at which the type can be invoked. Alternately, you can also specify an actual Lambda endpoint and function name in your AWS account.

Default: `http://127.0.0.1:3001`

`--function-name <value>`

The logical Lambda function name in the AWS SAM template. Alternately, you can also specify an actual Lambda endpoint and function name in your AWS account.

Default: `TypeFunction`

`--region <value>`

The region to configure the client to interact with.

Default: `us-east-1`

`--max-reinvoke <value>`

Maximum number of `IN_PROGRESS` re-invocations allowed before exiting. If not specified, will continue to re-invoke until terminal status is reached.

`action`

Which single handler to invoke.

Values: `CREATE` \| `READ` \| `UPDATE` \| `DELETE` \| `LIST`

`request`

File path to a JSON file containing the request with which to invoke the function.

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-invoke.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-cli-invoke.md; retrieved 2026-12-02; guide Document history latest entry 2023-12-08)
- Layout: the source page gives these as a definition list, not a table, so they are kept verbatim in the source form under `### Options` in `## Signature / Usage`; `## Options / Props` is used only for tables that the source page itself contains (rule of issue #1636: "Options / Props: reference tables ... Markdown tables only").
- Corrected from the official docs: the source says "Performs contract tests on the specified handler of an extension type."; https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-types.html (retrieved 2026-12-02) shows "Use the `invoke` command to test a single handler." and "Use the `test` command to run the entire suite of resource contract tests locally", and the `action` option on this page is "Which single handler to invoke." `cfn invoke` sends one request to one handler and does not run the contract tests; to check the handlers against the handler contract, use `cfn test` (see [test](./resource-type-cli-test.md)).
- Corrected from the official docs: the source says "http://127.0.0.1.3001"; https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-test.html (retrieved 2026-12-02) shows, for the `--endpoint` default, `sam local start-lambda` "Running on http://127.0.0.1:3001/", and the CloudFormation CLI v0.2.41 source (commit 232d2983fcba15ff8f7da026c116efa51f5ae486, `src/rpdk/core/test.py`, used by `invoke`) sets `DEFAULT_ENDPOINT = "http://127.0.0.1:3001"`. The host and port are separated by `:`.

## Related

- [extensions](./README.md)
- [validate](./resource-type-cli-validate.md)
- [test](./resource-type-cli-test.md)
