---
source: https://docs.aws.amazon.com/cli/latest/reference/sdb/get-attributes.html
---

# get-attributes

## Signature / Usage

### Description

Returns all of the attributes associated with the specified item. Optionally, the attributes returned can be limited to one or more attributes by specifying an attribute name parameter.

If the item does not exist on the replica that was accessed for this operation, an empty set is returned. The system does not return an error as it cannot guarantee the item does not exist on other replicas.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sdb-2009-04-15/GetAttributes)

### Synopsis

```
  get-attributes
--domain-name <value>
--item-name <value>
[--attribute-names <value>]
[--consistent-read | --no-consistent-read]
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

### Output

Attributes -> (list)

> The list of attributes returned by the operation.

> (structure)

> > Name -> (string) [required]

> > > The name of the attribute.

> > AlternateNameEncoding -> (string)

> > Value -> (string) [required]

> > > The value of the attribute.

> > AlternateValueEncoding -> (string)

## Options / Props

### Options

| Option | Type | Description |
| --- | --- | --- |
| `--domain-name` | string, required | The name of the domain in which to perform the operation. |
| `--item-name` | string, required | The name of the item. |
| `--attribute-names` | list | The names of the attributes.(string) (Details below.) |
| `--consistent-read` \| `--no-consistent-read` | boolean | Determines whether or not strong consistency should be enforced when data is read from SimpleDB. If `true` , any data previously written to SimpleDB will be returned. Otherwise, results will be consistent eventually, and the client may not see data that was written immediately before your read. |

### Option details

#### `--attribute-names`

Syntax:

```
"string" "string" ...
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/sdb/get-attributes.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sdb/get-attributes.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options are omitted because they are the same on every command page.

## Related

- [cli-high-level-commands](./README.md)
- [sdb](./sdb.md)
