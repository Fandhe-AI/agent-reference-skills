---
source: https://docs.aws.amazon.com/cli/latest/reference/acm-pca/wait/index.html
---

# aws acm-pca wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### audit-report-created

Wait until a Audit Report is created It will poll every 3 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/acm-pca-2017-08-22/DescribeCertificateAuthorityAuditReport)

#### Synopsis

```
  audit-report-created
--certificate-authority-arn <value>
--audit-report-id <value>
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

### certificate-authority-csr-created

Wait until a Certificate Authority CSR is created It will poll every 3 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/acm-pca-2017-08-22/GetCertificateAuthorityCsr)

#### Synopsis

```
  certificate-authority-csr-created
--certificate-authority-arn <value>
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

### certificate-issued

Wait until a certificate is issued It will poll every 1 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/acm-pca-2017-08-22/GetCertificate)

#### Synopsis

```
  certificate-issued
--certificate-authority-arn <value>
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

### audit-report-created

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--certificate-authority-arn` | string | yes | The Amazon Resource Name (ARN) of the private CA. This must be of the form:<br>`arn:aws:acm-pca:<region>:<account>:certificate-authority/<12345678-1234-1234-1234-123456789012>` .<br>Constraints:<br>- min: `5`<br>- max: `200`<br>- pattern: `arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*` |
| `--audit-report-id` | string | yes | The report ID returned by calling the [CreateCertificateAuthorityAuditReport](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthorityAuditReport.html) action.<br>Constraints:<br>- min: `36`<br>- max: `36`<br>- pattern: `[a-z0-9]{8}-[a-z0-9]{4}-[a-z0-9]{4}-[a-z0-9]{4}-[a-z0-9]{12}` |

### certificate-authority-csr-created

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--certificate-authority-arn` | string | yes | The Amazon Resource Name (ARN) that was returned when you called the [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html) action. This must be of the form:<br>`arn:aws:acm-pca:<region>:<account>:certificate-authority/<12345678-1234-1234-1234-123456789012>`<br>Constraints:<br>- min: `5`<br>- max: `200`<br>- pattern: `arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*` |

### certificate-issued

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--certificate-authority-arn` | string | yes | The Amazon Resource Name (ARN) that was returned when you called [CreateCertificateAuthority](https://docs.aws.amazon.com/privateca/latest/APIReference/API_CreateCertificateAuthority.html) . This must be of the form:<br>`arn:aws:acm-pca:<region>:<account>:certificate-authority/<12345678-1234-1234-1234-123456789012>` .<br>Constraints:<br>- min: `5`<br>- max: `200`<br>- pattern: `arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*` |
| `--certificate-arn` | string | yes | The ARN of the issued certificate. The ARN contains the certificate serial number and must be in the following form:<br>`arn:aws:acm-pca:<region>:<account>:certificate-authority/<12345678-1234-1234-1234-123456789012>/certificate/<286535153982981100925020015808220737245>`<br>Constraints:<br>- min: `5`<br>- max: `200`<br>- pattern: `arn:[\w+=/,.@-]+:acm-pca:[\w+=/,.@-]*:[0-9]*:[\w+=,.@-]+(/[\w+=,.@-]+)*` |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/acm-pca/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/acm-pca/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/acm-pca/wait/audit-report-created.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/acm-pca/wait/audit-report-created.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/acm-pca/wait/certificate-authority-csr-created.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/acm-pca/wait/certificate-authority-csr-created.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/acm-pca/wait/certificate-issued.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/acm-pca/wait/certificate-issued.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Corrected from the official docs: the ARN format examples in the source contain stray spaces (after region and account, and before /certificate/) and are not valid inline code; they are rewritten without spaces, with placeholders as `<region>` / `<account>`.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/acm-pca/2017-08-22/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.

## Related

- [cli-waiters](./README.md)
