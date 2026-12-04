---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_sid.html
---

# IAM JSON policy elements: Sid

## Signature / Usage

You can provide a `Sid` (statement ID) as an optional identifier for the policy statement. You can assign a `Sid` value to each statement in a statement array. You can use the `Sid` value as a description for the policy statement. In services that let you specify an `ID` element, such as SQS and SNS, the `Sid` value is just a sub-ID of the policy document ID. In IAM, the `Sid` value must be unique within a JSON policy.

### JSON

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "ExampleStatementID",
      "Effect": "Allow",
      "Action": "s3:ListAllMyBuckets",
      "Resource": "*"
    }
  ]
}
```

The `Sid` element supports ASCII uppercase letters (A-Z), lowercase letters (a-z), and numbers (0-9). 

IAM does not expose the `Sid` in the IAM API. You can't retrieve a particular statement based on this ID.

> [!NOTE]
> Some AWS services (for example, Amazon SQS or Amazon SNS) might require this element and have uniqueness requirements for it. For service-specific information about writing policies, refer to the documentation for the service you work with.

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_sid.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_sid.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the `"Resource": "*"` in the example is an intentionally broad official example; `s3:ListAllMyBuckets` is an account-level action that requires `"Resource": "*"`, so keep it in its own statement and do not narrow it to a bucket ARN; narrow `Resource` only for statements whose actions support resource-level permissions.

## Related

- [reference](./README.md)
- [IAM JSON policy element reference](./reference-policies-elements.md)
- [IAM JSON policy elements: Version](./reference-policies-elements-version.md)
- [IAM JSON policy elements: Id](./reference-policies-elements-id.md)
- [IAM JSON policy elements: Statement](./reference-policies-elements-statement.md)
- [IAM JSON policy elements: Effect](./reference-policies-elements-effect.md)
- [AWS JSON policy elements: Principal](./reference-policies-elements-principal.md)
- [AWS JSON policy elements: NotPrincipal](./reference-policies-elements-notprincipal.md)
- [IAM JSON policy elements: Action](./reference-policies-elements-action.md)
- [IAM JSON policy elements: NotAction](./reference-policies-elements-notaction.md)
- [IAM JSON policy elements: Resource](./reference-policies-elements-resource.md)
- [IAM JSON policy elements: NotResource](./reference-policies-elements-notresource.md)
- [IAM JSON policy elements: Condition](./reference-policies-elements-condition.md)
