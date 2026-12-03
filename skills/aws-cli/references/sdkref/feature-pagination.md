---
source: https://docs.aws.amazon.com/sdkref/latest/guide/feature-pagination.html
---

# Pagination

## Signature / Usage

Many AWS service operations can return more results than fit in a single response. When this occurs, the response includes a pagination token that indicates more results are available. To retrieve the next page of results, you include that token in a subsequent request. This process repeats until no token is returned, indicating you have received all results.

### How pagination works

When you call a paginated API operation, the service returns a fixed maximum number of items per response. If the total number of items exceeds this maximum, the service includes a pagination token in the response. The specific name of this token varies by service—common names include `NextToken`, `Marker`, `ContinuationToken`, and `LastEvaluatedKey` (the response-side name in DynamoDB; its value is passed to the next request as `ExclusiveStartKey`). To request the next page, you pass this token value in the corresponding request parameter of your next call.

Most paginated operations also support a parameter that controls the maximum number of items returned per page. Common names for this parameter include `MaxResults`, `MaxItems`, `MaxKeys`, `MaxRecords`, and `Limit`.

A pagination token is valid only if you received it in a previous response from the same operation. If the response does not include a token, there are no more results to retrieve.

### Using paginators

Rather than manually tracking pagination tokens, all AWS SDKs provide *paginator* abstractions. A paginator handles the token management automatically, making successive API calls and yielding results until all pages have been retrieved. Using a paginator simplifies your code and reduces the risk of errors such as forgetting to pass the token or using it incorrectly.

Key characteristics of paginators across the SDKs:
- Paginators accept the same input parameters as the underlying API operation.
- Paginators automatically detect when more pages are available and retrieve them.
- Paginators stop making requests when no pagination token is returned in the response.
- Some SDKs additionally provide mechanisms to limit the total number of pages or items retrieved.

Consult your specific SDK's developer guide for the paginator syntax and usage patterns available in your language.

Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-pagination.html

Adapted (not in the official docs): the `{{...}}` highlight markup around the option is removed so the command is runnable.

```
$ aws s3api list-objects \
    --bucket amzn-s3-demo-bucket \
    --no-paginate
{
    "Contents": [
...
```

## Options / Props

### Support by AWS SDKs and tools

The following SDKs support the features and settings described in this topic. Any partial exceptions are noted. Any JVM system property settings are supported by the AWS SDK for Java and the AWS SDK for Kotlin only.

| SDK | Supported | Notes or more information |
| --- | --- | --- |
| [AWS CLI v2](https://docs.aws.amazon.com/cli/latest/userguide/) | Yes | Built-in auto-pagination for all commands. Use --no-paginate to disable. |
| [SDK for C\+\+](https://docs.aws.amazon.com/sdk-for-cpp/latest/developer-guide/) | No | Manual token handling required. |
| [SDK for Go V2 (1.x)](https://docs.aws.amazon.com/sdk-for-go/v2/developer-guide/) | Yes | Use New<OperationName>Paginator types. |
| [SDK for Go 1.x (V1)](https://docs.aws.amazon.com/sdk-for-go/latest/developer-guide/) | Yes | Use <OperationName>Pages methods. |
| [SDK for Java 2.x](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/) | Yes | Use <operationName>Paginator methods on the client. |
| [SDK for Java 1.x](https://docs.aws.amazon.com/sdk-for-java/v1/developer-guide/) | Yes |  |
| [SDK for JavaScript 3.x](https://docs.aws.amazon.com/sdk-for-javascript/latest/developer-guide/) | Yes | Use paginate<OperationName> functions. |
| [SDK for JavaScript 2.x](https://docs.aws.amazon.com/sdk-for-javascript/v2/developer-guide/) | No | Manual token handling required. |
| [SDK for Kotlin](https://docs.aws.amazon.com/sdk-for-kotlin/latest/developer-guide/) | Yes | Use <operationName>Paginated extension functions. |
| [SDK for .NET 4.x](https://docs.aws.amazon.com/sdk-for-net/latest/developer-guide/) | Yes | Use IPaginator interfaces. |
| [SDK for .NET 3.x](https://docs.aws.amazon.com/sdk-for-net/v3/developer-guide/) | Yes | Use IPaginator interfaces. |
| [SDK for PHP 3.x](https://docs.aws.amazon.com/sdk-for-php/latest/developer-guide/) | Yes | Use getPaginator on the client. |
| [SDK for Python (Boto3)](https://docs.aws.amazon.com/boto3/latest/) | Yes | Use get\_paginator on the client. |
| [SDK for Ruby 3.x](https://docs.aws.amazon.com/sdk-for-ruby/latest/developer-guide/) | Yes | Use .each on responses that support pagination. |
| [SDK for Rust](https://docs.aws.amazon.com/sdk-for-rust/latest/dg/) | Yes | Use .into\_paginator() on request builders. |
| [SDK for Swift](https://docs.aws.amazon.com/sdk-for-swift/latest/developer-guide/) | Yes | Use PaginatedSequence types. |
| [Tools for PowerShell V5](https://docs.aws.amazon.com/powershell/latest/userguide/) | Yes | Built-in auto-pagination. Use -NoAutoIteration to disable. |
| [Tools for PowerShell V4](https://docs.aws.amazon.com/powershell/v4/userguide/) | Yes |  |

## Notes

- Source: https://docs.aws.amazon.com/sdkref/latest/guide/feature-pagination.html (Markdown twin https://docs.aws.amazon.com/sdkref/latest/guide/feature-pagination.md; retrieved 2026-12-02; guide Document history latest entry 2026-08-14)
- Mechanical change: heading levels are shifted under the template sections, list markers and link-text spacing are normalized to satisfy markdownlint, and trailing whitespace is removed; the text is unchanged.
- Mechanical change: the source section "Support by AWS SDKs and tools" is placed under `## Options / Props` as a sub-section.
- Snippet taken from https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-pagination.html (retrieved 2026-12-02): the source page has no code; the AWS CLI v2 row of the support table names `--no-paginate`, and this example shows that option.
- Adapted from the official docs: the source example wraps `--no-paginate` in `{{...}}` highlight markup, which the shell does not expand and the AWS CLI would reject as an unknown argument; the markup is removed.
- The token name in a response can differ from the request parameter that receives it (for example DynamoDB returns `LastEvaluatedKey` and the next request takes it as `ExclusiveStartKey`). The text of the source page lists `ExclusiveStartKey` among the token names; it is the request-side name, and the response-side name was corrected here.
- Source inconsistency: the source text says "all AWS SDKs provide paginator abstractions", but its own support table lists SDK for C++ and SDK for JavaScript 2.x as not supported (manual token handling required); the intro is kept verbatim, and paginators are not available in those two SDKs.

## Related

- [sdkref](./README.md)
- [AWS SDKs and Tools standardized features](./standardized-features.md)
- [AWS SDKs and tools settings reference](./settings-reference.md)
