---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags_workload-identity.html
---

# Tag agent and workload identity resources

## Signature / Usage

> [!NOTE]
> Agent and workload identity is in preview release for AWS Identity and Access Management (IAM) and is subject to change.

You can tag workload identity providers and workload identity templates when you create them or afterward. To tag a resource when you create it, you need the matching tag permission, such as `iam:TagWorkloadIdentityProvider`, in addition to the create permission.

You can use `aws:ResourceTag/<key>` to control access to these resources, and `aws:RequestTag/<key>` and `aws:TagKeys` to control tagging. In an attestation policy, `aws:ResourceTag/<key>` refers to the tags of the template that the policy is attached to.

Tags don't carry over when you delete a resource and create a new one with the same name. For an organization-level resource, only its owner can tag it.

Tag keys on these resources must use a single casing. If a key differs from another key only in case, such as `env` and `ENV`, IAM rejects the request with `InvalidInput` (`InvalidInputException` in the SDKs). This applies when you create a resource with tags and when you tag it later. To change a key's casing, remove the key and then add it with the new casing.

### AWS CLI

```bash
aws iam tag-workload-identity-template \
    --workload-identity-template-arn arn:aws:iam::111122223333:workload-identity-template/eks-prod-1 \
    --tags Key=team,Value=payments
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags_workload-identity.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags_workload-identity.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)

## Related

- [identities](./README.md)
- [Tags for AWS Identity and Access Management resources](./id-tags.md)
