---
source: https://docs.aws.amazon.com/cli/latest/reference/acm/wait/index.html
---

# aws acm wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### acme-domain-validation-deleted

Wait until an ACME domain validation has been deleted. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/acm-2015-12-08/DescribeAcmeDomainValidation)

#### Synopsis

```
  acme-domain-validation-deleted
--acme-domain-validation-arn <value>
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

### acme-domain-validation-validated

Wait until an ACME domain validation reaches a terminal validation state. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/acm-2015-12-08/DescribeAcmeDomainValidation)

#### Synopsis

```
  acme-domain-validation-validated
--acme-domain-validation-arn <value>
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

### acme-endpoint-active

Wait until an ACME endpoint has finished provisioning and is ACTIVE. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/acm-2015-12-08/DescribeAcmeEndpoint)

#### Synopsis

```
  acme-endpoint-active
--acme-endpoint-arn <value>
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

### acme-endpoint-deleted

Wait until an ACME endpoint has been deleted. It will poll every 5 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/acm-2015-12-08/DescribeAcmeEndpoint)

#### Synopsis

```
  acme-endpoint-deleted
--acme-endpoint-arn <value>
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

### certificate-validated

Wait until JMESPath query Certificate.DomainValidationOptions[].ValidationStatus returns SUCCESS for all elements when polling with `describe-certificate`. It will poll every 60 seconds until a successful state has been reached. This will exit with a return code of 255 after 5 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/acm-2015-12-08/DescribeCertificate)

#### Synopsis

```
  certificate-validated
--certificate-arn <value>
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

### acme-domain-validation-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--acme-domain-validation-arn` | string | yes | The Amazon Resource Name (ARN) of the ACME domain validation.<br>Constraints:<br>- min: `1`<br>- max: `200`<br>- pattern: `arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-domain-validation/[a-zA-Z0-9-]+` |

### acme-domain-validation-validated

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--acme-domain-validation-arn` | string | yes | The Amazon Resource Name (ARN) of the ACME domain validation.<br>Constraints:<br>- min: `1`<br>- max: `200`<br>- pattern: `arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+/acme-domain-validation/[a-zA-Z0-9-]+` |

### acme-endpoint-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--acme-endpoint-arn` | string | yes | The Amazon Resource Name (ARN) of the ACME endpoint.<br>Constraints:<br>- min: `1`<br>- max: `200`<br>- pattern: `arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+` |

### acme-endpoint-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--acme-endpoint-arn` | string | yes | The Amazon Resource Name (ARN) of the ACME endpoint.<br>Constraints:<br>- min: `1`<br>- max: `200`<br>- pattern: `arn:aws[a-z-]*:acm:[a-z0-9-]+:[0-9]{12}:acme-endpoint/[a-zA-Z0-9-]+` |

### certificate-validated

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--certificate-arn` | string | yes | The Amazon Resource Name (ARN) of the ACM certificate. The ARN must have the following form:<br>`arn:aws:acm:region:123456789012:certificate/12345678-1234-1234-1234-123456789012`<br>For more information about ARNs, see [Amazon Resource Names (ARNs)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) .<br>Constraints:<br>- min: `20`<br>- max: `2048`<br>- pattern: `arn:[\w+=/,.@-]+:acm:[\w+=/,.@-]*:[0-9]+:[\w+=,.@-]+(/[\w+=,.@-]+)*` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/acm/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/acm/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/acm/wait/acme-domain-validation-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/acm/wait/acme-domain-validation-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/acm/wait/acme-domain-validation-validated.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/acm/wait/acme-domain-validation-validated.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/acm/wait/acme-endpoint-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/acm/wait/acme-endpoint-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/acm/wait/acme-endpoint-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/acm/wait/acme-endpoint-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/acm/wait/certificate-validated.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/acm/wait/certificate-validated.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/acm/2015-12-08/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
