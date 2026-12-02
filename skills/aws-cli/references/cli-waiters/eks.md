---
source: https://docs.aws.amazon.com/cli/latest/reference/eks/wait/index.html
---

# aws eks wait

## Signature / Usage

Wait until a particular condition is satisfied. Each subcommand polls an API until the listed requirement is met.

### addon-active

Wait until JMESPath query addon.status returns ACTIVE when polling with `describe-addon`. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/eks-2017-11-01/DescribeAddon)

#### Synopsis

```
  addon-active
--cluster-name <value>
--addon-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Examples

**To wait for an add-on running in the Amazon EKS cluster to become ACTIVE**

The following `wait addon-active` example command waits for an add-on named `aws-efs-csi-driver` running in the Amazon EKS cluster named `my-eks-cluster` to become `ACTIVE`.

```bash
aws eks wait addon-active \
    --cluster-name my-eks-cluster \
    --addon-name aws-efs-csi-driver
```

This command produces no output.

For more information, see [Create an Amazon EKS add-on](https://docs.aws.amazon.com/eks/latest/userguide/creating-an-add-on.html) in the *Amazon EKS User Guide*.

#### Output

None

### addon-deleted

Wait until ResourceNotFoundException is thrown when polling with `describe-addon`. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/eks-2017-11-01/DescribeAddon)

#### Synopsis

```
  addon-deleted
--cluster-name <value>
--addon-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Examples

**To wait for an add-on running in the Amazon EKS cluster to be deleted**

The following `wait addon-deleted` example command waits until `ResourceNotFoundException` is thrown when polling with describe-addon for an add-on named `aws-efs-csi-driver` running in the Amazon EKS cluster named `my-eks-cluster`.

```bash
aws eks wait addon-deleted \
    --cluster-name my-eks-cluster \
    --addon-name aws-efs-csi-driver
```

This command produces no output.

For more information, see [Remove an Amazon EKS add-on from a cluster](https://docs.aws.amazon.com/eks/latest/userguide/removing-an-add-on.html) in the *Amazon EKS User Guide*.

#### Output

None

### certificate-authority-update-complete

Wait until JMESPath query update.status returns Successful when polling with `describe-update`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/eks-2017-11-01/DescribeUpdate)

#### Synopsis

```
  certificate-authority-update-complete
--name <value>
--update-id <value>
[--nodegroup-name <value>]
[--addon-name <value>]
[--capability-name <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Output

None

### cluster-active

Wait until JMESPath query cluster.status returns ACTIVE when polling with `describe-cluster`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/eks-2017-11-01/DescribeCluster)

#### Synopsis

```
  cluster-active
--name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Examples

**To wait for an Amazon EKS cluster to become ACTIVE**

The following `wait cluster-active` example command waits for an Amazon EKS cluster named `my-eks-cluster` status to become `ACTIVE`.

```bash
aws eks wait cluster-active \
    --name my-eks-cluster
```

This command produces no output.

For more information, see [Create an Amazon EKS cluster](https://docs.aws.amazon.com/eks/latest/userguide/create-cluster.html) in the *Amazon EKS User Guide*.

#### Output

None

### cluster-deleted

Wait until ResourceNotFoundException is thrown when polling with `describe-cluster`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/eks-2017-11-01/DescribeCluster)

#### Synopsis

```
  cluster-deleted
--name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Examples

**To wait until Amazon EKS cluster is deleted**

The following `wait cluster-deleted` example command waits until `ResourceNotFoundException` is thrown when polling with `describe-cluster` for Amazon EKS cluster named `my-eks-cluster`.

```bash
aws eks wait cluster-deleted \
    --name my-eks-cluster
```

This command produces no output.

For more information, see [Delete a cluster](https://docs.aws.amazon.com/eks/latest/userguide/delete-cluster.html) in the *Amazon EKS User Guide*.

#### Output

None

### fargate-profile-active

Wait until JMESPath query fargateProfile.status returns ACTIVE when polling with `describe-fargate-profile`. It will poll every 10 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/eks-2017-11-01/DescribeFargateProfile)

#### Synopsis

```
  fargate-profile-active
--cluster-name <value>
--fargate-profile-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Examples

**To wait for an fargate-profile running in the Amazon EKS cluster to become ACTIVE**

The following `wait fargate-profile-active` example command waits for an fargate-profile named `my-fargate-profile` running in the Amazon EKS cluster named `my-eks-cluster` to be `ACTIVE`.

```bash
aws eks wait fargate-profile-active \
    --cluster-name my-eks-cluster \
    --fargate-profile-name my-fargate-profile
```

This command produces no output.

For more information, see [Define which Pods use AWS Fargate when launched](https://docs.aws.amazon.com/eks/latest/userguide/fargate-profile.html) in the *Amazon EKS User Guide*.

#### Output

None

### fargate-profile-deleted

Wait until ResourceNotFoundException is thrown when polling with `describe-fargate-profile`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 60 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/eks-2017-11-01/DescribeFargateProfile)

#### Synopsis

```
  fargate-profile-deleted
--cluster-name <value>
--fargate-profile-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Examples

**To wait for an fargate-profile running in the Amazon EKS cluster to become deleted**

The following `wait fargate-profile-deleted` example command waits until `ResourceNotFoundException` is thrown when polling with describe-fargate-profile for an fargate-profile named `my-fargate-profile` running in the Amazon EKS cluster named `my-eks-cluster`.

```bash
aws eks wait fargate-profile-deleted \
    --cluster-name my-eks-cluster \
    --fargate-profile-name my-fargate-profile
```

This command produces no output.

For more information, see [Delete a Fargate profile](https://docs.aws.amazon.com/eks/latest/userguide/delete-fargate-profile.html) in the *Amazon EKS User Guide*.

#### Output

None

### nodegroup-active

Wait until JMESPath query nodegroup.status returns ACTIVE when polling with `describe-nodegroup`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 80 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/eks-2017-11-01/DescribeNodegroup)

#### Synopsis

```
  nodegroup-active
--cluster-name <value>
--nodegroup-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Examples

**Example 8: To wait for an nodegroup running in the Amazon EKS cluster to become ACTIVE**

The following `wait nodegroup-active` example command waits for an nodegroup named `my-nodegroup` running in the Amazon EKS cluster named `my-eks-cluster` to be Active.

```bash
aws eks wait nodegroup-active \
    --cluster-name my-eks-cluster \
    --nodegroup-name my-nodegroup
```

This command produces no output.

For more information, see [Create a managed node group for your cluster](https://docs.aws.amazon.com/eks/latest/userguide/create-managed-node-group.html) in the *Amazon EKS User Guide*.

#### Output

None

### nodegroup-deleted

Wait until ResourceNotFoundException is thrown when polling with `describe-nodegroup`. It will poll every 30 seconds until a successful state has been reached. This will exit with a return code of 255 after 40 failed checks.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/eks-2017-11-01/DescribeNodegroup)

#### Synopsis

```
  nodegroup-deleted
--cluster-name <value>
--nodegroup-name <value>
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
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

#### Examples

**To wait for an nodegroup running in the Amazon EKS cluster to become deleted**

The following `wait nodegroup-deleted` example command waits until `ResourceNotFoundException` is thrown when polling with describe-nodegroup for an nodegroup named `my-nodegroup` running in the Amazon EKS cluster named `my-eks-cluster`.

```bash
aws eks wait nodegroup-deleted \
    --cluster-name my-eks-cluster \
    --nodegroup-name my-nodegroup
```

This command produces no output.

For more information, see [Delete a managed node group from your cluster](https://docs.aws.amazon.com/eks/latest/userguide/delete-managed-node-group.html) in the *Amazon EKS User Guide*.

#### Output

None

## Options / Props

### addon-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-name` | string | yes | The name of your cluster.<br>Constraints:<br>- min: `1`<br>- max: `100`<br>- pattern: `^[0-9A-Za-z][A-Za-z0-9\-_]*` |
| `--addon-name` | string | yes | The name of the add-on. The name must match one of the names returned by [`ListAddons`](https://docs.aws.amazon.com/eks/latest/APIReference/API_ListAddons.html) . |

### addon-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-name` | string | yes | The name of your cluster.<br>Constraints:<br>- min: `1`<br>- max: `100`<br>- pattern: `^[0-9A-Za-z][A-Za-z0-9\-_]*` |
| `--addon-name` | string | yes | The name of the add-on. The name must match one of the names returned by [`ListAddons`](https://docs.aws.amazon.com/eks/latest/APIReference/API_ListAddons.html) . |

### certificate-authority-update-complete

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--name` | string | yes | The name of the Amazon EKS cluster associated with the update. |
| `--update-id` | string | yes | The ID of the update to describe. |
| `--nodegroup-name` | string | no | The name of the Amazon EKS node group associated with the update. This parameter is required if the update is a node group update. |
| `--addon-name` | string | no | The name of the add-on. The name must match one of the names returned by [`ListAddons`](https://docs.aws.amazon.com/eks/latest/APIReference/API_ListAddons.html) . This parameter is required if the update is an add-on update. |
| `--capability-name` | string | no | The name of the capability for which you want to describe updates. |

### cluster-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--name` | string | yes | The name of your cluster. |

### cluster-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--name` | string | yes | The name of your cluster. |

### fargate-profile-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-name` | string | yes | The name of your cluster. |
| `--fargate-profile-name` | string | yes | The name of the Fargate profile to describe. |

### fargate-profile-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-name` | string | yes | The name of your cluster. |
| `--fargate-profile-name` | string | yes | The name of the Fargate profile to describe. |

### nodegroup-active

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-name` | string | yes | The name of your cluster. |
| `--nodegroup-name` | string | yes | The name of the node group to describe. |

### nodegroup-deleted

| Name | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-name` | string | yes | The name of your cluster. |
| `--nodegroup-name` | string | yes | The name of the node group to describe. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/eks/wait/index.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/eks/wait/index.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/eks/wait/addon-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/eks/wait/addon-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/eks/wait/addon-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/eks/wait/addon-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/eks/wait/certificate-authority-update-complete.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/eks/wait/certificate-authority-update-complete.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/eks/wait/cluster-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/eks/wait/cluster-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/eks/wait/cluster-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/eks/wait/cluster-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/eks/wait/fargate-profile-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/eks/wait/fargate-profile-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/eks/wait/fargate-profile-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/eks/wait/fargate-profile-deleted.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/eks/wait/nodegroup-active.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/eks/wait/nodegroup-active.md; retrieved 2026-12-02)
- Source: https://docs.aws.amazon.com/cli/latest/reference/eks/wait/nodegroup-deleted.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/eks/wait/nodegroup-deleted.md; retrieved 2026-12-02)
- Generated from the AWS CLI v2 command reference pages above: descriptions, synopses, options, examples and output are copied verbatim. The Global Options section, the shared `--cli-input-json` / `--cli-input-yaml` and `--generate-cli-skeleton` options and the shared note at the top of each Examples section are omitted because they are the same on every command page.
- Cross-checked against the waiter definitions of botocore 1.44.15 (`botocore/data/eks/2017-11-01/waiters-2.json`): waiter names, polling interval, maximum attempts and polled operation.
- Corrected from the official docs: 3 reStructuredText link(s) that the Markdown twin renders with the `.html` extension outside the link target are written as Markdown links to the `.html` page.

## Related

- [cli-waiters](./README.md)
