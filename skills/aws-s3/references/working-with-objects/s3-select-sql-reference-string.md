---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-select-sql-reference-string.html
---

# String functions

## Signature / Usage

> [!IMPORTANT]
> Amazon S3 Select is no longer available to new customers. Existing customers of Amazon S3 Select can continue to use the feature as usual. [Learn more](https://aws.amazon.com/blogs/storage/how-to-optimize-querying-your-data-in-amazon-s3/) 

Amazon S3 Select supports the following string functions.

### CHAR\_LENGTH, CHARACTER\_LENGTH

`CHAR_LENGTH` (or `CHARACTER_LENGTH`) counts the number of characters in the specified string.

> [!NOTE]
> `CHAR_LENGTH` and `CHARACTER_LENGTH` are synonyms.

#### Syntax

```sql
CHAR_LENGTH ( {{string}} )
```

#### Parameters

 *`{{string}}`*   
The target string that the function operates on.

#### Examples

```sql
CHAR_LENGTH('')          -- 0
CHAR_LENGTH('abcdefg')   -- 7
```

### LOWER

Given a string, `LOWER` converts all uppercase characters to lowercase characters. Any non-uppercased characters remain unchanged.

#### Syntax

```sql
LOWER ( {{string}} )
```

#### Parameters

 *{{`string`}}*   
The target string that the function operates on.

#### Examples

```sql
LOWER('AbCdEfG!@#$') -- 'abcdefg!@#$'
```

### SUBSTRING

Given a string, a start index, and optionally a length, `SUBSTRING` returns the substring from the start index up to the end of the string, or up to the length provided.

> [!NOTE]
> The first character of the input string has an index position of 1.  
>
> If `start` is < 1, with no length specified, then the index position is set to 1. 
>
> If `start` is < 1, with a length specified, then the index position is set to `start + length -1`. 
>
> If `start + length -1` < 0, then an empty string is returned. 
>
> If `start + length -1` > = 0, then the substring starting at index position 1 with the length `start + length - 1` is returned. 

#### Syntax

```sql
SUBSTRING( {{string}} FROM {{start}} [ FOR {{length}} ] )
```

#### Parameters

 *{{`string`}}*   
The target string that the function operates on.

 *{{`start`}}*   
The start position of the string.

 *{{`length`}}*   
The length of the substring to return. If not present, proceed to the end of the string.

#### Examples

```sql
SUBSTRING('123456789', 0)      -- "123456789"
SUBSTRING('123456789', 1)      -- "123456789"
SUBSTRING('123456789', 2)      -- "23456789"
SUBSTRING('123456789', -4)     -- "123456789"
SUBSTRING('123456789', 0, 999) -- "123456789" 
SUBSTRING('123456789', 1, 5)   -- "12345"
```

### TRIM

Trims leading or trailing characters from a string. The default character to remove is a space (`' '`).

#### Syntax

```sql
TRIM ( [[LEADING | TRAILING | BOTH {{remove_chars}}] FROM] {{string}} )
```

#### Parameters

 *{{`string`}}*   
The target string that the function operates on.

 `LEADING` \| `TRAILING` \| `BOTH`   
This parameter indicates whether to trim leading or trailing characters, or both leading and trailing characters.

 *{{`remove_chars`}}*   
The set of characters to remove. `{{remove_chars}}` can be a string with a length > 1. This function returns the string with any character from `{{remove_chars}}` found at the beginning or end of the string that was removed.

#### Examples

```sql
TRIM('       foobar         ')               -- 'foobar'
TRIM('      \tfoobar\t         ')            -- '\tfoobar\t'
TRIM(LEADING FROM '       foobar         ')  -- 'foobar         '
TRIM(TRAILING FROM '       foobar         ') -- '       foobar'
TRIM(BOTH FROM '       foobar         ')     -- 'foobar'
TRIM(BOTH '12' FROM '1112211foobar22211122') -- 'foobar'
```

### UPPER

Given a string, `UPPER` converts all lowercase characters to uppercase characters. Any non-lowercased characters remain unchanged.

#### Syntax

```sql
UPPER ( {{string}} )
```

#### Parameters

 *{{`string`}}*   
The target string that the function operates on.

#### Examples

```sql
UPPER('AbCdEfG!@#$') -- 'ABCDEFG!@#$'
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-select-sql-reference-string.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-select-sql-reference-string.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Omitted: the source's **Topics** list, which links to the headings of this page by in-page anchors; the headings are kept as they are.
- Corrected from the official docs: the `SUBSTRING` examples quote the input string with double quotes, which S3 Select reads as an identifier; they are changed to single-quoted string literals.

## Related

- [Querying data in place with Amazon S3 Select](./selecting-content-from-objects.md)
- [Examples of using Amazon S3 Select on an object](./using-select.md)
- [SELECT command](./s3-select-sql-reference-select.md)
- [Data types](./s3-select-sql-reference-data-types.md)
- [Operators](./s3-select-sql-reference-operators.md)
- [Reserved keywords](./s3-select-sql-reference-keyword-list.md)
- [Aggregate functions](./s3-select-sql-reference-aggregate.md)
- [Conditional functions](./s3-select-sql-reference-conditional.md)
- [Conversion functions](./s3-select-sql-reference-conversion.md)
- [Date functions](./s3-select-sql-reference-date.md)
- [working-with-objects](./README.md)
