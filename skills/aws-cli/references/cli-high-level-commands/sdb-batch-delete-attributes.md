---
source: https://docs.aws.amazon.com/cli/latest/reference/sdb/batch-delete-attributes.html
---

# batch-delete-attributes

## Signature / Usage

### Description

Performs multiple DeleteAttributes operations in a single call, which reduces round trips and latencies. This enables Amazon SimpleDB to optimize requests, which generally yields better throughput.

The following limitations are enforced for this operation:

- 1 MB request size
- 25 item limit per BatchDeleteAttributes operation

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sdb-2009-04-15/BatchDeleteAttributes)

### Synopsis

```
  batch-delete-attributes
--domain-name <value>
--items <value>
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
The name of the domain in which the attributes are being deleted.

`--items` (list) [required]
A list of items on which to perform the operation.(structure)

> Name -> (string) [required]

> Attributes -> (list)

> > (structure)

> > > Name -> (string) [required]

> > > > The name of the attribute.

> > > AlternateNameEncoding -> (string)

> > > Value -> (string) [required]

> > > > The value of the attribute.

> > > AlternateValueEncoding -> (string)

Shorthand Syntax:

```
Name=string,Attributes=[{Name=string,AlternateNameEncoding=string,Value=string,AlternateValueEncoding=string},{Name=string,AlternateNameEncoding=string,Value=string,AlternateValueEncoding=string}] ...
```

JSON Syntax:

```json
[
  {
    "Name": "string",
    "Attributes": [
      {
        "Name": "string",
        "AlternateNameEncoding": "string",
        "Value": "string",
        "AlternateValueEncoding": "string"
      }
      ...
    ]
  }
  ...
]
```

### Output

None

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/sdb/batch-delete-attributes.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sdb/batch-delete-attributes.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Caution: this command deletes attributes of the given items; check the target before running it.

## Related

- [cli-high-level-commands](./README.md)
- [sdb](./sdb.md)
