---
source: https://docs.aws.amazon.com/cli/latest/reference/sdb/delete-attributes.html
---

# delete-attributes

## Signature / Usage

### Description

Deletes one or more attributes associated with an item. If all attributes of the item are deleted, the item is deleted.

> `DeleteAttributes` is an idempotent operation; running it multiple times on the same item or attribute does not result in an error response.

Because Amazon SimpleDB makes multiple copies of item data and uses an eventual consistency update model, performing a  GetAttributes or  Select operation (read) immediately after a `DeleteAttributes` or  PutAttributes operation (write) might not return updated item data.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sdb-2009-04-15/DeleteAttributes)

### Synopsis

```
  delete-attributes
--domain-name <value>
--item-name <value>
[--attributes <value>]
[--expected <value>]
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

None

## Options / Props

### Options

| Option | Type | Description |
| --- | --- | --- |
| `--domain-name` | string, required | The name of the domain in which to perform the operation. |
| `--item-name` | string, required | The name of the item. Similar to rows on a spreadsheet, items represent individual objects that contain one or more value-attribute pairs. |
| `--attributes` | list | A list of Attributes. Similar to columns on a spreadsheet, attributes represent categories of data that can be assigned to items.(structure) (Details below.) |
| `--expected` | structure | The update condition which, if specified, determines whether the specified attributes will be deleted or not. The update condition must be satisfied in order for this request to be processed and the attributes to be deleted.Name -> (string) (Details below.) |

### Option details

#### `--attributes`

> Name -> (string) [required]

> > The name of the attribute.

> AlternateNameEncoding -> (string)

> Value -> (string) [required]

> > The value of the attribute.

> AlternateValueEncoding -> (string)

Shorthand Syntax:

```
Name=string,AlternateNameEncoding=string,Value=string,AlternateValueEncoding=string ...
```

JSON Syntax:

```json
[
  {
    "Name": "string",
    "AlternateNameEncoding": "string",
    "Value": "string",
    "AlternateValueEncoding": "string"
  }
  ...
]
```

#### `--expected`

> > The name of the attribute involved in the condition.

> Value -> (string)

> > The value of an attribute. This value can only be specified when the `Exists` parameter is equal to `true` .

> Exists -> (boolean)

> > A value specifying whether or not the specified attribute must exist with the specified value in order for the update condition to be satisfied. Specify `true` if the attribute must exist for the update condition to be satisfied. Specify `false` if the attribute should not exist in order for the update condition to be satisfied.

Shorthand Syntax:

```
Name=string,Value=string,Exists=boolean
```

JSON Syntax:

```json
{
  "Name": "string",
  "Value": "string",
  "Exists": true|false
}
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/sdb/delete-attributes.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sdb/delete-attributes.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options are omitted because they are the same on every command page.
- Caution: this command deletes attributes of the given item; check the target before running it.

## Related

- [cli-high-level-commands](./README.md)
- [sdb](./sdb.md)
