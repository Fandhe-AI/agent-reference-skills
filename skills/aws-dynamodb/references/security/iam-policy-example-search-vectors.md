---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-search-vectors.html
---

# IAM policy to grant access to search a vector index

## Signature / Usage

The following policy grants permissions to perform `SearchVectors` operations on a specific vector index. The resource ARN for a vector index uses the same format as other DynamoDB indexes.

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": "dynamodb:SearchVectors",
            "Resource": "arn:aws:dynamodb:us-west-2:123456789012:table/Products/index/ProductEmbeddingIndex"
        }
    ]
}
```

To grant `SearchVectors` access to all indexes on a table, use a wildcard character (\*) for the index name.

```json
"Resource": "arn:aws:dynamodb:us-west-2:123456789012:table/Products/index/*"
```

**No additional permissions required**
No additional IAM permissions are required to create or delete vector indexes. The existing `dynamodb:CreateTable` and `dynamodb:UpdateTable` permissions are sufficient.

**FGAC condition keys not supported for SearchVectors**
Fine-grained access control (FGAC) condition keys are not supported for the `SearchVectors` API. You cannot use `dynamodb:LeadingKeys`, `dynamodb:Attributes`, or `dynamodb:Select` condition keys to restrict `SearchVectors` access.

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-search-vectors.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/iam-policy-example-search-vectors.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)

## Related

- [Using identity-based policies with Amazon DynamoDB](./using-identity-based-policies.md)
- [IAM policy for read and write access to a DynamoDB Accelerator (DAX) cluster](./iam-policy-example-read-write-dax-access.md)
- [Using IAM policy conditions for fine-grained access control](./specifying-conditions.md)
- [security](./README.md)
