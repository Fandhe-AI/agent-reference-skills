---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/account-alias-create.html
---

# Creating an account alias

## Signature / Usage

To perform the following steps, you must have at least the following IAM permissions:
- `iam:ListAccountAliases`
- `iam:CreateAccountAlias`

### To create an AWS account alias

#### Console

1. Sign in to the AWS Management Console and open the IAM console at [https://console.aws.amazon.com/iam/](https://console.aws.amazon.com/iam/).

1. In the navigation pane, choose **Dashboard**.

1. In the **AWS Account** section, next to **Account Alias**, choose **Create**. If an alias already exists, then choose **Edit**.

1. In the dialog box, enter the name you want to use for your alias, then choose **Save changes**.

#### AWS CLI

Run the following command:
- [`aws iam create-account-alias`](https://docs.aws.amazon.com/cli/latest/reference/iam/create-account-alias.html)

#### API

To create an alias for your AWS Management Console sign-in page URL, call the following operation:
- [`CreateAccountAlias`](https://docs.aws.amazon.com/IAM/latest/APIReference/API_CreateAccountAlias.html) 

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/console-account-alias.html

```yaml
https://{{Your_Account_Alias}}.signin.aws.amazon.com/console/
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/account-alias-create.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/account-alias-create.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/console-account-alias.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page describes creating an account alias, and the borrowed snippet is the sign-in URL format that uses the alias, from the page on using an alias for the account ID.
- Mechanical change: links that the Markdown twin wraps whole in a code span (a backtick before the opening bracket and after the closing parenthesis, so the link is not rendered) are written as links whose text is code-formatted, as on the rendered page; the text is unchanged.

## Related

- [getting-started](./README.md)
- [Using an alias for your AWS account ID](./console-account-alias.md)
- [Deleting an account alias](./account-alias-delete.md)
