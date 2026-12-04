---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_statement.html
---

# IAM JSON policy elements: Statement

## Signature / Usage

The `Statement` element is the main element for a policy. This element is required. The `Statement` element can contain a single statement or an array of individual statements. Each individual statement block must be enclosed in curly braces { }. For multiple statements, the array must be enclosed in square brackets [ ].

```json
"Statement": [{...},{...},{...}]
```

The following example shows a policy that contains an array of four statements inside a single `Statement` element. (The policy allows you to access your own "home folder" in the Amazon S3 console.) The policy includes the `aws:username` variable, which is replaced during policy evaluation with the user name from the request. For more information, see [Introduction](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_variables.html#policy-vars-intro). 

Adapted (not in the official docs): `s3:ListAllMyBuckets` is split into its own statement with `"Resource": "*"`, because it does not support resource-level permissions; `s3:GetBucketLocation` keeps the bucket ARN.

### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Effect": "Allow",
      "Action": "s3:ListAllMyBuckets",
      "Resource": "*"
    },
    {
      "Effect": "Allow",
      "Action": "s3:GetBucketLocation",
      "Resource": "arn:aws:s3:::*"
    },
    {
      "Effect": "Allow",
      "Action": "s3:ListBucket",
      "Resource": "arn:aws:s3:::{{amzn-s3-demo-bucket}}",
      "Condition": {"StringLike": {"s3:prefix": [
        "",
        "home/",
        "home/${aws:username}/"
      ]}}
    },
    {
      "Effect": "Allow",
      "Action": "s3:*",
      "Resource": [
        "arn:aws:s3:::{{amzn-s3-demo-bucket}}/home/${aws:username}",
        "arn:aws:s3:::{{amzn-s3-demo-bucket}}/home/${aws:username}/*"
      ]
    }
  ]
}
```

## Notes

- Adapted from the official docs: `s3:ListAllMyBuckets` does not support resource-level permissions, so it is in a separate statement with `"Resource": "*"`; the official example combined it with `s3:GetBucketLocation` under `arn:aws:s3:::*`, so the statement count is four instead of three.
- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_statement.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_statement.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)

## Related

- [reference](./README.md)
- [IAM JSON policy element reference](./reference-policies-elements.md)
- [IAM JSON policy elements: Version](./reference-policies-elements-version.md)
- [IAM JSON policy elements: Id](./reference-policies-elements-id.md)
- [IAM JSON policy elements: Sid](./reference-policies-elements-sid.md)
- [IAM JSON policy elements: Effect](./reference-policies-elements-effect.md)
- [AWS JSON policy elements: Principal](./reference-policies-elements-principal.md)
- [AWS JSON policy elements: NotPrincipal](./reference-policies-elements-notprincipal.md)
- [IAM JSON policy elements: Action](./reference-policies-elements-action.md)
- [IAM JSON policy elements: NotAction](./reference-policies-elements-notaction.md)
- [IAM JSON policy elements: Resource](./reference-policies-elements-resource.md)
- [IAM JSON policy elements: NotResource](./reference-policies-elements-notresource.md)
- [IAM JSON policy elements: Condition](./reference-policies-elements-condition.md)
