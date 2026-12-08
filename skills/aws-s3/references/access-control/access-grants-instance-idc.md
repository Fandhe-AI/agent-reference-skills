---
source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-idc.html
---

# Associate or disassociate your IAM Identity Center instance

## Signature / Usage

IAM Identity Center instances, including new ones, use the legacy experience until you turn on the [simplified experience for trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-overview.html). Instances that use the simplified experience don't need an association. With the simplified experience, IAM Identity Center adds the user's identity to each AWS session. Users who sign in through IAM federation don't need an association either. If your instance uses the legacy experience, associate it with your S3 Access Grants instance. For more information, see [S3 Access Grants and corporate directory identities](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-directory-ids.html).

If your IAM Identity Center instance is opted in to the simplified experience for trusted identity propagation, you can disassociate it from your S3 Access Grants instance. Your existing grants that use IAM Identity Center user and group IDs continue to match. Application-scoped grants stop matching after the instance is opted in to the simplified experience. Before you disassociate, confirm that your users can still access their data.

You can associate an IAM Identity Center instance by using the AWS Command Line Interface (AWS CLI), the Amazon S3 REST API, and the AWS SDKs. You can disassociate an IAM Identity Center instance by using the Amazon S3 console, the AWS CLI, the Amazon S3 REST API, and the AWS SDKs.

### Using the S3 console

In the Amazon S3 console, you can disassociate an IAM Identity Center instance. To associate an IAM Identity Center instance, use the AWS CLI, the Amazon S3 REST API, or the AWS SDKs.

**To disassociate an IAM Identity Center instance from an S3 Access Grants instance**

1. Sign in to the AWS Management Console and open the Amazon S3 console at [https://console.aws.amazon.com/s3/](https://console.aws.amazon.com/s3/).

1. In the left navigation pane, choose **Access Grants**.

1. On the **S3 Access Grants** page, choose the Region that contains the S3 Access Grants instance that you want to work with.

1. Choose **View details** for the instance.

1. On the details page, in the **IAM Identity Center** section, choose **Deregister**. This section appears only if an IAM Identity Center instance is associated with your S3 Access Grants instance.

> [!IMPORTANT]
> After you deregister an IAM Identity Center instance, its users and groups lose access to S3 data through your grants, unless the instance is opted in to the simplified experience for trusted identity propagation.
>
> Your grants aren't deleted, and grants for IAM users and roles aren't affected.
>
> Application-scoped grants stop giving access, even if the instance is opted in. To keep access for those users, create grants without an application ARN.
>
> After you deregister, you can't register an instance again in the Amazon S3 console.
>
> Before you deregister, confirm that the instance is opted in to the simplified experience so that your users keep access to data.
>
> Learn more about the [simplified experience for trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-overview.html).

### Using the AWS CLI

To install the AWS CLI, see [Installing the AWS CLI](https://docs.aws.amazon.com/cli/latest/userguide/getting-started-install.html) in the *AWS Command Line Interface User Guide*.

To use the following example command, replace the `{{user input placeholders}}` with your own information.

**Example – Associate an IAM Identity Center instance with an S3 Access Grants instance**

```
aws s3control associate-access-grants-identity-center \
 --account-id {{111122223333}} \
 --identity-center-arn arn:aws:sso:::instance/ssoins-{{1234a567bb89012c}} \
 --profile {{access-grants-profile}} \
 --region {{eu-central-1}}

// No response body
```

**Example – Disassociate an IAM Identity Center instance from an S3 Access Grants instance**

```
aws s3control dissociate-access-grants-identity-center \
 --account-id {{111122223333}} \
 --profile {{access-grants-profile}} \
 --region {{eu-central-1}}

// No response body
```

### Using the REST API

For information about the Amazon S3 REST API support for managing the association between an IAM Identity Center instance and an S3 Access Grants instance, see the following sections in the *Amazon Simple Storage Service API Reference*:
- [AssociateAccessGrantsIdentityCenter](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_AssociateAccessGrantsIdentityCenter.html)
- [DissociateAccessGrantsIdentityCenter](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DissociateAccessGrantsIdentityCenter.html)

## Notes

- Source: https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-idc.html (Markdown twin https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-instance-idc.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-29)
- Corrected from the official docs: the source says "Most customers don't need to associate an AWS IAM Identity Center instance with their S3 Access Grants instance. New IAM Identity Center instances use the [simplified experience for trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-overview.html), so they work with S3 Access Grants without any extra setup. With the simplified experience, IAM Identity Center adds the user's identity to each AWS session. Users who sign in through IAM federation don't need an association either. If you have an existing IAM Identity Center instance that isn't opted in yet, associate it with your S3 Access Grants instance until you opt in."; the S3 Control API model (https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json, commit `5f67801665323ce243c208079783ed895324e99a` of 2026-11-30; this skill's `references/api/s3-control/`) states for `CreateAccessGrantsInstance` `IdentityCenterArn` "IAM Identity Center instances, including new ones, use the legacy experience until you turn on the simplified experience for trusted identity propagation. Instances that use the simplified experience don't need an association." and for `CreateAccessGrant` `Grantee` "If your instance uses the legacy experience, associate it with your S3 Access Grants instance."; the replacement text is taken from those sentences.
- Distance: this page uses IAM Identity Center to associate it with an S3 Access Grants instance; for GitHub OIDC see github-docs, for Anthropic organization administration see anthropic-admin-platform, and for OpenAI organization administration see openai-platform-ops.

## Related

- [access-control](./README.md)
- [Managing access with S3 Access Grants](./access-grants.md)
- [Create an S3 Access Grants instance](./access-grants-instance-create.md)
- [Get the details of an S3 Access Grants instance](./access-grants-instance-view.md)
- [List your S3 Access Grants instances](./access-grants-instance-list.md)
- [Delete an S3 Access Grants instance](./access-grants-instance-delete.md)
- [Register a location](./access-grants-location-register.md)
- [View the details of a registered location](./access-grants-location-view.md)
