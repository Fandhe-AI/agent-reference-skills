---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-keys_required-permissions.html
---

# Permissions required to manage access keys

## Signature / Usage

> [!NOTE]
> `iam:TagUser` is an optional permission for adding and editing descriptions for the access key. For more information, see [Tag IAM users](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_tags_users.html)

To create access keys for your own IAM user, you must have the permissions from the following policy:

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "CreateOwnAccessKeys",
            "Effect": "Allow",
            "Action": [
                "iam:CreateAccessKey",
                "iam:GetUser",
                "iam:ListAccessKeys",
                "iam:TagUser"
            ],
            "Resource": "arn:aws:iam::*:user/${aws:username}"
        }
    ]
}
```

To update access keys for your own IAM user, you must have the permissions from the following policy:

### JSON

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Sid": "ManageOwnAccessKeys",
            "Effect": "Allow",
            "Action": [
                "iam:CreateAccessKey",
                "iam:DeleteAccessKey",
                "iam:GetAccessKeyLastUsed",
                "iam:GetUser",
                "iam:ListAccessKeys",
                "iam:UpdateAccessKey",
                "iam:TagUser"
            ],
            "Resource": "arn:aws:iam::*:user/${aws:username}"
        }
    ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/access-keys_required-permissions.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/access-keys_required-permissions.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Caution: the policies are scoped to the caller's own user ARN (`arn:aws:iam::*:user/${aws:username}`); do not widen the resource to other users unless required.

## Related

- [identities](./README.md)
- [Control the use of access keys by attaching an inline policy to an IAM user](./access-keys-inline-policy.md)
- [How IAM users can manage their own access keys](./access-key-self-managed.md)
