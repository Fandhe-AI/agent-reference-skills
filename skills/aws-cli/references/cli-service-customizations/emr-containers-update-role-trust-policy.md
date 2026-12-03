---
source: https://docs.aws.amazon.com/cli/latest/reference/emr-containers/update-role-trust-policy.html
---

# update-role-trust-policy

## Signature / Usage

### Description

Updates the trust policy of given IAM role such that it can be used with Amazon EMR on EKS with the given namespace from the given EKS cluster.

Note:
: To use the IAM Role with Amazon EMR on EKS, OIDC identity provider also needs to be created for the EKS cluster.
  This can be done using `eksctl utils associate-iam-oidc-provider --cluster <cluster_name> --approve` command.
  For information about installing or upgrading eksctl, see [Installing or upgrading eksctl](https://docs.aws.amazon.com/eks/latest/userguide/eksctl.html) in the *Amazon EKS User Guide*.

The command would merge the existing trust policy of the role with the below trust policy:

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Principal": {
                "Federated": "arn:aws:iam::<AWS_ACCOUNT_ID>:oidc-provider/<OIDC_PROVIDER>"
            },
            "Action": "sts:AssumeRoleWithWebIdentity",
            "Condition": {
                "StringLike": {
                    "<OIDC_PROVIDER>:sub": "system:serviceaccount:<NAMESPACE>:emr-containers-sa-*-*-<AWS_ACCOUNT_ID>-<BASE36_ENCODED_ROLE_NAME>"
                }
            }
        }
    ]
}
```

Here:

```
<AWS_ACCOUNT_ID> = AWS Account ID of the EKS cluster
<OIDC_PROVIDER> = OIDC Identity Provider for the EKS cluster
<NAMESPACE> = Namespace of the EKS cluster
<BASE36_ENCODED_ROLE_NAME> = Base36 encoded form of the IAM Role name
```

You can use the **–dry-run** option to print the merged trust policy document to stdout instead of updating the role trust policy directly.

### Synopsis

```
  update-role-trust-policy
--cluster-name <value>
--namespace <value>
--role-name <value>
[--iam-endpoint <value>]
[--dry-run]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Examples

#### NOTE
To use the following examples, you must have the AWS CLI installed and configured. See the [Getting started guide](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-getting-started.html) in the *AWS CLI User Guide* for more information.

Unless otherwise stated, all examples have unix-like quotation rules. These examples will need to be adapted to your terminal’s quoting rules. See [Using quotation marks with strings](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-quoting-strings.html) in the *AWS CLI User Guide* .

**To update the trust policy of an IAM Role to be used with Amazon EMR on EKS**

The following `update-role-trust-policy` example updates the trust policy of a role named **example_iam_role** such that it can be used with Amazon EMR on EKS with
**example_namespace** namespace from an EKS cluster named **example_cluster**.

```bash
aws emr-containers update-role-trust-policy \
    --cluster-name example_cluster \
    --namespace example_namespace \
    --role-name example_iam_role
```

If the trust policy has already been updated, the command displays the following output.

Output:

```
Trust policy statement already exists for role example_iam_role. No changes were made!
```

If the trust policy has not been updated yet, the command displays the following output.

Output:

```
Successfully updated trust policy of role example_iam_role.
```

For more information, see [Update the trust policy of the job execution role](https://docs.aws.amazon.com/emr/latest/EMR-on-EKS-DevelopmentGuide/setting-up-trust-policy.html) in the *Amazon EMR on EKS Development Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-name` | string | yes | Specify the name of the Amazon EKS cluster with which the IAM Role would be used. |
| `--namespace` | string | yes | Specify the namespace from the Amazon EKS cluster with which the IAM Role would be used. |
| `--role-name` | string | yes | Specify the IAM Role name that you want to usewith Amazon EMR on EKS. |
| `--iam-endpoint` | string | no | The IAM endpoint to call for updating the role trust policy. This is optional and should only bespecified when a custom endpoint should be calledfor IAM operations. |
| `--dry-run` | boolean | no | Print the merged trust policy document tostdout instead of updating the role trustpolicy directly. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/emr-containers/update-role-trust-policy.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr-containers/update-role-trust-policy.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are in the Options / Props table (one row per option, first paragraph of the description); the remaining paragraphs, lists and code of an option are kept verbatim under a `###` heading named after the option.
- This command modifies the trust policy of an IAM role; review the resulting trust relationship before using the role.

## Related

- [cli-service-customizations](./README.md)
- [emr-containers-create-role-associations](./emr-containers-create-role-associations.md)
- [emr-containers-delete-role-associations](./emr-containers-delete-role-associations.md)
