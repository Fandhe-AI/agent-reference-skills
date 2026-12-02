---
source: https://docs.aws.amazon.com/cli/latest/reference/credentialbroker-control/wait/index.html
---

# aws credentialbroker-control wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### credential-provider-deleted

Poll until an async delete removes the provider. It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/credentialbroker-control-2026-09-30/GetCredentialProvider)

#### Synopsis

```
  credential-provider-deleted
--credential-provider-pool-identifier <value>
--credential-provider-identifier <value>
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

### credential-provider-pool-deleted

Poll until an async delete removes the pool. It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/credentialbroker-control-2026-09-30/GetCredentialProviderPool)

#### Synopsis

```
  credential-provider-pool-deleted
--credential-provider-pool-identifier <value>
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

### credential-provider-pool-ready

Poll until an async create or update reaches a terminal lifecycle state. It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/credentialbroker-control-2026-09-30/GetCredentialProviderPool)

#### Synopsis

```
  credential-provider-pool-ready
--credential-provider-pool-identifier <value>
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

### credential-provider-ready

Poll until an async create or update reaches a terminal lifecycle state. It will poll every 2 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/credentialbroker-control-2026-09-30/GetCredentialProvider)

#### Synopsis

```
  credential-provider-ready
--credential-provider-pool-identifier <value>
--credential-provider-identifier <value>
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

### credential-provider-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--credential-provider-pool-identifier` | string | yes | Identifies a credential provider pool. Accepts either the pool’s ARN or its service-generated ID; both refer to the same pool.<br>Constraints:<br>- min: `1`<br>- max: `256`<br>- pattern: `(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}\|[a-z0-9]{1,64})` |
| `--credential-provider-identifier` | string | yes | Identifies a credential provider. Accepts either the provider’s ARN or its service-generated ID; both refer to the same provider.<br>Constraints:<br>- min: `1`<br>- max: `256`<br>- pattern: `(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}\|[a-z0-9]{1,64})` |

### credential-provider-pool-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--credential-provider-pool-identifier` | string | yes | Identifies a credential provider pool. Accepts either the pool’s ARN or its service-generated ID; both refer to the same pool.<br>Constraints:<br>- min: `1`<br>- max: `256`<br>- pattern: `(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}\|[a-z0-9]{1,64})` |

### credential-provider-pool-ready

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--credential-provider-pool-identifier` | string | yes | Identifies a credential provider pool. Accepts either the pool’s ARN or its service-generated ID; both refer to the same pool.<br>Constraints:<br>- min: `1`<br>- max: `256`<br>- pattern: `(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}\|[a-z0-9]{1,64})` |

### credential-provider-ready

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--credential-provider-pool-identifier` | string | yes | Identifies a credential provider pool. Accepts either the pool’s ARN or its service-generated ID; both refer to the same pool.<br>Constraints:<br>- min: `1`<br>- max: `256`<br>- pattern: `(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}\|[a-z0-9]{1,64})` |
| `--credential-provider-identifier` | string | yes | Identifies a credential provider. Accepts either the provider’s ARN or its service-generated ID; both refer to the same provider.<br>Constraints:<br>- min: `1`<br>- max: `256`<br>- pattern: `(arn:aws(?:-cn\|-us-gov)?:credentialbroker:[a-z0-9-]+:[0-9]{12}:credentialproviderpool/[a-z0-9]{1,64}/credentialprovider/[a-z0-9]{1,64}\|[a-z0-9]{1,64})` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/credentialbroker-control/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/credentialbroker-control/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/credentialbroker-control/wait/credential-provider-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/credentialbroker-control/wait/credential-provider-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/credentialbroker-control/wait/credential-provider-pool-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/credentialbroker-control/wait/credential-provider-pool-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/credentialbroker-control/wait/credential-provider-pool-ready.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/credentialbroker-control/wait/credential-provider-pool-ready.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/credentialbroker-control/wait/credential-provider-ready.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/credentialbroker-control/wait/credential-provider-ready.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/credentialbroker-control/2026-09-30/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
