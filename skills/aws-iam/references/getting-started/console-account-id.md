---
source: https://docs.aws.amazon.com/IAM/latest/UserGuide/console-account-id.html
---

# Viewing your AWS account ID

## Signature / Usage

If you are signed into the console, you can view the account ID for your AWS account using the following methods.

### To view your AWS account ID

#### Console

The AWS account ID is displayed when you go to the IAM **Dashboard** in the AWS account section. You can also view your account ID in the navigation bar at the upper right. Choose your user name, and the account ID is displayed above your user name.

#### AWS CLI

Use the following command to view your user ID, account ID, and your user ARN:
- [aws sts get-caller-identity](https://docs.aws.amazon.com/cli/latest/reference/sts/get-caller-identity.html)

#### API

Use the following API to view your user ID, account ID, and your user ARN:
- [GetCallerIdentity](https://docs.aws.amazon.com/STS/latest/APIReference/API_GetCallerIdentity.html) 

Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/console-account-alias.html

```yaml
https://{{Your_Account_ID}}.signin.aws.amazon.com/console/
```

## Notes

- Source: https://docs.aws.amazon.com/IAM/latest/UserGuide/console-account-id.html (Markdown twin https://docs.aws.amazon.com/IAM/latest/UserGuide/console-account-id.md; retrieved 2026-12-02; guide Document history latest entry 2026-12-01)
- Snippet taken from https://docs.aws.amazon.com/IAM/latest/UserGuide/console-account-alias.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because the page describes finding the account ID that is part of the default sign-in URL, and the borrowed snippet is the default sign-in URL format from the page on using an alias for the account ID.
- Images: the source page has diagrams or screenshots that are not reproduced here.

## Related

- [getting-started](./README.md)
- [Setting up your AWS account](./getting-started-account-iam.md)
- [Using an alias for your AWS account ID](./console-account-alias.md)
