---
source: https://docs.aws.amazon.com/cli/latest/reference/eks/get-token.html
---

# get-token

## Signature / Usage

### Description

Get a token for authentication with an Amazon EKS cluster. This can be used as an alternative to the aws-iam-authenticator.

### Synopsis

```
  get-token
[--cluster-name <value>]
[--role-arn <value>]
[--cluster-id <value>]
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

**Example 1: To get an authentication token for an Amazon EKS Cluster named \`my-eks-cluster\`**

The following `get-token` example gets an authentication token for an Amazon EKS Cluster named my-eks-cluster.

```bash
aws eks get-token \
    --cluster-name my-eks-cluster
```

Output:

```json
{
    "kind": "ExecCredential",
    "apiVersion": "client.authentication.k8s.io/v1beta1",
    "spec": {},
    "status": {
        "expirationTimestamp": "2024-04-11T20:59:56Z",
        "token": "k8s-aws-v1.EXAMPLE_TOKEN_DATA_STRING..."
    }
}
```

For more information, see [Connect kubectl to an EKS cluster by creating a kubeconfig file](https://docs.aws.amazon.com/eks/latest/userguide/create-kubeconfig.html) in the *Amazon EKS User Guide*.

**Example 2: To get an authentication token for an Amazon EKS Cluster named \`my-eks-cluster\` by assuming a role ARN for credentials when signing the token**

The following `get-token` example gets an authentication token for an Amazon EKS Cluster named my-eks-cluster by assuming this roleARN for credentials when signing the token.

```bash
aws eks get-token \
    --cluster-name my-eks-cluster \
    --role-arn arn:aws:iam::123456789012:role/eksctl-EKS-Linux-Cluster-v1-24-cluster-ServiceRole-j1k7AfTIQtnM
```

Output:

```json
{
    "kind": "ExecCredential",
    "apiVersion": "client.authentication.k8s.io/v1beta1",
    "spec": {},
    "status": {
        "expirationTimestamp": "2024-04-11T21:05:26Z",
        "token": "k8s-aws-v1.EXAMPLE_TOKEN_DATA_STRING..."
    }
}
```

For more information, see [Connect kubectl to an EKS cluster by creating a kubeconfig file](https://docs.aws.amazon.com/eks/latest/userguide/create-kubeconfig.html) in the *Amazon EKS User Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-name` | string | no | Specify the name of the Amazon EKS cluster to create a token for. (Note: for local clusters on AWS Outposts, please use –cluster-id parameter) |
| `--role-arn` | string | no | Assume this role for credentials when signing the token. Use this optional parameter when the credentials for signing the token differ from that of the current role session. Using this parameter results in new role session credentials that are used to sign the token. |
| `--cluster-id` | string | no | Specify the id of the Amazon EKS cluster to create a token for. (Note: for local clusters on AWS Outposts only) |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/eks/get-token.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/eks/get-token.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are in the Options / Props table (one row per option, first paragraph of the description); the remaining paragraphs, lists and code of an option are kept verbatim under a `###` heading named after the option.

## Related

- [cli-service-customizations](./README.md)
- [eks-update-kubeconfig](./eks-update-kubeconfig.md)
