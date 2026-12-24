---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/important-notes.html
---

# Important reference notes for AWS SAM

## Signature / Usage

This section contains important notes and announcements for AWS Serverless Application Model (AWS SAM).

### Important notes for 2023

#### October 2023

##### AWS SAM CLI discontinuing support for Python 3.7

*Published on 2023-10-20*

Python 3.7 received end-of-life status in June of 2023. The AWS SAM CLI will discontinue support for Python 3.7 on October 24, 2023. For more information, see the [announcement](https://github.com/aws/aws-sam-cli/issues/5889) at the *aws-sam-cli GitHub repository*.

This change impacts the following users:
- If you use Python 3.7 and install the AWS SAM CLI through `pip`.
- If you use the `aws-sam-cli` as a library and build your application with Python 3.7.

Snippet taken from https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/manage-sam-cli-versions.html (retrieved 2026-12-24), the command that installs the AWS SAM CLI through `pip`:

```
(venv) $ pip install --upgrade aws-sam-cli
```

If you install and manage the AWS SAM CLI through another method, you are not affected.

For impacted users, we recommend that you upgrade your development environment to Python 3.8 or newer.

This change does not affect support for the Python 3.7 AWS Lambda runtime environment. For more information, see [Runtime deprecation policy](https://docs.aws.amazon.com/lambda/latest/dg/lambda-runtimes.html#runtime-support-policy) in the *AWS Lambda Developer Guide*.

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/important-notes.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/important-notes.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Mechanical change: heading levels are shifted under the template sections; the **Topics** link lists are omitted; list markers `+` are written as `-` followed by one space; non-breaking spaces are written as spaces; the wording is unchanged.
- The source page has no code. The snippet above is copied from the page that covers installing the AWS SAM CLI with `pip`.

## Related

- [README](./README.md)
- [Image repositories for AWS SAM](./serverless-image-repositories.md)
