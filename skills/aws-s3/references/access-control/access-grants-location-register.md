---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-location-register.html
---

# Register a location

## Signature / Usage

After you [create an Amazon S3 Access Grants instance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-create.html) in an AWS Region in your account, you register an S3 location in that instance. An S3 Access Grants location maps the default S3 location (`s3://`), a bucket, or a prefix to an AWS Identity and Access Management (IAM) role. S3 Access Grants assumes this IAM role to vend temporary credentials to the grantee that is accessing that particular location. You must first register at least one location in your S3 Access Grants instance before you can create an access grant.

**Recommended use case**
We recommend that you register the default location (`s3://`) and map it to an IAM role. The location at the default S3 path (`s3://`) covers access to all of your S3 buckets in that AWS Region of your account. When you create an access grant, you can narrow the grant scope to a bucket, a prefix, or an object within the default location.

**Complex access-management use cases**
More complex access-management use cases might require you to register more than the default location. Some examples of such use cases are:
- Suppose that the {{amzn-s3-demo-bucket}} is a registered location in your S3 Access Grants instance with an IAM role mapped to it, but this IAM role is denied access to a particular prefix within the bucket. In this case, you can register the prefix that the IAM role does not have access to as a separate location and map that location to a different IAM role with the necessary access.
- Suppose that you want to create grants that restrict access to only the users within a virtual private cloud (VPC) endpoint. In this case, you can register a location for a bucket in which the IAM role restricts access to the VPC endpoint. Later, when a grantee asks S3 Access Grants for credentials, S3 Access Grants assumes the location’s IAM role to vend the temporary credentials. This credential will deny access to the specific bucket unless the caller is within the VPC endpoint. This deny permission is applied in addition to the regular READ, WRITE, or READWRITE permission specified in the grant.

When you register a location, you must also specify the IAM role that S3 Access Grants assumes to vend temporary credentials and to scope the permissions for a specific grant.

If your use case requires you to register multiple locations in your S3 Access Grants instance, you can register any of the following:

| S3 URI | IAM role | Description |
| --- | --- | --- |
| s3:// | {{Default-IAM-role}} | The default location, `s3://`, includes all buckets in the AWS Region. |
| s3://{{{{amzn-s3-demo-bucket1}}}}/ | {{IAM-role-For-bucket}} | This location includes all objects in the specified bucket. |
| s3://{{{{amzn-s3-demo-bucket1}}}}/{{prefix-name}} | {{IAM-role-For-prefix}} | This location includes all objects in the bucket with an object key name that starts with this prefix. |

Before you can register a specific bucket or prefix, make sure that you do the following:
- Create one or more buckets that contain the data that you want to grant access to. These buckets must be located in the same AWS Region as your S3 Access Grants instance. For more information, see [Creating a bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/create-bucket-overview.html).

  Adding a prefix is an optional step. Prefixes are strings at the beginning of an object key name. You can use them to organize objects in your bucket as well as for access management. To add a prefix to a bucket, see [Creating object key names](https://docs.aws.amazon.com/AmazonS3/latest/userguide/object-keys.html).
- Create an IAM role that has permission to access your S3 data in the AWS Region. For more information, see [Creating IAM roles](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create.html) in the *IAM User Guide*.
- In the IAM role trust policy, give the S3 Access Grants service (`access-grants.s3.amazonaws.com`) principal access to the IAM role that you created. To do so, you can create a JSON file that contains the following statements. To add the trust policy to your account, see [Create a role using custom trust policies](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-custom.html).

  *TestRolePolicy.json*

### JSON

  Adapted (not in the official docs): the `aws:SourceArn` value includes the Region, in the instance ARN format that the note below gives.

  ```json
  {
    "Version":"2012-10-17",
      "Statement": [
      {
        "Sid": "TestRolePolicy",
        "Effect": "Allow",
        "Principal": {
          "Service": "access-grants.s3.amazonaws.com"
        },
        "Action": [
          "sts:AssumeRole",
          "sts:SetSourceIdentity"
        ],
        "Condition": {
          "StringEquals": {
            "aws:SourceAccount": "111122223333",
            "aws:SourceArn": "arn:aws:s3:{{region}}:111122223333:access-grants/default"
          }
        }
      }
    ]
  }
  ```

- Create an IAM policy to attach Amazon S3 permissions to the IAM role that you created. See the following example `iam-policy.json` file and replace the `{{user input placeholders}}` with your own information.

> [!NOTE]
> If you use server-side encryption with AWS Key Management Service (AWS KMS) keys to encrypt your data, the following example includes the necessary AWS KMS permissions for the IAM role in the policy. If you do not use this feature, you can remove these permissions from your IAM policy.
>
> You can restrict the IAM role to access S3 data only if the credentials are vended by S3 Access Grants. This example shows you how to add a `Condition` statement for a specific S3 Access Grants instance. To use this `Condition`, replace the S3 Access Grants instance ARN in the `Condition` statement with your S3 Access Grants instance ARN. This has the format: `arn:aws:s3:{{region}}:{{accountId}}:access-grants/default`

  *iam-policy.json*

  Adapted (not in the official docs): the comment line before the `KMSPermissions` statement is removed so that the policy is valid JSON.

  ```json
  {
     "Version":"2012-10-17",
     "Statement": [
         {
           "Sid": "ObjectLevelReadPermissions",
           "Effect":"Allow",
           "Action":[
              "s3:GetObject",
              "s3:GetObjectVersion",
              "s3:GetObjectAcl",
              "s3:GetObjectVersionAcl",
              "s3:ListMultipartUploadParts"
           ],
           "Resource":[
              "arn:aws:s3:::*"
           ],
           "Condition":{
              "StringEquals": { "aws:ResourceAccount": "{{accountId}}" },
              "ArnEquals": {
                  "s3:AccessGrantsInstanceArn": ["arn:aws:s3:{{region}}:{{accountId}}:access-grants/default"]
              }
          }
        },
        {
           "Sid": "ObjectLevelWritePermissions",
           "Effect":"Allow",
           "Action":[
              "s3:PutObject",
              "s3:PutObjectAcl",
              "s3:PutObjectVersionAcl",
              "s3:DeleteObject",
              "s3:DeleteObjectVersion",
              "s3:AbortMultipartUpload"
           ],
           "Resource":[
              "arn:aws:s3:::*"
           ],
           "Condition":{
              "StringEquals": { "aws:ResourceAccount": "{{accountId}}" },
              "ArnEquals": {
                  "s3:AccessGrantsInstanceArn": ["arn:aws:s3:{{AWS Region}}:{{accountId}}:access-grants/default"]
              }
           }
        },
        {
           "Sid": "BucketLevelReadPermissions",
           "Effect":"Allow",
           "Action":[
              "s3:ListBucket"
           ],
           "Resource":[
              "arn:aws:s3:::*"
           ],
           "Condition":{
              "StringEquals": { "aws:ResourceAccount": "{{accountId}}" },
              "ArnEquals": {
                  "s3:AccessGrantsInstanceArn": ["arn:aws:s3:{{AWS Region}}:{{accountId}}:access-grants/default"]
              }
           }
        },
        {
           "Sid": "KMSPermissions",
           "Effect":"Allow",
           "Action":[
              "kms:Decrypt",
              "kms:GenerateDataKey"
           ],
           "Resource":[
              "*"
           ]
        }
     ]
  }
  ```

You can register a location in your S3 Access Grants instance by using the Amazon S3 console, the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, or the AWS SDKs.

> [!NOTE]
> After you register the first location in your S3 Access Grants instance, your instance still does not have any individual access grants in it. To create an access grant, see [Create grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant-create.html).

### Using the S3 console

Before you can grant access to your S3 data with S3 Access Grants, you must have at least one registered location.

**To register a location in your S3 Access Grants instance**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Access Grants**.

1. On the **S3 Access Grants** page, choose the Region that contains the S3 Access Grants instance that you want to work with.

   If you're using S3 Access Grants instance for the first time, make sure that you have completed [Step 1 - create an S3 Access Grants instance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-create.html) and navigated to **Step 2** of the **Set up Access Grants instance** wizard. If you already have an S3 Access Grants instance, choose **View details**, and then from the **Locations** tab, choose **Register location**.

   1. For the **Location scope**, choose **Browse S3** or enter the S3 URI path to the location that you want to register. For S3 URI formats, see the [location formats](#location-types) table. After you enter a URI, you can choose **View** to browse the location.

   1. For the **IAM role**, choose one of the following:
      - **Choose from existing IAM roles**

        Choose an IAM role from the dropdown list. After you choose a role, choose **View** to make sure that this role has the necessary permissions to manage the location that you're registering. Specifically, make sure that this role grants S3 Access Grants the permissions `sts:AssumeRole`, for directory users or groups `sts:SetContext`, and for IAM users or roles `sts:SetSourceIdentity`.
      - **Enter IAM role ARN**

        Navigate to the [IAM Console](https://console.aws.amazon.com/iam/). Copy the Amazon Resource Name (ARN) of the IAM role and paste it in this box.

   1. To finish, choose **Next** or **Register location**.

1. Troubleshooting:

**Cannot register location**
- The location might already be registered.

     You might not have the `s3:CreateAccessGrantsLocation` permission to register locations. Contact your account administrator.

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

You can register the default location, `s3://`, or a custom location in your S3 Access Grants instance. Make sure that you first create an IAM role with principal access to the location, and then make sure that you grant S3 Access Grants permission to assume this role.

To use the following example commands, replace the `{{user input placeholders}}` with your own information.

**Example Create a resource policy**
Create a policy that allows S3 Access Grants to assume the IAM role. To do so, you can create a JSON file that contains the following statements. To add the resource policy to your account, see [Create and attach your first customer managed policy](https://docs.aws.amazon.com/IAM/latest/UserGuide/tutorial_managed-policies.html).
*TestRolePolicy.json*

```json
{
  "Version":"2012-10-17",
  "Statement": [
    {
      "Sid": "Stmt1234567891011",
      "Action": ["sts:AssumeRole", "sts:SetSourceIdentity"],
      "Effect": "Allow",
      "Principal": {"Service": "access-grants.s3.amazonaws.com"}
    }
  ]
}
```

**Example Create the role**
Run the following IAM command to create the role.

```
aws iam create-role --role-name {{accessGrantsTestRole}} \
 --region {{us-east-2}} \
 --assume-role-policy-document file://{{TestRolePolicy.json}}
```
Running the `create-role` command returns the policy:

```
{
    "Role": {
        "Path": "/",
        "RoleName": "accessGrantsTestRole",
        "RoleId": "AROASRDGX4WM4GH55GIDA",
        "Arn": "arn:aws:iam::{{111122223333}}:role/accessGrantsTestRole",
        "CreateDate": "2023-05-31T18:11:06+00:00",
        "AssumeRolePolicyDocument": {
            "Version": "2012-10-17",
            "Statement": [
                {
                    "Sid": "Stmt1685556427189",
                    "Action": [
                        "sts:AssumeRole",
                        "sts:SetSourceIdentity"
                    ],
                    "Effect": "Allow",
                    "Principal": {
                        "Service":"access-grants.s3.amazonaws.com"
                    }
                }
            ]
        }
    }
}
```

**Example**
Run the following command:

```bash
aws iam put-role-policy \
--role-name accessGrantsTestRole \
--policy-name accessGrantsTestRole \
--policy-document file://iam-policy.json
```

**Example Register the default location**

```
aws s3control create-access-grants-location \
 --account-id {{111122223333}} \
 --location-scope {{s3://}} \
 --iam-role-arn arn:aws:iam::{{111122223333}}:role/{{accessGrantsTestRole}}
```
### Using the REST API

For information about Amazon S3 REST API support for managing an S3 Access Grants instance, see the following sections in the *Amazon Simple Storage Service API Reference*:
- [CreateAccessGrantsLocation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateAccessGrantsLocation.html)
- [DeleteAccessGrantsLocation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessGrantsLocation.html)
- [GetAccessGrantsLocation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessGrantsLocation.html)
- [ListAccessGrantsLocations](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessGrantsLocations.html)
- [UpdateAccessGrantsLocation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UpdateAccessGrantsLocation.html)

### Working with S3 Access Grants locations

After you [create an Amazon S3 Access Grants instance](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-create.html) in an AWS Region in your account, you register an S3 location in that instance. An S3 Access Grants location maps the default S3 location (`s3://`), a bucket, or a prefix to an AWS Identity and Access Management (IAM) role. S3 Access Grants assumes this IAM role to vend temporary credentials to the grantee that is accessing that particular location. You must first register at least one location in your S3 Access Grants instance before you can create an access grant.

You can register a location, view a location's details, edit a location, and delete a location.

> [!NOTE]
> After you register the first location in your S3 Access Grants instance, your instance still does not have any individual access grants in it. To create an access grant, see [Create grants](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-grant-create.html).

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-location-register.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-location-register.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "`sts:AssumeRole` and `sts:SetSourceIdentity`."; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a` of 2026-11-30; this skill's `references/api/s3-control/`) states for `GetDataAccess` "The IAM role that S3 Access Grants assumes must have the following permissions specified in the trust policy when registering the location: `sts:AssumeRole`, for directory users or groups `sts:SetContext`, and for IAM users or roles `sts:SetSourceIdentity`." The trust policy examples on this page grant `sts:AssumeRole` and `sts:SetSourceIdentity` only.
- Corrected from the official docs: the `TestRolePolicy.json` trust policy in the prerequisites writes `aws:SourceArn` as `arn:aws:s3::111122223333:access-grants/default` (no Region); the note on the same page (https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-location-register.html, retrieved 2026-12-02) states that the S3 Access Grants instance ARN "has the format: `arn:aws:s3:{{region}}:{{accountId}}:access-grants/default`", and the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, retrieved 2026-12-01; this skill's `references/iam-actions/s3-1.md` and `s3-2.md`) gives the `accessgrantsinstance` ARN as `arn:${Partition}:s3:${Region}:${Account}:access-grants/default`, so the Region placeholder is added.
- Corrected from the official docs: the `iam-policy.json` example in the prerequisites contains the line `//Optionally add the following section if you use SSE-KMS encryption`; the IAM User Guide (https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_grammar.html, retrieved 2026-12-02) states "Policies are expressed in JSON" and refers to RFC 7159 for JSON, whose grammar has no comments, so the line is removed. The note above the example says when the KMS permissions can be removed.
- Omitted: the sentence "Alternatively, for an IAM Identity Center use case, use the following policy which includes a second statement:", because the official page (the rendered page and its Markdown twin, retrieved 2026-12-08) does not include that policy.
- Omitted: the AWS CLI `iam-policy.json` example and the lines that introduce it, because its `s3:AccessGrantsInstanceArn` values `arn:aws:s3:us-east-1::access-grants/default` have no account ID, its Region (`us-east-1`, also in `kms:ViaService`) differs from the Region of the registration responses (`us-east-2`), and the introducing text names the condition key `s3:AccessGrantsInstance`, which the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, retrieved 2026-12-01; this skill's `references/iam-actions/s3-1.md` and `s3-2.md`) does not list (it lists `s3:AccessGrantsInstanceArn`); making them match would need values that the source does not show.
- Omitted: the response of the "Register the default location" example, because it is not valid JSON (no comma after `"LocationScope": "s3://"`, also on the rendered page retrieved 2026-12-08).
- Omitted: the "Register a custom location" example (command and response), because the command passes a role in account `123456789012` while `--account-id` and the response use `111122223333`, and in the response the `AccessGrantsLocationId` ends in `...eb456` while the `AccessGrantsLocationArn` ends in `...eb888` (with a space after the Region); the correct values are not shown in the source.
- Dropped languages: Java (decision 2026-12-02: aws-* guide pages keep JavaScript / TypeScript, Python, Rust and AWS CLI / shell only).
- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-location.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-location.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29): merged as "Working with S3 Access Grants locations" (decision 2026-12-02).
- Caution: the KMS permissions in the example IAM policies use `"Resource": ["*"]`. They are intentionally broad examples; for real use, narrow them to the AWS KMS keys that encrypt your data. The trust policy principal `access-grants.s3.amazonaws.com` is an AWS service principal.
- In-page links of the form `#anchor` are kept as in the source; they point to section anchors of the original HTML page, which this skill does not reproduce, so they may not resolve here.
<!-- markdownlint-disable-file MD051 -->

## Related

- [access-control](./README.md)
- [Managing access with S3 Access Grants](./access-grants.md)
- [List your S3 Access Grants instances](./access-grants-instance-list.md)
- [Associate or disassociate your IAM Identity Center instance](./access-grants-instance-idc.md)
- [Delete an S3 Access Grants instance](./access-grants-instance-delete.md)
- [View the details of a registered location](./access-grants-location-view.md)
- [Update a registered location](./access-grants-location-edit.md)
- [Delete a registered location](./access-grants-location-delete.md)
