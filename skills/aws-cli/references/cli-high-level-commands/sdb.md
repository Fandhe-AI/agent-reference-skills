---
source: https://docs.aws.amazon.com/cli/latest/reference/sdb/index.html
---

# sdb

## Signature / Usage

### Description

Amazon SimpleDB is a web service providing the core database functions of data indexing and querying in the cloud. By offloading the time and effort associated with building and operating a web-scale database, SimpleDB provides developers the freedom to focus on application development.

A traditional, clustered relational database requires a sizable upfront capital outlay, is complex to design, and often requires extensive and repetitive database administration. Amazon SimpleDB is dramatically simpler, requiring no schema, automatically indexing your data and providing a simple API for storage and access. This approach eliminates the administrative burden of data modeling, index maintenance, and performance tuning. Developers gain access to this functionality within Amazon’s proven computing environment, are able to scale instantly, and pay only for what they use.

Visit [http://aws.amazon.com/simpledb/](http://aws.amazon.com/simpledb/) for more information.

### Options

*None*

### Examples

Snippet taken from https://docs.aws.amazon.com/cli/latest/reference/sdb/list-domains.html

```
  list-domains
[--starting-token <value>]
[--page-size <value>]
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

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/sdb/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sdb/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- The Available Commands list is omitted; the subcommand pages are linked under Related.
- Snippet taken from https://docs.aws.amazon.com/cli/latest/reference/sdb/list-domains.html (retrieved 2026-12-02): a read-only command of the same `aws sdb` group; the donor page has no example, so its Synopsis is borrowed.

## Related

- [cli-high-level-commands](./README.md)
- [sdb-batch-delete-attributes](./sdb-batch-delete-attributes.md)
- [sdb-batch-put-attributes](./sdb-batch-put-attributes.md)
- [sdb-create-domain](./sdb-create-domain.md)
- [sdb-delete-attributes](./sdb-delete-attributes.md)
- [sdb-delete-domain](./sdb-delete-domain.md)
- [sdb-domain-metadata](./sdb-domain-metadata.md)
- [sdb-get-attributes](./sdb-get-attributes.md)
- [sdb-list-domains](./sdb-list-domains.md)
- [sdb-put-attributes](./sdb-put-attributes.md)
- [sdb-select](./sdb-select.md)
