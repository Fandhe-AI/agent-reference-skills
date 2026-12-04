---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_effect.html
---

# IAM JSON policy elements: Effect

## Signature / Usage

The `Effect` element is required and specifies whether the statement results in an allow or an explicit deny. Valid values for `Effect` are `Allow` and `Deny`. The `Effect` value is case sensitive. 

```json
"Effect":"Allow"
```

By default, access to resources is denied. To allow access to a resource, you must set the `Effect` element to `Allow`. To override an allow (for example, to override an allow that is otherwise in force), you set the `Effect` element to `Deny`. For more information, see [Policy evaluation logic](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_evaluation-logic.html).

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_effect.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_effect.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)

## Related

- [reference](./README.md)
- [IAM JSON policy element reference](./reference-policies-elements.md)
- [IAM JSON policy elements: Version](./reference-policies-elements-version.md)
- [IAM JSON policy elements: Id](./reference-policies-elements-id.md)
- [IAM JSON policy elements: Statement](./reference-policies-elements-statement.md)
- [IAM JSON policy elements: Sid](./reference-policies-elements-sid.md)
- [AWS JSON policy elements: Principal](./reference-policies-elements-principal.md)
- [AWS JSON policy elements: NotPrincipal](./reference-policies-elements-notprincipal.md)
- [IAM JSON policy elements: Action](./reference-policies-elements-action.md)
- [IAM JSON policy elements: NotAction](./reference-policies-elements-notaction.md)
- [IAM JSON policy elements: Resource](./reference-policies-elements-resource.md)
- [IAM JSON policy elements: NotResource](./reference-policies-elements-notresource.md)
- [IAM JSON policy elements: Condition](./reference-policies-elements-condition.md)
