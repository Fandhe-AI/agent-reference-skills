---
source: https://docs.aws.amazon.com/boto3/latest/guide/iam-examples.html
---

# AWS Identity and Access Management examples

## Signature / Usage

AWS Identity and Access Management (IAM) is a web service that enables Amazon Web Services (AWS)
customers to manage users and user permissions in AWS. The service is targeted at organizations with
multiple users or systems in the cloud that use AWS products such as Amazon EC2, Amazon SimpleDB, and
the AWS Management Console. With IAM, you can centrally manage users, security credentials such as
access keys, and permissions that control which AWS resources users can access.

You can use the following examples to access AWS Identity and Access Management (IAM) using the
Amazon Web Services (AWS) SDK for Python.
For more information about IAM,  see the `IAM documentation <http://aws.amazon.com/documentation/iam/>`_.

Snippet taken from https://docs.aws.amazon.com/boto3/latest/guide/iam-example-managing-users.html

```python
import boto3

# Create IAM client
iam = boto3.client('iam')

# List users with the pagination interface
paginator = iam.get_paginator('list_users')
for response in paginator.paginate():
    print(response)
```

## Notes

- Source: https://docs.aws.amazon.com/boto3/latest/guide/iam-examples.html (reStructuredText source https://github.com/boto/boto3/blob/1.44.15/docs/source/guide/iam-examples.rst, tag 1.44.15; retrieved 2026-12-02)
- Snippet taken from https://docs.aws.amazon.com/boto3/latest/guide/iam-example-managing-users.html (retrieved 2026-12-02): listing IAM users with a paginator is a read-only example of the IAM client calls shown in this section.

## Related

- [boto3-examples](./README.md)
- [iam-example-managing-users](./iam-example-managing-users.md)
- [iam-example-policies](./iam-example-policies.md)
- [iam-example-managing-access-keys](./iam-example-managing-access-keys.md)
- [iam-example-server-certificates](./iam-example-server-certificates.md)
- [iam-example-managing-account-aliases](./iam-example-managing-account-aliases.md)
