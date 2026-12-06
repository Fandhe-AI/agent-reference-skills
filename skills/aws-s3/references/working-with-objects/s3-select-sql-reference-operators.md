---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-select-sql-reference-operators.html
---

# Operators

## Signature / Usage

> [!IMPORTANT]
> Amazon S3 Select is no longer available to new customers. Existing customers of Amazon S3 Select can continue to use the feature as usual. [Learn more](https://aws.amazon.com/blogs/storage/how-to-optimize-querying-your-data-in-amazon-s3/) 

Amazon S3 Select supports the following operators.

### Logical operators
- `AND`
- `NOT`
- `OR`

### Comparison operators
- `<` 
- `>` 
- `<=`
- `>=`
- `=`
- `<>`
- `!=`
- `BETWEEN`
- `IN` – For example: `IN ('a', 'b', 'c')`

### Pattern-matching operators
- `LIKE`
- `_` (Matches any character)
- `%` (Matches any sequence of characters)

### Unitary operators
- `IS NULL`
- `IS NOT NULL`

### Math operators

Addition, subtraction, multiplication, division, and modulo are supported, as follows:
- \+
- -
- \*
- /
- %

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-select-sql-reference-conditional.html

```
SELECT pricepaid, CASE WHEN CAST(pricepaid as FLOAT) < 10000 THEN 'group 1' WHEN CAST(pricepaid as FLOAT) > 10000 THEN 'group 2' ELSE 'group 3' END FROM S3Object;					
```

## Options / Props

### Operator precedence

The following table shows the operators' precedence in decreasing order.

|  Operator or element  |  Associativity |  Required  | 
| --- | --- | --- | 
| `-`  | right  | unary minus  | 
| `*`, `/`, `%`  | left  | multiplication, division, modulo  | 
| `+`, `-`  | left  | addition, subtraction  | 
| `IN` |  | set membership  | 
| `BETWEEN` |  | range containment  | 
| `LIKE` |  | string pattern matching  | 
| `<``>` |  | less than, greater than  | 
| `=` | right  | equality, assignment | 
| `NOT` | right | logical negation  | 
| `AND` | left | logical conjunction  | 
| `OR` | left | logical disjunction  | 

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-select-sql-reference-operators.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-select-sql-reference-operators.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-select-sql-reference-conditional.html (retrieved 2026-12-02): the source page has no code, so a query that uses a comparison operator (`<`, `>`) is borrowed from the Conditional functions page of this skill.

## Related

- [Querying data in place with Amazon S3 Select](./selecting-content-from-objects.md)
- [Examples of using Amazon S3 Select on an object](./using-select.md)
- [SELECT command](./s3-select-sql-reference-select.md)
- [Data types](./s3-select-sql-reference-data-types.md)
- [Reserved keywords](./s3-select-sql-reference-keyword-list.md)
- [Aggregate functions](./s3-select-sql-reference-aggregate.md)
- [Conditional functions](./s3-select-sql-reference-conditional.md)
- [Conversion functions](./s3-select-sql-reference-conversion.md)
- [Date functions](./s3-select-sql-reference-date.md)
- [String functions](./s3-select-sql-reference-string.md)
- [working-with-objects](./README.md)
