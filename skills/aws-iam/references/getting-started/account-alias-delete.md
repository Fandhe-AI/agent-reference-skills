---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/account-alias-delete.html
---

# Deleting an account alias

## Signature / Usage

To perform the following steps, you must have at least the following IAM permissions:
- `iam:ListAccountAliases`
- `iam:DeleteAccountAlias`

### To delete an account alias

#### Console

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane, choose **Dashboard**.

1. In the **AWS Account** section, next to **Account Alias**, choose **Delete**. 

#### AWS CLI

To delete an AWS account ID alias, run the following command:
- [`aws iam delete-account-alias`](https://docs.aws.amazon.com/cli/latest/reference/iam/delete-account-alias.html)

To confirm that the account alias is deleted, attempt to display your AWS account ID alias, by running the following command: 
- [`aws iam list-account-aliases`](https://docs.aws.amazon.com/cli/latest/reference/iam/list-account-aliases.html)

#### API

To delete an AWS account ID alias, call the following operation:
- [`DeleteAccountAlias`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_DeleteAccountAlias.html) 

To confirm that the account alias is deleted attempt to display your AWS account ID alias, by calling the following operation:
- [`ListAccountAliases`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_ListAccountAliases.html) 

> [!NOTE]
> After deleting your account alias, the only sign-in URL for your account is based off your account ID. Any attempts to connect to the alias URL will fail and are not redirected.

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/console-account-alias.html

```yaml
https://{{Your_Account_ID}}.signin.aws.amazon.com/console/
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/account-alias-delete.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/account-alias-delete.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/console-account-alias.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page describes deleting an account alias, after which the sign-in URL uses the account ID again, and the borrowed snippet is the account ID sign-in URL format from the page on using an alias for the account ID.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [getting-started](./README.md)
- [Creating an account alias](./account-alias-create.md)
- [Plan access to your AWS account](./gs-identities.md)
