---
source: https://docs.aws.amazon.com/cli/latest/reference/sdb/list-domains.html
---

# list-domains

## Signature / Usage

### Description

The `ListDomains` operation lists all domains associated with the Access Key ID. It returns domain names up to the limit set by [MaxNumberOfDomains](https://docs.aws.amazon.com/cli/latest/reference/sdb/list-domains.html#MaxNumberOfDomains) . A [NextToken](https://docs.aws.amazon.com/cli/latest/reference/sdb/list-domains.html#NextToken) is returned if there are more than `MaxNumberOfDomains` domains. Calling `ListDomains` successive times with the `NextToken` provided by the operation returns up to `MaxNumberOfDomains` more domain names with each successive operation call.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/sdb-2009-04-15/ListDomains)

`list-domains` is a paginated operation. Multiple API calls may be issued in order to retrieve the entire data set of results. You can disable pagination by providing the `--no-paginate` argument.
When using `--output text` and the `--query` argument on a paginated response, the `--query` argument must extract data from the results of the following query expressions: `DomainNames`

### Synopsis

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

### Output

DomainNames -> (list)

> A list of domain names that match the expression.

> (string)

NextToken -> (string)

> An opaque token indicating that there are more domains than the specified `MaxNumberOfDomains` still available.

## Options / Props

### Options

| Option | Type | Description |
| --- | --- | --- |
| `--starting-token` | string | (Details below.) |
| `--page-size` | integer | (Details below.) |
| `--max-items` | integer | (Details below.) |

### Option details

#### `--starting-token`

> A token to specify where to start paginating. This is the `NextToken` from a previously truncated response.

> For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .

#### `--page-size`

> The size of each page to get in the AWS service call. This does not affect the number of items returned in the command’s output. Setting a smaller page size results in more calls to the AWS service, retrieving fewer items in each call. This can help prevent the AWS service calls from timing out.

> For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .

#### `--max-items`

> The total number of items to return in the command’s output. If the total number of items available is more than the value specified, a `NextToken` is provided in the command’s output. To resume pagination, provide the `NextToken` value in the `starting-token` argument of a subsequent command. **Do not** use the `NextToken` response element directly outside of the AWS CLI.

> For usage examples, see [Pagination](https://docs.aws.amazon.com/cli/latest/userguide/pagination.html) in the *AWS Command Line Interface User Guide* .

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/sdb/list-domains.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/sdb/list-domains.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options are omitted because they are the same on every command page.
- Mechanical change: the in-page links `#MaxNumberOfDomains` and `#NextToken` in the Description point to anchors that do not exist on the source page; they are written as absolute URLs of this page, and the text is unchanged.

## Related

- [cli-high-level-commands](./README.md)
- [sdb](./sdb.md)
