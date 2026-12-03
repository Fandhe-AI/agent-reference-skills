---
source: https://docs.aws.amazon.com/cli/latest/reference/emr-containers/delete-role-associations.html
---

# delete-role-associations

## Signature / Usage

### Description

Deletes role associations of given IAM role with EMR service accounts such that it will be removed from Amazon EMR on EKS with the given namespace from the given EKS cluster.

Note:
The command would dissociate EMR service accounts with provided IAM role from EKS pod identity:

- “emr-containers-sa-%(FRAMEWORK)s-%(COMPONENT)s-%(AWS_ACCOUNT_ID)s-%(BASE36_ENCODED_ROLE_NAME)s”

Here:

```
<FRAMEWORK> = EMR on EKS framework such as spark, flink, livy
<COMPONENT> = Task component for the framework. Such as client, driver, executor for spark; flink-operator, jobmanager, taskmanager for flink.
<AWS_ACCOUNT_ID> = AWS Account ID of the EKS cluster
<BASE36_ENCODED_ROLE_NAME> = Base36 encoded form of the IAM Role name
```

You can use the **–type** option to select which submission model to dissociate.

You can use the **–operator-namespace** option if your operator/livy jobs are running in a different operator namespace other than your job/application namespace. **–namespace** should be the Job/Application Namespace, and this option is for operator namespace to dissociate operator/livy service account.

You can use the **–service-account-name** option to dissociate a custom service account with the role.

### Synopsis

```
  delete-role-associations
--cluster-name <value>
--namespace <value>
--role-name <value>
[--type <value>]
[--operator-namespace <value>]
[--service-account-name <value>]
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

**To delete role associations of an IAM Role with EMR service accounts**

The following `delete-role-associations` example deletes EKS pod identity associations of a role named **example_iam_role** with EMR service accounts such that it can be removed from Amazon EMR on EKS with
**example_namespace** namespace from an EKS cluster named **example_cluster**.

EKS allows associations with non existing resources (namespace, service account), so EMR on EKS suggest to delete the associations if the namespace is deleted or the role is not in use to release the space for other associations.

```bash
aws emr-containers delete-role-associations \
    --cluster-name example_cluster \
    --namespace example_namespace \
    --role-name example_iam_role
```

Output:

```json
[
    {
        "clusterName": "example_cluster",
        "namespace": "example_namespace",
        "serviceAccount": "emr-spark-client-service-account-example",
        "roleArn": "arn:aws:iam::123456789012:role/example_iam_role",
        "associationArn": "arn:aws:eks:us-west-2:123456789012:podidentityassociation/example_cluster/a-bgyr1umgdmrk1kdtq",
        "associationId": "a-bgyr1umgdmrk1kdtq",
        "tags": {},
        "createdAt": "2022-11-15T10:49:00+00:00",
        "modifiedAt": "2022-11-15T10:49:00+00:00"
    },
    {
        "clusterName": "example_cluster",
        "namespace": "example_namespace",
        "serviceAccount": "emr-spark-driver-service-account-example",
        "roleArn": "arn:aws:iam::123456789012:role/example_iam_role",
        "associationArn": "arn:aws:eks:us-west-2:123456789012:podidentityassociation/example_cluster/b-bgyr1umgdmrk1kdtq",
        "associationId": "b-bgyr1umgdmrk1kdtq",
        "tags": {},
        "createdAt": "2022-11-15T10:49:00+00:00",
        "modifiedAt": "2022-11-15T10:49:00+00:00"
    },
    {
        "clusterName": "example_cluster",
        "namespace": "example_namespace",
        "serviceAccount": "emr-spark-executor-service-account-example",
        "roleArn": "arn:aws:iam::123456789012:role/example_iam_role",
        "associationArn": "arn:aws:eks:us-west-2:123456789012:podidentityassociation/example_cluster/c-bgyr1umgdmrk1kdtq",
        "associationId": "c-bgyr1umgdmrk1kdtq",
        "tags": {},
        "createdAt": "2022-11-15T10:49:00+00:00",
        "modifiedAt": "2022-11-15T10:49:00+00:00"
    }
]
```

For more information, see [Option 1: Enable EKS Pod Identity on the EKS Cluster](https://docs.aws.amazon.com/emr/latest/EMR-on-EKS-DevelopmentGuide/setting-up-enable-IAM.html) in the *Amazon EMR on EKS Development Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-name` | string | yes | Specify the name of the Amazon EKS cluster with which the IAM Role would be dissociated. |
| `--namespace` | string | yes | Specify the job/application namespace from the Amazon EKS cluster with which the IAM Role would be dissociated. |
| `--role-name` | string | yes | Specify the IAM Role name that you want to dissociate with Amazon EMR on EKS. |
| `--type` | string | no | Specify the Amazon EMR on EKS submission model and choose service accounts that you want to dissociate from Amazon EMR on EKS. The default is start_job_run. Supported types: start_job_run, interactive_endpoint, spark_operator, flink_operator, livy. |
| `--operator-namespace` | string | no | Specify the namespace under which you want to dissociate the operator service account from the IAM role. Default to the job/application namespace specified. Note: If jobs are running in a different namespace than the operator installation namespace, this parameter needs to be set as the namespace that the operator is running on. |
| `--service-account-name` | string | no | Specify the service account name that you want to dissociate with the IAM role. By default, Amazon EMR on EKS service accounts will be used for association. |

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/emr-containers/delete-role-associations.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr-containers/delete-role-associations.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are in the Options / Props table (one row per option, first paragraph of the description); the remaining paragraphs, lists and code of an option are kept verbatim under a `###` heading named after the option.
- This command deletes the EKS Pod Identity associations it targets; confirm the cluster, namespace, and role before running it.

## Related

- [cli-service-customizations](./README.md)
- [emr-containers-create-role-associations](./emr-containers-create-role-associations.md)
- [emr-containers-update-role-trust-policy](./emr-containers-update-role-trust-policy.md)
