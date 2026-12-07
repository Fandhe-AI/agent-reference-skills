---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-policy.html
---

# Viewing, editing or deleting access point policies

## Signature / Usage

You can use an AWS Identity and Access Management (IAM) access point policy to control the principal and resource that can access the access point. The access point scope manages the prefixes and API permissions for the access point. You can create, edit, and delete an access point policy using the AWS Command Line Interface, REST API, or AWS SDKs. For more information about access point scope, see [Manage the scope of your access points for directory buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-manage-scope.html).

> [!NOTE]
> Since directory buckets use session-based authorization, your policy must always include the `s3express:CreateSession` action.

### Using the S3 console

**To view, edit, or delete an access point policy**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the navigation bar on the top of the page, choose the name of the currently displayed AWS Region. Next, choose the Region that you want to list access points for.

1. In the navigation pane on the left side of the console, choose **Access points for directory buckets**.

1. (Optional) Search for access points by name. Only access points in your selected AWS Region will appear here.

1. Choose the name of the access point you want to manage.

1. Choose the **Permissions** tab.

1. To create or edit the access point policy, in **Access point policy**, choose **Edit**. Edit the policy. Choose **Save**.

1. To delete the access point policy, in **Access point policy**, choose **Delete**. In the **Delete access point policy** window, type **confirm** and choose **Delete**.

### Using the AWS CLI

You can use the `get-access-point-policy`, `put-access-point-policy`, and `delete-access-point-policy` commands to view, edit, or delete an access point policy. For more information, see [get-access-point-policy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/get-access-point-policy.html#get-access-point-policy), [put-access-point-policy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/put-access-point-policy.html#put-access-point-policy), or [delete-access-point-policy](https://awscli.amazonaws.com/v2/documentation/api/latest/reference/s3control/delete-access-point-policy.html#delete-access-point-policy) in the AWS CLI Command Reference.

### Using the REST API

You can use the REST API `GetAccessPointPolicy`, `DeleteAccessPointPolicy`, and `PutAccessPointPolicy` operations to view, delete, or edit an access point policy. For more information, see [PutAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessPointPolicy.html), [GetAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPointPolicy.html), or [DeleteAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPointPolicy.html) in the Amazon Simple Storage Service API Reference.

### Using the AWS SDKs

You can use the AWS SDKs to view, delete, or edit an access point policy. For more information, see the list of supported SDKs for [GetAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPointPolicy.html#API_control_PutAccessPointPolicy_SeeAlso), [DeleteAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPointPolicy.html#API_control_PutAccessPointPolicy_SeeAlso), and [PutAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessPointPolicy.html#API_control_PutAccessPointPolicy_SeeAlso) in the Amazon Simple Storage Service API Reference.

Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-tagging.html

Adapted (not in the official docs): the ARN prefix `arn:aws::s3express:` is written `arn:aws:s3express:` and the resource type `access-point/` is written `accesspoint/`.

```json
{
  "Version": "2012-10-17",
  "Statement": [
    {
      "Sid": "AllowObjectOperations",
      "Effect": "Allow",
      "Principal": {
        "AWS": "{{111122223333}}"
      },
      "Action": "s3express:CreateSession",
      "Resource": "arn:aws:s3express:{{region}}:{{111122223333}}:accesspoint/{{{{my-access-point}}}}",
      "Condition": {
        "StringEquals": {
          "aws:ResourceTag/project": "${aws:PrincipalTag/project}"
        }
      }
    }
  ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-policy.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets-policy.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Snippet taken from https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-db-tagging.html (retrieved 2026-12-02): the source page has no code, so a snippet from a related page of this skill is borrowed because it is an access point policy (example 1.2, "Access Point policy to restrict operations on the bucket using tags") for an access point for directory buckets.
- Adapted (not in the official docs): the donor page writes the access point ARN as `arn:aws::s3express:{{region}}:{{111122223333}}:access-point/{{{{my-access-point}}}}`; the Service Authorization Reference for Amazon S3 Express (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3express.html, as recorded in `references/iam-actions/s3express.md`, retrieved 2026-12-01) gives the access point ARN format `arn:${Partition}:s3express:${Region}:${Account}:accesspoint/${AccessPointName}`, so the example uses `arn:aws:s3express:...:accesspoint/...`.
- Corrected from the official docs: the source says "get-acccess-point-policy"; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30; `references/api/s3-control/operations-1.md`) maps `GetAccessPointPolicy` to the CLI command `aws s3control get-access-point-policy`, the command linked in the same sentence.
- Corrected from the official docs: the source says "GetAccessControlPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPointPolicy.html#API_control_PutAccessPointPolicy_SeeAlso), [DeleteAccessControlPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPointPolicy.html#API_control_PutAccessPointPolicy_SeeAlso), and [PutAccessControlPolicy"; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30; `references/api/s3-control/operations-1.md and operations-2.md`) names the linked operations `GetAccessPointPolicy`, `DeleteAccessPointPolicy` and `PutAccessPointPolicy`.

## Related

- [working-with-directory-buckets](./README.md)
- [Managing access to shared datasets in directory buckets with access points](./access-points-directory-buckets.md)
- [Creating access points for directory buckets](./creating-access-points-directory-buckets.md)
- [List your access points for directory buckets](./access-points-directory-buckets-list.md)
- [View details for your access points for directory buckets](./access-points-directory-buckets-details.md)
- [Manage the scope of your access points for directory buckets](./access-points-directory-buckets-manage-scope.md)
- [Delete your access point for directory buckets](./access-points-directory-buckets-delete.md)
