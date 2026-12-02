---
source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/wait/index.html
---

# aws bedrock-agentcore-control wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### memory-created

Wait until JMESPath query memory.status returns ACTIVE when polling with `get-memory`. It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/bedrock-agentcore-control-2023-06-05/GetMemory)

#### Synopsis

```
  memory-created
--memory-id <value>
[--view <value>]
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

### policy-active

Wait until a Policy is active It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 24 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/bedrock-agentcore-control-2023-06-05/GetPolicy)

#### Synopsis

```
  policy-active
--policy-engine-id <value>
--policy-id <value>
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

### policy-deleted

Wait until a Policy is deleted It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/bedrock-agentcore-control-2023-06-05/GetPolicy)

#### Synopsis

```
  policy-deleted
--policy-engine-id <value>
--policy-id <value>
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

### policy-engine-active

Wait until a PolicyEngine is active It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 24 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/bedrock-agentcore-control-2023-06-05/GetPolicyEngine)

#### Synopsis

```
  policy-engine-active
--policy-engine-id <value>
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

### policy-engine-deleted

Wait until a PolicyEngine is deleted It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/bedrock-agentcore-control-2023-06-05/GetPolicyEngine)

#### Synopsis

```
  policy-engine-deleted
--policy-engine-id <value>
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

### policy-generation-completed

Wait until policy generation is completed It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 24 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/bedrock-agentcore-control-2023-06-05/GetPolicyGeneration)

#### Synopsis

```
  policy-generation-completed
--policy-generation-id <value>
--policy-engine-id <value>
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

## Options / Props

### memory-created

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--memory-id` | string | yes | The unique identifier of the memory to retrieve.<br>Constraints:<br>- min: `12`<br>- pattern: `[a-zA-Z][a-zA-Z0-9-_]{0,99}-[a-zA-Z0-9]{10}` |
| `--view` | string | no | The level of detail to return for the memory.<br>Possible values:<br>- `full`<br>- `without_decryption` |

### policy-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--policy-engine-id` | string | yes | The identifier of the policy engine that manages the policy to be retrieved.<br>Constraints:<br>- min: `12`<br>- max: `59`<br>- pattern: `[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}` |
| `--policy-id` | string | yes | The unique identifier of the policy to be retrieved. This must be a valid policy ID that exists within the specified policy engine.<br>Constraints:<br>- min: `12`<br>- max: `59`<br>- pattern: `[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}` |

### policy-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--policy-engine-id` | string | yes | The identifier of the policy engine that manages the policy to be retrieved.<br>Constraints:<br>- min: `12`<br>- max: `59`<br>- pattern: `[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}` |
| `--policy-id` | string | yes | The unique identifier of the policy to be retrieved. This must be a valid policy ID that exists within the specified policy engine.<br>Constraints:<br>- min: `12`<br>- max: `59`<br>- pattern: `[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}` |

### policy-engine-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--policy-engine-id` | string | yes | The unique identifier of the policy engine to be retrieved. This must be a valid policy engine ID that exists within the account.<br>Constraints:<br>- min: `12`<br>- max: `59`<br>- pattern: `[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}` |

### policy-engine-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--policy-engine-id` | string | yes | The unique identifier of the policy engine to be retrieved. This must be a valid policy engine ID that exists within the account.<br>Constraints:<br>- min: `12`<br>- max: `59`<br>- pattern: `[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}` |

### policy-generation-completed

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--policy-generation-id` | string | yes | The unique identifier of the policy generation request to be retrieved. This must be a valid generation ID from a previous [StartPolicyGeneration](https://docs.aws.amazon.com/bedrock-agentcore-control/latest/APIReference/API_StartPolicyGeneration.html) call.<br>Constraints:<br>- min: `12`<br>- max: `59`<br>- pattern: `[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}` |
| `--policy-engine-id` | string | yes | The identifier of the policy engine associated with the policy generation request. This provides the context for the generation operation and schema validation.<br>Constraints:<br>- min: `12`<br>- max: `59`<br>- pattern: `[A-Za-z][A-Za-z0-9_]*-[a-z0-9_]{10}` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/wait/memory-created.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/wait/memory-created.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/wait/policy-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/wait/policy-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/wait/policy-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/wait/policy-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/wait/policy-engine-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/wait/policy-engine-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/wait/policy-engine-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/wait/policy-engine-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/wait/policy-generation-completed.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/bedrock-agentcore-control/wait/policy-generation-completed.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/bedrock-agentcore-control/2023-06-05/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
