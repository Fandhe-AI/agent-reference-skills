---
source: https://docs.aws.amazon.com/cli/latest/reference/importexport/index.html
---

# importexport

## Signature / Usage

### Description

AWS Import/Export accelerates transferring large amounts of data between the AWS cloud and portable storage devices that you mail to us. AWS Import/Export transfers data directly onto and off of your storage devices using Amazon’s high-speed internal network and bypassing the Internet. For large data sets, AWS Import/Export is often faster than Internet transfer and more cost effective than upgrading your connectivity.

### Options

*None*

### Examples

Snippet taken from https://docs.aws.amazon.com/cli/latest/reference/importexport/list-jobs.html

```bash
aws importexport list-jobs
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/importexport/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/importexport/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- The Available Commands list is omitted; the subcommand pages are linked under Related.
- Snippet taken from https://docs.aws.amazon.com/cli/latest/reference/importexport/list-jobs.html (retrieved 2026-12-02): a read-only command of the same `aws importexport` group.

## Related

- [cli-high-level-commands](./README.md)
- [importexport-cancel-job](./importexport-cancel-job.md)
- [importexport-create-job](./importexport-create-job.md)
- [importexport-get-shipping-label](./importexport-get-shipping-label.md)
- [importexport-get-status](./importexport-get-status.md)
- [importexport-list-jobs](./importexport-list-jobs.md)
- [importexport-update-job](./importexport-update-job.md)
