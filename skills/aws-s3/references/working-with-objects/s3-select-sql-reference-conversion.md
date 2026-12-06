---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-select-sql-reference-conversion.html
---

# Conversion functions

## Signature / Usage

> [!IMPORTANT]
> Amazon S3 Select is no longer available to new customers. Existing customers of Amazon S3 Select can continue to use the feature as usual. [Learn more](https://aws.amazon.com/blogs/storage/how-to-optimize-querying-your-data-in-amazon-s3/) 

Amazon S3 Select supports the following conversion function.

### CAST

The `CAST` function converts an entity, such as an expression that evaluates to a single value, from one type to another. 

#### Syntax

```sql
CAST ( {{expression}} AS {{data_type}} )
```

#### Parameters

 *`{{expression}}`*   
A combination of one or more values, operators, and SQL functions that evaluate to a value.

 *`{{data_type}}`*   
The target data type, such as `INT`, to cast the expression to. For a list of supported data types, see [Data types](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-select-sql-reference-data-types.html).

#### Examples

```sql
CAST('2007-04-05T14:30Z' AS TIMESTAMP)
CAST(0.456 AS FLOAT)
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-select-sql-reference-conversion.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-select-sql-reference-conversion.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the source's **Topics** list, which links to the headings of this page by in-page anchors; the headings are kept as they are.

## Related

- [Querying data in place with Amazon S3 Select](./selecting-content-from-objects.md)
- [Examples of using Amazon S3 Select on an object](./using-select.md)
- [SELECT command](./s3-select-sql-reference-select.md)
- [Data types](./s3-select-sql-reference-data-types.md)
- [Operators](./s3-select-sql-reference-operators.md)
- [Reserved keywords](./s3-select-sql-reference-keyword-list.md)
- [Aggregate functions](./s3-select-sql-reference-aggregate.md)
- [Conditional functions](./s3-select-sql-reference-conditional.md)
- [Date functions](./s3-select-sql-reference-date.md)
- [String functions](./s3-select-sql-reference-string.md)
- [working-with-objects](./README.md)
