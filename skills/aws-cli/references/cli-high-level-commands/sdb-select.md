---
source: https://docs.aws.amazon.com/cli/latest/reference/sdb/select.html
---

# select

## Signature / Usage

### Description

The `Select` operation returns a set of attributes for `ItemNames` that match the select expression. `Select` is similar to the standard SQL SELECT statement.

The total size of the response cannot exceed 1 MB in total size. Amazon SimpleDB automatically adjusts the number of items returned per page to enforce this limit. For example, if the client asks to retrieve 2500 items, but each individual item is 10 kB in size, the system returns 100 items and an appropriate `NextToken` so the client can access the next page of results.

For information on how to construct select expressions, see Using Select to Create Amazon SimpleDB Queries in the Developer Guide.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sdb-2009-04-15/Select)

`select` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `Items`

### Synopsis

```
  select
--select-expression <value>
[--consistent-read | --no-consistent-read]
[--starting-token <value>]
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

### Output

Items -> (list)

> A list of items that match the select expression.

> (structure)

> > Name -> (string) [required]

> > > The name of the item.

> > AlternateNameEncoding -> (string)

> > Attributes -> (list) [required]

> > > A list of attributes.

> > > (structure)

> > > > Name -> (string) [required]

> > > > > The name of the attribute.

> > > > AlternateNameEncoding -> (string)

> > > > Value -> (string) [required]

> > > > > The value of the attribute.

> > > > AlternateValueEncoding -> (string)

NextToken -> (string)

> An opaque token indicating that more items than `MaxNumberOfItems` were matched, the response size exceeded 1 megabyte, or the execution time exceeded 5 seconds.

## Options / Props

### Options

| Option | Type | Description |
| --- | --- | --- |
| `--select-expression` | string, required | The expression used to query the domain. |
| `--consistent-read` \| `--no-consistent-read` | boolean | Determines whether or not strong consistency should be enforced when data is read from SimpleDB. If `true` , any data previously written to SimpleDB will be returned. Otherwise, results will be consistent eventually, and the client may not see data that was written immediately before your read. |
| `--starting-token` | string | (Details below.) |
| `--max-items` | integer | (Details below.) |

### Option details

#### `--starting-token`

> A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.

> For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .

#### `--max-items`

> The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.

> For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/sdb/select.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sdb/select.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options are omitted because they are the same on every command page.

## Related

- [cli-high-level-commands](./README.md)
- [sdb](./sdb.md)
