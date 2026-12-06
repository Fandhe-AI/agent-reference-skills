---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-select-sql-reference-conditional.html
---

# Conditional functions

## Signature / Usage

> [!IMPORTANT]
> Amazon S3 Select is no longer available to new customers. Existing customers of Amazon S3 Select can continue to use the feature as usual. [Learn more](https://aws.amazon.com/blogs/storage/how-to-optimize-querying-your-data-in-amazon-s3/) 

Amazon S3 Select supports the following conditional functions.

### CASE

The `CASE` expression is a conditional expression, similar to `if/then/else` statements found in other languages. `CASE` is used to specify a result when there are multiple conditions. There are two types of `CASE` expressions: simple and searched.

In simple `CASE` expressions, an expression is compared with a value. When a match is found, the specified action in the `THEN` clause is applied. If no match is found, the action in the `ELSE` clause is applied.

In searched `CASE` expressions, each `CASE` is evaluated based on a Boolean expression, and the `CASE` statement returns the first matching `CASE`. If no matching `CASE` is found among the `WHEN` clauses, the action in the `ELSE` clause is returned.

#### Syntax

> [!NOTE]
> Currently, Amazon S3 Select doesn't support `ORDER BY` or queries that contain new lines. Make sure that you use queries with no line breaks.

The following is a simple `CASE` statement that's used to match conditions:

```sql
CASE {{expression}} WHEN {{value}} THEN {{result}} [WHEN...] [ELSE {{result}}] END					
```

The following is a searched `CASE` statement that's used to evaluate each condition:

```sql
CASE WHEN {{boolean condition}} THEN {{result}} [WHEN ...] [ELSE {{result}}] END					
```

#### Examples

> [!NOTE]
> If you use the Amazon S3 console to run the following examples and your CSV file contains a header row, choose **Exclude the first line of CSV data**. 

**Example 1:** Use a simple `CASE` expression to replace `New York City` with `Big Apple` in a query. Replace all other city names with `other`.

```
SELECT venuecity, CASE venuecity WHEN 'New York City' THEN 'Big Apple' ELSE 'other' END FROM S3Object;
```

Query result: 

```
venuecity        |   case
-----------------+-----------
Los Angeles      | other
New York City    | Big Apple
San Francisco    | other
Baltimore        | other
...
```

**Example 2:** Use a searched `CASE` expression to assign group numbers based on the `pricepaid` value for individual ticket sales:

```
SELECT pricepaid, CASE WHEN CAST(pricepaid as FLOAT) < 10000 THEN 'group 1' WHEN CAST(pricepaid as FLOAT) > 10000 THEN 'group 2' ELSE 'group 3' END FROM S3Object;					
```

Query result: 

```
pricepaid |  case
-----------+---------
12624.00 | group 2
10000.00 | group 3
10000.00 | group 3
9996.00 | group 1
9988.00 | group 1
...
```

### COALESCE

`COALESCE` evaluates the arguments in order and returns the first non-unknown value, that is, the first non-null or non-missing value. This function does not propagate null and missing values.

#### Syntax

```sql
COALESCE ( {{expression}}, {{expression}}, ... )
```

#### Parameters

 *`{{expression}}`*   
The target expression that the function operates on.

#### Examples

```sql
COALESCE(1)                -- 1
COALESCE(null)             -- null
COALESCE(null, null)       -- null
COALESCE(missing)          -- null
COALESCE(missing, missing) -- null
COALESCE(1, null)          -- 1
COALESCE(null, null, 1)    -- 1
COALESCE(null, 'string')   -- 'string'
COALESCE(missing, 1)       -- 1
```

### NULLIF

Given two expressions, `NULLIF` returns `NULL` if the two expressions evaluate to the same value; otherwise, `NULLIF` returns the result of evaluating the first expression.

#### Syntax

```sql
NULLIF ( {{expression1}}, {{expression2}} )
```

#### Parameters

 `{{expression1}}, {{expression2}}`   
The target expressions that the function operates on.

#### Examples

```sql
NULLIF(1, 1)             -- null
NULLIF(1, 2)             -- 1
NULLIF(1.0, 1)           -- null
NULLIF(1, '1')           -- 1
NULLIF([1], [1])         -- null
NULLIF(1, NULL)          -- 1
NULLIF(NULL, 1)          -- null
NULLIF(null, null)       -- null
NULLIF(missing, null)    -- null
NULLIF(missing, missing) -- null
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-select-sql-reference-conditional.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-select-sql-reference-conditional.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the source's **Topics** list, which links to the headings of this page by in-page anchors; the headings are kept as they are.

## Related

- [Querying data in place with Amazon S3 Select](./selecting-content-from-objects.md)
- [Examples of using Amazon S3 Select on an object](./using-select.md)
- [SELECT command](./s3-select-sql-reference-select.md)
- [Data types](./s3-select-sql-reference-data-types.md)
- [Operators](./s3-select-sql-reference-operators.md)
- [Reserved keywords](./s3-select-sql-reference-keyword-list.md)
- [Aggregate functions](./s3-select-sql-reference-aggregate.md)
- [Conversion functions](./s3-select-sql-reference-conversion.md)
- [Date functions](./s3-select-sql-reference-date.md)
- [String functions](./s3-select-sql-reference-string.md)
- [working-with-objects](./README.md)
