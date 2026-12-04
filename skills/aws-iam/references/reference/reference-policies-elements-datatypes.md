---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_datatypes.html
---

# IAM JSON policy elements: Supported data types

## Signature / Usage

This section lists the data types that are supported when you specify values in JSON policies. The policy language doesn't support all types for each policy element; for information about each element, see the preceding sections.
- Strings
- Numbers (Ints and Floats)
- Boolean
- Null
- Lists
- Maps
- Structs (which are just nested Maps)

The following table maps each data type to the serialization. Note that all policies must be in UTF-8. For information about the JSON data types, see [RFC 4627](https://datatracker.ietf.org/doc/html/rfc4627).

| Type | JSON | 
| --- | --- | 
| String | String | 
| Integer | Number | 
| Float | Number | 
| Boolean | true false | 
| Null | null | 
| Date | String adhering to the [W3C Profile of ISO 8601](http://www.w3.org/TR/NOTE-datetime) | 
| IpAddress | String adhering to [RFC 4632](https://datatracker.ietf.org/doc/html/rfc4632) | 
| List | Array | 
| Object | Object | 

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html

```json
{
  "Version":"2012-10-17",
  "Statement": {
    "Effect": "Allow",
    "Action": "s3:ListBucket",
    "Resource": "arn:aws:s3:::amzn-s3-demo-bucket",
    "Condition": {"NumericLessThanEquals": {"s3:max-keys": "10"}}
  }
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_datatypes.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_datatypes.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_condition_operators.html (retrieved 2026-12-02): a policy condition that uses the numeric value type from the data types listed on this page.

## Related

- [IAM policy elements: Variables and tags](./reference-policies-variables.md)
- [Grammar of the IAM JSON policy language](./reference-policies-grammar.md)
- [IAM JSON policy element reference](./reference-policies-elements.md)
- [IAM JSON policy elements: Condition](./reference-policies-elements-condition.md)
- [Reference](./README.md)
