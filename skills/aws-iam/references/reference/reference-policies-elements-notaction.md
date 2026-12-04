---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_notaction.html
---

# IAM JSON policy elements: NotAction

## Signature / Usage

`NotAction` is an advanced policy element that explicitly matches everything *except* the specified list of actions. Using `NotAction` can result in a shorter policy by listing only a few actions that should not match, rather than including a long list of actions that will match. Actions specified in `NotAction` are not impacted by the `Allow` or `Deny` effect in a policy statement. This, in turn, means that all of the applicable actions or services that are not listed are allowed if you use the `Allow` effect. In addition, such unlisted actions or services are denied if you use the `Deny` effect. When you use `NotAction` with the `Resource` element, you provide scope for the policy. This is how AWS determines which actions or services are applicable. For more information, see the following example policy. 

**NotAction with Allow** 

You can use the `NotAction` element in a statement with `"Effect": "Allow"` to provide access to all of the actions in an AWS service, except for the actions specified in `NotAction`. You can use it with the `Resource` element to provide scope for the policy, limiting the allowed actions to the actions that can be performed on the specified resource.

The following example allows users to access all of the Amazon S3 actions that can be performed on any S3 resource *except* for deleting a bucket. This policy also does not allow actions in other services, because other service actions are not applicable to the S3 resources.

```json
"Effect": "Allow",
"NotAction": "s3:DeleteBucket",
"Resource": "arn:aws:s3:::*",
```

Sometimes, you might want to allow access to a large number of actions. By using the `NotAction` element you effectively reverse the statement, resulting in a shorter list of actions. For example, because AWS has so many services, you might want to create a policy that allows the user to do everything except access IAM actions.

The following example allows users to access every action in every AWS service except for IAM.

```json
"Effect": "Allow",
"NotAction": "iam:*",
"Resource": "*"
```

Be careful using the `NotAction` element and `"Effect": "Allow"` in the same statement or in a different statement within a policy. `NotAction` matches all services and actions that are not explicitly listed or applicable to the specified resource, and could result in granting users more permissions than you intended.

**NotAction with Deny**

You can use the `NotAction` element in a statement with `"Effect": "Deny"` to deny access to all of the listed resources except for the actions specified in the `NotAction` element. This combination does not allow the listed items, but instead explicitly denies the actions not listed. You must still allow actions that you want to allow.

The following conditional example denies access to non-IAM actions if the user is not signed in using MFA. If the user is signed in with MFA, then the `"Condition"` test fails and the final `"Deny"` statement has no effect. Note, however, that this would not grant the user access to any actions; it would only explicitly deny all other actions except IAM actions.

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [{
        "Sid": "DenyAllUsersNotUsingMFA",
        "Effect": "Deny",
        "NotAction": "iam:*",
        "Resource": "*",
        "Condition": {"BoolIfExists": {"aws:MultiFactorAuthPresent": "false"}}
    }]
}
```

For an example policy that denies access to actions outside of specific Regions, except for actions from specific services, see [AWS: Denies access to AWS based on the requested Region](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_examples_aws_deny-requested-region.html).

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_notaction.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_notaction.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the `"Resource": "*"` in the example is deliberate for a protective Deny (the MFA requirement should cover every resource); narrowing it would leave the unmatched resources unprotected. Apply least-privilege narrowing of `Resource` and `Action` to Allow statements, and decide the scope of a Deny by the range you want protected.

## Related

- [reference](./README.md)
- [IAM JSON policy element reference](./reference-policies-elements.md)
- [IAM JSON policy elements: Version](./reference-policies-elements-version.md)
- [IAM JSON policy elements: Id](./reference-policies-elements-id.md)
- [IAM JSON policy elements: Statement](./reference-policies-elements-statement.md)
- [IAM JSON policy elements: Sid](./reference-policies-elements-sid.md)
- [IAM JSON policy elements: Effect](./reference-policies-elements-effect.md)
- [AWS JSON policy elements: Principal](./reference-policies-elements-principal.md)
- [AWS JSON policy elements: NotPrincipal](./reference-policies-elements-notprincipal.md)
- [IAM JSON policy elements: Action](./reference-policies-elements-action.md)
- [IAM JSON policy elements: Resource](./reference-policies-elements-resource.md)
- [IAM JSON policy elements: NotResource](./reference-policies-elements-notresource.md)
- [IAM JSON policy elements: Condition](./reference-policies-elements-condition.md)
