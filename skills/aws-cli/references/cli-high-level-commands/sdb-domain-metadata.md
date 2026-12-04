---
source: https://docs.aws.amazon.com/cli/latest/reference/sdb/domain-metadata.html
---

# domain-metadata

## Signature / Usage

### Description

Returns information about the domain, including when the domain was created, the number of items and attributes in the domain, and the size of the attribute names and values.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sdb-2009-04-15/DomainMetadata)

### Synopsis

```
  domain-metadata
--domain-name <value>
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

### Options

`--domain-name` (string) [required]
The name of the domain for which to display the metadata of.

### Output

ItemCount -> (integer)

> The number of all items in the domain.

ItemNamesSizeBytes -> (long)

> The total size of all item names in the domain, in bytes.

AttributeNameCount -> (integer)

> The number of unique attribute names in the domain.

AttributeNamesSizeBytes -> (long)

> The total size of all unique attribute names in the domain, in bytes.

AttributeValueCount -> (integer)

> The number of all attribute name/value pairs in the domain.

AttributeValuesSizeBytes -> (long)

> The total size of all attribute values in the domain, in bytes.

Timestamp -> (integer)

> The data and time when metadata was calculated, in Epoch (UNIX) seconds.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/sdb/domain-metadata.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sdb/domain-metadata.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.

## Related

- [cli-high-level-commands](./README.md)
- [sdb](./sdb.md)
