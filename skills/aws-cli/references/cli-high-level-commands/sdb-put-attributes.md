---
source: https://docs.aws.amazon.com/cli/latest/reference/sdb/put-attributes.html
---

# put-attributes

## Signature / Usage

### Description

The PutAttributes operation creates or replaces attributes in an item. The client may specify new attributes using a combination of the `Attribute.X.Name` and `Attribute.X.Value` parameters. The client specifies the first attribute by the parameters `Attribute.0.Name` and `Attribute.0.Value` , the second attribute by the parameters `Attribute.1.Name` and `Attribute.1.Value` , and so on.

Attributes are uniquely identified in an item by their name/value combination. For example, a single item can have the attributes `{ "first_name", "first_value" }` and `{ "first_name", second_value" }` . However, it cannot have two attribute instances where both the `Attribute.X.Name` and `Attribute.X.Value` are the same.

Optionally, the requestor can supply the `Replace` parameter for each individual attribute. Setting this value to `true` causes the new attribute value to replace the existing attribute value(s). For example, if an item has the attributes `{ 'a', '1' }` , `{ 'b', '2'}` and `{ 'b', '3' }` and the requestor calls `PutAttributes` using the attributes `{ 'b', '4' }` with the `Replace` parameter set to true, the final attributes of the item are changed to `{ 'a', '1' }` and `{ 'b', '4' }` , which replaces the previous values of the ‘b’ attribute with the new value.

You cannot specify an empty string as an attribute name.

Because Amazon SimpleDB makes multiple copies of client data and uses an eventual consistency update model, an immediate  GetAttributes or  Select operation (read) immediately after a  PutAttributes or  DeleteAttributes operation (write) might not return the updated data.

The following limitations are enforced for this operation:

- 256 total attribute name-value pairs per item
- One billion attributes per domain
- 10 GB of total user data storage per domain

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sdb-2009-04-15/PutAttributes)

### Synopsis

```
  put-attributes
--domain-name <value>
--item-name <value>
--attributes <value>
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
| `--item-name` | string, required | The name of the item. |
| `--attributes` | list, required | The list of attributes.(structure) (Details below.) |
| `--expected` | structure | The update condition which, if specified, determines whether the specified attributes will be updated or not. The update condition must be satisfied in order for this request to be processed and the attributes to be updated.Name -> (string) (Details below.) |

### Option details

#### `--attributes`

> Name -> (string) [required]

> > The name of the replaceable attribute.

> Value -> (string) [required]

> > The value of the replaceable attribute.

> Replace -> (boolean)

> > A flag specifying whether or not to replace the attribute/value pair or to add a new attribute/value pair. The default setting is `false` .

Shorthand Syntax:

```
Name=string,Value=string,Replace=boolean ...
```

JSON Syntax:

```json
[
  {
    "Name": "string",
    "Value": "string",
    "Replace": true|false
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

- Source: https://docs.aws.amazon.com/cli/latest/reference/sdb/put-attributes.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sdb/put-attributes.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options are omitted because they are the same on every command page.

## Related

- [cli-high-level-commands](./README.md)
- [sdb](./sdb.md)
