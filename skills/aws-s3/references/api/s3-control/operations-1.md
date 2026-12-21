---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json
---

# AWS S3 Control operations (s3-control) (part 1/2)

## Signature / Usage

Operations of `s3-control` (sdkId `S3 Control`, protocol `restXml`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AssociateAccessGrantsIdentityCenter`, built from the `smithy.api#http` trait; no values or body.

```http
POST /v20180820/accessgrantsinstance/identitycenter HTTP/1.1
```

## Options / Props

### `AssociateAccessGrantsIdentityCenter`

- Associate your S3 Access Grants instance with an Amazon Web Services IAM Identity Center instance. IAM Identity Center instances, including new ones, use the legacy experience until you turn on the [simplified experience for trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-overview.html). You need this association only if your instance uses the legacy experience. If your instance uses the simplified experience, or if your users sign in through IAM federation, you don't need an association.<br>Permissions<br>You must have the `s3:AssociateAccessGrantsIdentityCenter` permission to use this operation.<br>Additional Permissions<br>You must also have the following permissions: `sso:CreateApplication`, `sso:PutApplicationGrant`, and `sso:PutApplicationAuthenticationMethod`.
- HTTP: `POST /v20180820/accessgrantsinstance/identitycenter` (success 200)
- CLI: `aws s3control associate-access-grants-identity-center`
- boto3: `associate_access_grants_identity_center` (client `s3control`)
- IAM actions: `s3:AssociateAccessGrantsIdentityCenter`, `sso:CreateApplication`, `sso:PutApplicationAuthenticationMethod`, `sso:PutApplicationGrant`

Request (`AssociateAccessGrantsIdentityCenterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |
| `IdentityCenterArn` | string | body | yes | length 10..1224; pattern `^arn:[^:]+:sso::(\d{12}){0,1}:instance/.*$` | The Amazon Resource Name (ARN) of the Amazon Web Services IAM Identity Center instance that you are associating with your S3 Access Grants instance. An IAM Identity Center instance is your corporate identity directory that you added to the IAM Identity Center. You can use the [ListInstances](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_ListInstances.html) API operation to retrieve a list of your Identity Center instances and their ARNs. |

Response: none

### `CreateAccessGrant`

- Creates an access grant that gives a grantee access to your S3 data. The grantee can be an IAM user or role, a directory user or group, or an attribute. Before you can create a grant, you must have an S3 Access Grants instance in the same Region as the S3 data. You can create an S3 Access Grants instance using the [CreateAccessGrantsInstance](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateAccessGrantsInstance.html). You must also have registered at least one S3 data location in your S3 Access Grants instance using [CreateAccessGrantsLocation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateAccessGrantsLocation.html).<br>Permissions<br>You must have the `s3:CreateAccessGrant` permission to use this operation.<br>Additional Permissions<br>To create a grant with an `ApplicationArn`, you must also have the `sso:DescribeInstance` permission. Other grants don't require additional permissions.
- HTTP: `POST /v20180820/accessgrantsinstance/grant` (success 200)
- CLI: `aws s3control create-access-grant`
- boto3: `create_access_grant` (client `s3control`)
- IAM actions: `s3:CreateAccessGrant`, `identitystore:DescribeUser`, `sso:DescribeApplication`, `sso:DescribeInstance`

Request (`CreateAccessGrantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |
| `AccessGrantsLocationId` | string | body | yes | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the registered location to which you are granting access. S3 Access Grants assigns this ID when you register the location. S3 Access Grants assigns the ID `default` to the default location `s3://` and assigns an auto-generated ID to other locations that you register.<br>If you are passing the `default` location, you cannot create an access grant for the entire default location. You must also specify a bucket or a bucket and prefix in the `Subprefix` field. |
| `AccessGrantsLocationConfiguration` | [AccessGrantsLocationConfiguration](shapes-1.md#accessgrantslocationconfiguration) | body | no |  | The configuration options of the grant location. The grant location is the S3 path to the data to which you are granting access. It contains the `S3SubPrefix` field. The grant scope is the result of appending the subprefix to the location scope of the registered location. |
| `Grantee` | [Grantee](shapes-1.md#grantee) | body | yes |  | The user, group, role, or attribute to which you are granting access. The grantee can be an IAM user or role, a directory user or group, or an attribute. A directory user or group comes from your corporate directory. Your users can sign in through IAM Identity Center or through [IAM federation with trusted identity propagation (TIP)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation.html). IAM Identity Center instances use the legacy experience until you turn on the [simplified experience for trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-overview.html). If your instance uses the legacy experience, associate it with your S3 Access Grants instance. |
| `Permission` | [Permission](shapes-1.md#permission) | body | yes |  | The type of access that you are granting to your S3 data, which can be set to one of the following values:<br>- `READ` – Grant read-only access to the S3 data.<br>- `WRITE` – Grant write-only access to the S3 data.<br>- `READWRITE` – Grant both read and write access to the S3 data. |
| `ApplicationArn` | string | body | no | length 10..1224; pattern `^arn:[^:]+:sso::\d{12}:application/.*$` | The Amazon Resource Name (ARN) of an Amazon Web Services IAM Identity Center application associated with your Identity Center instance. If you include an application ARN in the request, the grantee can access the S3 data only through this application. This is an application-scoped grant. You can create one only for a directory user or group. Your S3 Access Grants instance must also be associated with an IAM Identity Center instance that uses the legacy experience, not the simplified experience for trusted identity propagation. Otherwise, the request fails with an `InvalidRequest` error. |
| `S3PrefixType` | [S3PrefixType](shapes-2.md#s3prefixtype) | body | no |  | The type of `S3SubPrefix`. The only possible value is `Object`. Pass this value if the access grant scope is an object. Do not pass this value if the access grant scope is a bucket or a bucket and a prefix. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | no | length 0..50 | The Amazon Web Services resource tags that you are adding to the access grant. Each tag is a label consisting of a user-defined key and value. Tags can help you manage, identify, organize, search for, and filter resources. |

Response (`CreateAccessGrantResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreatedAt` | timestamp | body |  | The date and time when you created the access grant. |
| `AccessGrantId` | string | body | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the access grant. S3 Access Grants auto-generates this ID when you create the access grant. |
| `AccessGrantArn` | string | body | length 1..2048; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:access\-grants\/grant/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) of the access grant. |
| `Grantee` | [Grantee](shapes-1.md#grantee) | body |  | The user, group, role, or attribute to which you are granting access. The grantee can be an IAM user or role, a directory user or group, or an attribute. A directory user or group comes from your corporate directory. Your users can sign in through IAM Identity Center or through [IAM federation with trusted identity propagation (TIP)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation.html). IAM Identity Center instances use the legacy experience until you turn on the [simplified experience for trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-overview.html). If your instance uses the legacy experience, associate it with your S3 Access Grants instance. |
| `AccessGrantsLocationId` | string | body | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the registered location to which you are granting access. S3 Access Grants assigns this ID when you register the location. S3 Access Grants assigns the ID `default` to the default location `s3://` and assigns an auto-generated ID to other locations that you register. |
| `AccessGrantsLocationConfiguration` | [AccessGrantsLocationConfiguration](shapes-1.md#accessgrantslocationconfiguration) | body |  | The configuration options of the grant location. The grant location is the S3 path to the data to which you are granting access. |
| `Permission` | [Permission](shapes-1.md#permission) | body |  | The type of access that you are granting to your S3 data, which can be set to one of the following values:<br>- `READ` – Grant read-only access to the S3 data.<br>- `WRITE` – Grant write-only access to the S3 data.<br>- `READWRITE` – Grant both read and write access to the S3 data. |
| `ApplicationArn` | string | body | length 10..1224; pattern `^arn:[^:]+:sso::\d{12}:application/.*$` | The Amazon Resource Name (ARN) of an Amazon Web Services IAM Identity Center application associated with your Identity Center instance. If the grant includes an application ARN, the grantee can only access the S3 data through this application.<br>Grants with an application ARN match only users who sign in through an IAM Identity Center instance that uses the legacy experience, not the simplified experience for trusted identity propagation. |
| `GrantScope` | string | body | length 1..2000; pattern `^.+$` | The S3 path of the data to which you are granting access. It is the result of appending the `Subprefix` to the location scope. |

### `CreateAccessGrantsInstance`

- Creates an S3 Access Grants instance, which serves as a logical grouping for access grants. You can create one S3 Access Grants instance per Region per account.<br>Permissions<br>You must have the `s3:CreateAccessGrantsInstance` permission to use this operation.<br>Additional Permissions<br>To associate an IAM Identity Center instance with your S3 Access Grants instance, you must also have the `sso:DescribeInstance`, `sso:CreateApplication`, `sso:PutApplicationGrant`, and `sso:PutApplicationAuthenticationMethod` permissions.
- HTTP: `POST /v20180820/accessgrantsinstance` (success 200)
- CLI: `aws s3control create-access-grants-instance`
- boto3: `create_access_grants_instance` (client `s3control`)
- IAM actions: `s3:CreateAccessGrantsInstance`, `sso:CreateApplication`, `sso:DescribeInstance`, `sso:PutApplicationAuthenticationMethod`, `sso:PutApplicationGrant`

Request (`CreateAccessGrantsInstanceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |
| `IdentityCenterArn` | string | body | no | length 10..1224; pattern `^arn:[^:]+:sso::(\d{12}){0,1}:instance/.*$` | The Amazon Resource Name (ARN) of the Amazon Web Services IAM Identity Center instance that you are associating with your S3 Access Grants instance. Pass this field only if your IAM Identity Center instance uses the legacy experience. IAM Identity Center instances, including new ones, use the legacy experience until you turn on the simplified experience for trusted identity propagation. Instances that use the simplified experience don't need an association. Neither do users who sign in through IAM federation. An IAM Identity Center instance is your corporate identity directory that you added to the IAM Identity Center. You can use the [ListInstances](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_ListInstances.html) API operation to retrieve a list of your Identity Center instances and their ARNs. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | no | length 0..50 | The Amazon Web Services resource tags that you are adding to the S3 Access Grants instance. Each tag is a label consisting of a user-defined key and value. Tags can help you manage, identify, organize, search for, and filter resources. |

Response (`CreateAccessGrantsInstanceResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreatedAt` | timestamp | body |  | The date and time when you created the S3 Access Grants instance. |
| `AccessGrantsInstanceId` | string | body | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the S3 Access Grants instance. The ID is `default`. You can have one S3 Access Grants instance per Region per account. |
| `AccessGrantsInstanceArn` | string | body | length 1..2048; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:access\-grants\/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) of the S3 Access Grants instance. |
| `IdentityCenterArn` | string | body | length 10..1224; pattern `^arn:[^:]+:sso::(\d{12}){0,1}:instance/.*$`; deprecated: IdentityCenterArn has been deprecated. Use IdentityCenterInstanceArn or IdentityCenterApplicationArn. | If you associated your S3 Access Grants instance with an Amazon Web Services IAM Identity Center instance, this field returns the Amazon Resource Name (ARN) of the IAM Identity Center instance application; a subresource of the original Identity Center instance. S3 Access Grants creates this Identity Center application for the specific S3 Access Grants instance. |
| `IdentityCenterInstanceArn` | string | body | length 10..1224; pattern `^arn:[^:]+:sso::(\d{12}){0,1}:instance/.*$` | The Amazon Resource Name (ARN) of the Amazon Web Services IAM Identity Center instance that you are associating with your S3 Access Grants instance. An IAM Identity Center instance is your corporate identity directory that you added to the IAM Identity Center. You can use the [ListInstances](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_ListInstances.html) API operation to retrieve a list of your Identity Center instances and their ARNs. |
| `IdentityCenterApplicationArn` | string | body | length 10..1224; pattern `^arn:[^:]+:sso::\d{12}:application/.*$` | If you associated your S3 Access Grants instance with an Amazon Web Services IAM Identity Center instance, this field returns the Amazon Resource Name (ARN) of the IAM Identity Center instance application; a subresource of the original Identity Center instance. S3 Access Grants creates this Identity Center application for the specific S3 Access Grants instance. |

### `CreateAccessGrantsLocation`

- The S3 data location that you would like to register in your S3 Access Grants instance. Your S3 data must be in the same Region as your S3 Access Grants instance. The location can be one of the following:<br>- The default S3 location `s3://`<br>- A bucket - `S3://<bucket-name>`<br>- A bucket and prefix - `S3://<bucket-name>/<prefix>`<br>When you register a location, you must include the IAM role that has permission to manage the S3 location that you are registering. Give S3 Access Grants permission to assume this role [using a policy](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-grants-location.html). S3 Access Grants assumes this role to manage access to the location and to vend temporary credentials to grantees or client applications.<br>Permissions<br>You must have the `s3:CreateAccessGrantsLocation` permission to use this operation.<br>Additional Permissions<br>You must also have the following permission for the specified IAM role: `iam:PassRole`
- HTTP: `POST /v20180820/accessgrantsinstance/location` (success 200)
- CLI: `aws s3control create-access-grants-location`
- boto3: `create_access_grants_location` (client `s3control`)
- IAM actions: `s3:CreateAccessGrantsLocation`, `iam:PassRole`

Request (`CreateAccessGrantsLocationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |
| `LocationScope` | string | body | yes | length 1..2000; pattern `^.+$` | The S3 path to the location that you are registering. The location scope can be the default S3 location `s3://`, the S3 path to a bucket `s3://<bucket>`, or the S3 path to a bucket and prefix `s3://<bucket>/<prefix>`. A prefix in S3 is a string of characters at the beginning of an object key name used to organize the objects that you store in your S3 buckets. For example, object key names that start with the `engineering/` prefix or object key names that start with the `marketing/campaigns/` prefix. |
| `IAMRoleArn` | string | body | yes | length 1..2048; pattern `^arn:[^:]+:iam::\d{12}:role/` | The Amazon Resource Name (ARN) of the IAM role for the registered location. S3 Access Grants assumes this role to manage access to the registered location. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | no | length 0..50 | The Amazon Web Services resource tags that you are adding to the S3 Access Grants location. Each tag is a label consisting of a user-defined key and value. Tags can help you manage, identify, organize, search for, and filter resources. |

Response (`CreateAccessGrantsLocationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreatedAt` | timestamp | body |  | The date and time when you registered the location. |
| `AccessGrantsLocationId` | string | body | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the registered location to which you are granting access. S3 Access Grants assigns this ID when you register the location. S3 Access Grants assigns the ID `default` to the default location `s3://` and assigns an auto-generated ID to other locations that you register. |
| `AccessGrantsLocationArn` | string | body | length 1..2048; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:access\-grants\/location/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) of the location you are registering. |
| `LocationScope` | string | body | length 1..2000; pattern `^.+$` | The S3 URI path to the location that you are registering. The location scope can be the default S3 location `s3://`, the S3 path to a bucket, or the S3 path to a bucket and prefix. A prefix in S3 is a string of characters at the beginning of an object key name used to organize the objects that you store in your S3 buckets. For example, object key names that start with the `engineering/` prefix or object key names that start with the `marketing/campaigns/` prefix. |
| `IAMRoleArn` | string | body | length 1..2048; pattern `^arn:[^:]+:iam::\d{12}:role/` | The Amazon Resource Name (ARN) of the IAM role for the registered location. S3 Access Grants assumes this role to manage access to the registered location. |

### `CreateAccessPoint`

- Creates an access point and associates it to a specified bucket. For more information, see [Managing access to shared datasets with access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html) or [Managing access to shared datasets in directory buckets with access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets.html) in the Amazon S3 User Guide.<br>To create an access point and attach it to a volume on an Amazon FSx file system, see [CreateAndAttachS3AccessPoint](https://docs.aws.amazon.com/fsx/latest/APIReference/API_CreateAndAttachS3AccessPoint.html) in the Amazon FSx API Reference.<br>Note:<br>S3 on Outposts only supports VPC-style access points.<br>For more information, see [Accessing Amazon S3 on Outposts using virtual private cloud (VPC) only access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateAccessPoint.html#API_control_CreateAccessPoint_Examples) section.<br>The following actions are related to `CreateAccessPoint`:<br>- [GetAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPoint.html)<br>- [DeleteAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPoint.html)<br>- [ListAccessPoints](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessPoints.html)<br>- [ListAccessPointsForDirectoryBuckets](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessPointsForDirectoryBuckets.html)
- HTTP: `PUT /v20180820/accesspoint/{Name}` (success 200)
- CLI: `aws s3control create-access-point`
- boto3: `create_access_point` (client `s3control`)
- IAM actions: `s3:CreateAccessPoint`, `s3express:CreateAccessPoint`, `s3-outposts:CreateAccessPoint`

Request (`CreateAccessPointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for the account that owns the specified access point. |
| `Name` | string | uri | yes | length 3..255 | The name you want to assign to this access point.<br>For directory buckets, the access point name must consist of a base name that you provide and suffix that includes the `ZoneID` (Amazon Web Services Availability Zone or Local Zone) of your bucket location, followed by `--xa-s3`. For more information, see [Managing access to shared datasets in directory buckets with access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets.html) in the Amazon S3 User Guide. |
| `Bucket` | string | body | yes | length 3..255 | The name of the bucket that you want to associate this access point with.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |
| `VpcConfiguration` | [VpcConfiguration](shapes-2.md#vpcconfiguration) | body | no |  | If you include this field, Amazon S3 restricts access to this access point to requests from the specified virtual private cloud (VPC).<br>Note:<br>This is required for creating an access point for Amazon S3 on Outposts buckets. |
| `PublicAccessBlockConfiguration` | [PublicAccessBlockConfiguration](shapes-1.md#publicaccessblockconfiguration) | body | no |  | The `PublicAccessBlock` configuration that you want to apply to the access point. |
| `BucketAccountId` | string | body | no | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID associated with the S3 bucket associated with this access point.<br>For same account access point when your bucket and access point belong to the same account owner, the `BucketAccountId` is not required. For cross-account access point when your bucket and access point are not in the same account, the `BucketAccountId` is required. |
| `Scope` | [Scope](shapes-2.md#scope) | body | no |  | For directory buckets, you can filter access control to specific prefixes, API operations, or a combination of both. For more information, see [Managing access to shared datasets in directory buckets with access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points-directory-buckets.html) in the Amazon S3 User Guide.<br>Note:<br>Scope is only supported for access points attached to directory buckets. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | no | length 0..50 | An array of tags that you can apply to an access point. Tags are key-value pairs of metadata used to control access to your access points. For more information about tags, see [Using tags with Amazon S3](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html). For information about tagging access points, see [Using tags for attribute-based access control (ABAC)](https://docs.aws.amazon.com/AmazonS3/latest/userguide/tagging.html#using-tags-for-abac). |

Response (`CreateAccessPointResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessPointArn` | string | body | length 4..128 | The ARN of the access point.<br>Note:<br>This is only supported by Amazon S3 on Outposts. |
| `Alias` | string | body | length 0..63; pattern `^[0-9a-z\\-]{63}$` | The name or alias of the access point. |

### `CreateAccessPointForObjectLambda`

- Note:<br>This operation is not supported by directory buckets.<br>Creates an Object Lambda Access Point. For more information, see [Transforming objects with Object Lambda Access Points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/transforming-objects.html) in the Amazon S3 User Guide.<br>The following actions are related to `CreateAccessPointForObjectLambda`:<br>- [DeleteAccessPointForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPointForObjectLambda.html)<br>- [GetAccessPointForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPointForObjectLambda.html)<br>- [ListAccessPointsForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessPointsForObjectLambda.html)
- HTTP: `PUT /v20180820/accesspointforobjectlambda/{Name}` (success 200)
- CLI: `aws s3control create-access-point-for-object-lambda`
- boto3: `create_access_point_for_object_lambda` (client `s3control`)
- IAM actions: `s3:CreateAccessPointForObjectLambda`

Request (`CreateAccessPointForObjectLambdaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for owner of the specified Object Lambda Access Point. |
| `Name` | string | uri | yes | length 3..45; pattern `^[a-z0-9]([a-z0-9\-]*[a-z0-9])?$` | The name you want to assign to this Object Lambda Access Point. |
| `Configuration` | [ObjectLambdaConfiguration](shapes-1.md#objectlambdaconfiguration) | body | yes |  | Object Lambda Access Point configuration as a JSON document. |

Response (`CreateAccessPointForObjectLambdaResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ObjectLambdaAccessPointArn` | string | body | length 1..2048; pattern `^arn:[^:]+:s3-object-lambda:[^:]*:\d{12}:accesspoint/` | Specifies the ARN for the Object Lambda Access Point. |
| `Alias` | [ObjectLambdaAccessPointAlias](shapes-1.md#objectlambdaaccesspointalias) | body |  | The alias of the Object Lambda Access Point. |

### `CreateBucket`

- Note:<br>This action creates an Amazon S3 on Outposts bucket. To create an S3 bucket, see [Create Bucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html) in the Amazon S3 API Reference.<br>Creates a new Outposts bucket. By creating the bucket, you become the bucket owner. To create an Outposts bucket, you must have S3 on Outposts. For more information, see [Using Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in Amazon S3 User Guide.<br>Not every string is an acceptable bucket name. For information on bucket naming restrictions, see [Working with Amazon S3 Buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/BucketRestrictions.html#bucketnamingrules).<br>S3 on Outposts buckets support:<br>- Tags<br>- LifecycleConfigurations for deleting expired objects<br>For a complete list of restrictions and Amazon S3 feature limitations on S3 on Outposts, see [Amazon S3 on Outposts Restrictions and Limitations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3OnOutpostsRestrictionsLimitations.html).<br>For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and `x-amz-outpost-id` in your API request, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateBucket.html#API_control_CreateBucket_Examples) section.<br>The following actions are related to `CreateBucket` for Amazon S3 on Outposts:<br>- [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html)<br>- [GetBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucket.html)<br>- [DeleteBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucket.html)<br>- [CreateAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateAccessPoint.html)<br>- [PutAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessPointPolicy.html)
- HTTP: `PUT /v20180820/bucket/{Bucket}` (success 200)
- CLI: `aws s3control create-bucket`
- boto3: `create_bucket` (client `s3control`)
- IAM actions: `s3-outposts:CreateBucket`

Request (`CreateBucketRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ACL` | [BucketCannedACL](shapes-1.md#bucketcannedacl) | header `x-amz-acl` | no |  | The canned ACL to apply to the bucket.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `Bucket` | string | uri | yes | length 3..255 | The name of the bucket. |
| `CreateBucketConfiguration` | [CreateBucketConfiguration](shapes-1.md#createbucketconfiguration) | payload | no |  | The configuration information for the bucket.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `GrantFullControl` | string | header `x-amz-grant-full-control` | no |  | Allows grantee the read, write, read ACP, and write ACP permissions on the bucket.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `GrantRead` | string | header `x-amz-grant-read` | no |  | Allows grantee to list the objects in the bucket.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `GrantReadACP` | string | header `x-amz-grant-read-acp` | no |  | Allows grantee to read the bucket ACL.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `GrantWrite` | string | header `x-amz-grant-write` | no |  | Allows grantee to create, overwrite, and delete any object in the bucket.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `GrantWriteACP` | string | header `x-amz-grant-write-acp` | no |  | Allows grantee to write the ACL for the applicable bucket.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `ObjectLockEnabledForBucket` | boolean | header `x-amz-bucket-object-lock-enabled` | no | model default `false` | Specifies whether you want S3 Object Lock to be enabled for the new bucket.<br>Note:<br>This is not supported by Amazon S3 on Outposts buckets. |
| `OutpostId` | string | header `x-amz-outpost-id` | no | length 1..64 | The ID of the Outposts where the bucket is being created.<br>Note:<br>This ID is required by Amazon S3 on Outposts buckets. |

Response (`CreateBucketResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Location` | string | header `Location` |  | The location of the bucket. |
| `BucketArn` | string | body | length 4..128 | The Amazon Resource Name (ARN) of the bucket.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |

Errors: [`BucketAlreadyExists`](shapes-1.md#bucketalreadyexists), [`BucketAlreadyOwnedByYou`](shapes-1.md#bucketalreadyownedbyyou)

### `CreateJob`

- This operation creates an S3 Batch Operations job.<br>You can use S3 Batch Operations to perform large-scale batch actions on Amazon S3 objects. Batch Operations can run a single action on lists of Amazon S3 objects that you specify. For more information, see [S3 Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html) in the Amazon S3 User Guide.<br>Permissions<br>For information about permissions required to use the Batch Operations, see [Granting permissions for S3 Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops-iam-role-policies.html) in the Amazon S3 User Guide.<br>Related actions include:<br>- [DescribeJob](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DescribeJob.html)<br>- [ListJobs](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListJobs.html)<br>- [UpdateJobPriority](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UpdateJobPriority.html)<br>- [UpdateJobStatus](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UpdateJobStatus.html)<br>- [JobOperation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_JobOperation.html)
- HTTP: `POST /v20180820/jobs` (success 200)
- CLI: `aws s3control create-job`
- boto3: `create_job` (client `s3control`)
- IAM actions: `s3:CreateJob`

Request (`CreateJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID that creates the job. |
| `ConfirmationRequired` | boolean | body | no |  | Indicates whether confirmation is required before Amazon S3 runs the job. Confirmation is only required for jobs created through the Amazon S3 console. |
| `Operation` | [JobOperation](shapes-1.md#joboperation) | body | yes |  | The action that you want this job to perform on every object listed in the manifest. For more information about the available actions, see [Operations](https://docs.aws.amazon.com/AmazonS3/latest/dev/batch-ops-operations.html) in the Amazon S3 User Guide. |
| `Report` | [JobReport](shapes-1.md#jobreport) | body | yes |  | Configuration parameters for the optional job-completion report. |
| `ClientRequestToken` | string | body | yes | length 1..64 | An idempotency token to ensure that you don't accidentally submit the same request twice. You can use any string up to the maximum length. |
| `Manifest` | [JobManifest](shapes-1.md#jobmanifest) | body | no |  | Configuration parameters for the manifest. |
| `Description` | string | body | no | length 1..256 | A description for this job. You can use any string within the permitted length. Descriptions don't need to be unique and can be used for multiple jobs. |
| `Priority` | integer | body | yes | range 0..2147483647 | The numerical priority for this job. Higher numbers indicate higher priority. |
| `RoleArn` | string | body | yes | length 1..2048; pattern `^arn:[^:]+:iam::\d{12}:role/` | The Amazon Resource Name (ARN) for the Identity and Access Management (IAM) role that Batch Operations will use to run this job's action on every object in the manifest. |
| `Tags` | list<[S3Tag](shapes-2.md#s3tag)> | body | no |  | A set of tags to associate with the S3 Batch Operations job. This is an optional parameter. |
| `ManifestGenerator` | [JobManifestGenerator](shapes-1.md#jobmanifestgenerator) | body | no |  | The attribute container for the ManifestGenerator details. Jobs must be created with either a manifest file or a ManifestGenerator, but not both. |

Response (`CreateJobResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `JobId` | string | body | length 5..36; pattern `^[a-zA-Z0-9\-\_]+$` | The ID for this job. Amazon S3 generates this ID automatically and returns it after a successful `Create Job` request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`IdempotencyException`](shapes-1.md#idempotencyexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `CreateMultiRegionAccessPoint`

- Note:<br>This operation is not supported by directory buckets.<br>Creates a Multi-Region Access Point and associates it with the specified buckets. For more information about creating Multi-Region Access Points, see [Creating Multi-Region Access Points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CreatingMultiRegionAccessPoints.html) in the Amazon S3 User Guide.<br>This action will always be routed to the US West (Oregon) Region. For more information about the restrictions around working with Multi-Region Access Points, see [Multi-Region Access Point restrictions and limitations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointRestrictions.html) in the Amazon S3 User Guide.<br>This request is asynchronous, meaning that you might receive a response before the command has completed. When this request provides a response, it provides a token that you can use to monitor the status of the request with `DescribeMultiRegionAccessPointOperation`.<br>The following actions are related to `CreateMultiRegionAccessPoint`:<br>- [DeleteMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteMultiRegionAccessPoint.html)<br>- [DescribeMultiRegionAccessPointOperation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DescribeMultiRegionAccessPointOperation.html)<br>- [GetMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetMultiRegionAccessPoint.html)<br>- [ListMultiRegionAccessPoints](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListMultiRegionAccessPoints.html)
- HTTP: `POST /v20180820/async-requests/mrap/create` (success 200)
- CLI: `aws s3control create-multi-region-access-point`
- boto3: `create_multi_region_access_point` (client `s3control`)
- IAM actions: `s3:CreateMultiRegionAccessPoint`

Request (`CreateMultiRegionAccessPointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for the owner of the Multi-Region Access Point. The owner of the Multi-Region Access Point also must own the underlying buckets. |
| `ClientToken` | string | body | yes | length 0..64; pattern `^\S+$` | An idempotency token used to identify the request and guarantee that requests are unique. |
| `Details` | [CreateMultiRegionAccessPointInput](shapes-1.md#createmultiregionaccesspointinput) | body | yes |  | A container element containing details about the Multi-Region Access Point. |

Response (`CreateMultiRegionAccessPointResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestTokenARN` | string | body | length 1..1024; pattern `^arn:.+$` | The request token associated with the request. You can use this token with [DescribeMultiRegionAccessPointOperation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DescribeMultiRegionAccessPointOperation.html) to determine the status of asynchronous requests. |

### `CreateStorageLensGroup`

- Creates a new S3 Storage Lens group and associates it with the specified Amazon Web Services account ID. An S3 Storage Lens group is a custom grouping of objects based on prefix, suffix, object tags, object size, object age, or a combination of these filters. For each Storage Lens group that you’ve created, you can also optionally add Amazon Web Services resource tags. For more information about S3 Storage Lens groups, see [Working with S3 Storage Lens groups](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage-lens-groups-overview.html).<br>To use this operation, you must have the permission to perform the `s3:CreateStorageLensGroup` action. If you’re trying to create a Storage Lens group with Amazon Web Services resource tags, you must also have permission to perform the `s3:TagResource` action. For more information about the required Storage Lens Groups permissions, see [Setting account permissions to use S3 Storage Lens groups](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_iam_permissions.html#storage_lens_groups_permissions).<br>For information about Storage Lens groups errors, see [List of Amazon S3 Storage Lens error codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#S3LensErrorCodeList).
- HTTP: `POST /v20180820/storagelensgroup` (success 204)
- CLI: `aws s3control create-storage-lens-group`
- boto3: `create_storage_lens_group` (client `s3control`)
- IAM actions: `s3:CreateStorageLensGroup`, `s3:TagResource`

Request (`CreateStorageLensGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID that the Storage Lens group is created from and associated with. |
| `StorageLensGroup` | [StorageLensGroup](shapes-2.md#storagelensgroup) | body | yes |  | The Storage Lens group configuration. |
| `Tags` | list<[Tag](shapes-2.md#tag)> | body | no | length 0..50 | The Amazon Web Services resource tags that you're adding to your Storage Lens group. This parameter is optional. |

Response: none

### `DeleteAccessGrant`

- Deletes the access grant from the S3 Access Grants instance. You cannot undo an access grant deletion and the grantee will no longer have access to the S3 data.<br>Permissions<br>You must have the `s3:DeleteAccessGrant` permission to use this operation.
- HTTP: `DELETE /v20180820/accessgrantsinstance/grant/{AccessGrantId}` (success 200)
- CLI: `aws s3control delete-access-grant`
- boto3: `delete_access_grant` (client `s3control`)
- IAM actions: `s3:DeleteAccessGrant`

Request (`DeleteAccessGrantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |
| `AccessGrantId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the access grant. S3 Access Grants auto-generates this ID when you create the access grant. |

Response: none

### `DeleteAccessGrantsInstance`

- Deletes your S3 Access Grants instance. You must first delete the access grants and locations before S3 Access Grants can delete the instance. See [DeleteAccessGrant](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessGrant.html) and [DeleteAccessGrantsLocation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessGrantsLocation.html). If you have associated an IAM Identity Center instance with your S3 Access Grants instance, you must first dissassociate the Identity Center instance from the S3 Access Grants instance before you can delete the S3 Access Grants instance. See [AssociateAccessGrantsIdentityCenter](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_AssociateAccessGrantsIdentityCenter.html) and [DissociateAccessGrantsIdentityCenter](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DissociateAccessGrantsIdentityCenter.html).<br>Permissions<br>You must have the `s3:DeleteAccessGrantsInstance` permission to use this operation.
- HTTP: `DELETE /v20180820/accessgrantsinstance` (success 200)
- CLI: `aws s3control delete-access-grants-instance`
- boto3: `delete_access_grants_instance` (client `s3control`)
- IAM actions: `s3:DeleteAccessGrantsInstance`

Request (`DeleteAccessGrantsInstanceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |

Response: none

### `DeleteAccessGrantsInstanceResourcePolicy`

- Deletes the resource policy of the S3 Access Grants instance. The resource policy is used to manage cross-account access to your S3 Access Grants instance. By deleting the resource policy, you delete any cross-account permissions to your S3 Access Grants instance.<br>Permissions<br>You must have the `s3:DeleteAccessGrantsInstanceResourcePolicy` permission to use this operation.
- HTTP: `DELETE /v20180820/accessgrantsinstance/resourcepolicy` (success 200)
- CLI: `aws s3control delete-access-grants-instance-resource-policy`
- boto3: `delete_access_grants_instance_resource_policy` (client `s3control`)
- IAM actions: `s3:DeleteAccessGrantsInstanceResourcePolicy`

Request (`DeleteAccessGrantsInstanceResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |

Response: none

### `DeleteAccessGrantsLocation`

- Deregisters a location from your S3 Access Grants instance. You can only delete a location registration from an S3 Access Grants instance if there are no grants associated with this location. See [Delete a grant](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessGrant.html) for information on how to delete grants. You need to have at least one registered location in your S3 Access Grants instance in order to create access grants.<br>Permissions<br>You must have the `s3:DeleteAccessGrantsLocation` permission to use this operation.
- HTTP: `DELETE /v20180820/accessgrantsinstance/location/{AccessGrantsLocationId}` (success 200)
- CLI: `aws s3control delete-access-grants-location`
- boto3: `delete_access_grants_location` (client `s3control`)
- IAM actions: `s3:DeleteAccessGrantsLocation`

Request (`DeleteAccessGrantsLocationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |
| `AccessGrantsLocationId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the registered location that you are deregistering from your S3 Access Grants instance. S3 Access Grants assigned this ID when you registered the location. S3 Access Grants assigns the ID `default` to the default location `s3://` and assigns an auto-generated ID to other locations that you register. |

Response: none

### `DeleteAccessPoint`

- Deletes the specified access point.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPoint.html#API_control_DeleteAccessPoint_Examples) section.<br>The following actions are related to `DeleteAccessPoint`:<br>- [CreateAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateAccessPoint.html)<br>- [GetAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPoint.html)<br>- [ListAccessPoints](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessPoints.html)
- HTTP: `DELETE /v20180820/accesspoint/{Name}` (success 200)
- CLI: `aws s3control delete-access-point`
- boto3: `delete_access_point` (client `s3control`)
- IAM actions: `s3:DeleteAccessPoint`, `s3express:DeleteAccessPoint`, `s3-outposts:DeleteAccessPoint`

Request (`DeleteAccessPointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for the account that owns the specified access point. |
| `Name` | string | uri | yes | length 3..255 | The name of the access point you want to delete.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the access point accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/accesspoint/<my-accesspoint-name>`. For example, to access the access point `reports-ap` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/accesspoint/reports-ap`. The value must be URL encoded. |

Response: none

### `DeleteAccessPointForObjectLambda`

- Note:<br>This operation is not supported by directory buckets.<br>Deletes the specified Object Lambda Access Point.<br>The following actions are related to `DeleteAccessPointForObjectLambda`:<br>- [CreateAccessPointForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateAccessPointForObjectLambda.html)<br>- [GetAccessPointForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPointForObjectLambda.html)<br>- [ListAccessPointsForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessPointsForObjectLambda.html)
- HTTP: `DELETE /v20180820/accesspointforobjectlambda/{Name}` (success 200)
- CLI: `aws s3control delete-access-point-for-object-lambda`
- boto3: `delete_access_point_for_object_lambda` (client `s3control`)
- IAM actions: `s3:DeleteAccessPointForObjectLambda`

Request (`DeleteAccessPointForObjectLambdaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID for the account that owns the specified Object Lambda Access Point. |
| `Name` | string | uri | yes | length 3..45; pattern `^[a-z0-9]([a-z0-9\-]*[a-z0-9])?$` | The name of the access point you want to delete. |

Response: none

### `DeleteAccessPointPolicy`

- Deletes the access point policy for the specified access point.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPointPolicy.html#API_control_DeleteAccessPointPolicy_Examples) section.<br>The following actions are related to `DeleteAccessPointPolicy`:<br>- [PutAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessPointPolicy.html)<br>- [GetAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPointPolicy.html)
- HTTP: `DELETE /v20180820/accesspoint/{Name}/policy` (success 200)
- CLI: `aws s3control delete-access-point-policy`
- boto3: `delete_access_point_policy` (client `s3control`)
- IAM actions: `s3:DeleteAccessPointPolicy`, `s3express:DeleteAccessPointPolicy`, `s3-outposts:DeleteAccessPointPolicy`

Request (`DeleteAccessPointPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID for the account that owns the specified access point. |
| `Name` | string | uri | yes | length 3..255 | The name of the access point whose policy you want to delete.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the access point accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/accesspoint/<my-accesspoint-name>`. For example, to access the access point `reports-ap` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/accesspoint/reports-ap`. The value must be URL encoded. |

Response: none

### `DeleteAccessPointPolicyForObjectLambda`

- Note:<br>This operation is not supported by directory buckets.<br>Removes the resource policy for an Object Lambda Access Point.<br>The following actions are related to `DeleteAccessPointPolicyForObjectLambda`:<br>- [GetAccessPointPolicyForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPointPolicyForObjectLambda.html)<br>- [PutAccessPointPolicyForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessPointPolicyForObjectLambda.html)
- HTTP: `DELETE /v20180820/accesspointforobjectlambda/{Name}/policy` (success 200)
- CLI: `aws s3control delete-access-point-policy-for-object-lambda`
- boto3: `delete_access_point_policy_for_object_lambda` (client `s3control`)
- IAM actions: `s3:DeleteAccessPointPolicyForObjectLambda`

Request (`DeleteAccessPointPolicyForObjectLambdaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID for the account that owns the specified Object Lambda Access Point. |
| `Name` | string | uri | yes | length 3..45; pattern `^[a-z0-9]([a-z0-9\-]*[a-z0-9])?$` | The name of the Object Lambda Access Point you want to delete the policy for. |

Response: none

### `DeleteAccessPointScope`

- Deletes an existing access point scope for a directory bucket.<br>Note:<br>When you delete the scope of an access point, all prefixes and permissions are deleted.<br>To use this operation, you must have the permission to perform the `s3express:DeleteAccessPointScope` action.<br>For information about REST API errors, see [REST error responses](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#RESTErrorResponses).
- HTTP: `DELETE /v20180820/accesspoint/{Name}/scope` (success 200)
- CLI: `aws s3control delete-access-point-scope`
- boto3: `delete_access_point_scope` (client `s3control`)
- IAM actions: `s3express:DeleteAccessPointScope`

Request (`DeleteAccessPointScopeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID that owns the access point with the scope that you want to delete. |
| `Name` | string | uri | yes | length 3..255 | The name of the access point with the scope that you want to delete. |

Response: none

### `DeleteBucket`

- Note:<br>This action deletes an Amazon S3 on Outposts bucket. To delete an S3 bucket, see [DeleteBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucket.html) in the Amazon S3 API Reference.<br>Deletes the Amazon S3 on Outposts bucket. All objects (including all object versions and delete markers) in the bucket must be deleted before the bucket itself can be deleted. For more information, see [Using Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in Amazon S3 User Guide.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucket.html#API_control_DeleteBucket_Examples) section.<br>Related Resources<br>- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateBucket.html)<br>- [GetBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucket.html)<br>- [DeleteObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteObject.html)
- HTTP: `DELETE /v20180820/bucket/{Bucket}` (success 200)
- CLI: `aws s3control delete-bucket`
- boto3: `delete_bucket` (client `s3control`)
- IAM actions: `s3-outposts:DeleteBucket`

Request (`DeleteBucketRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID that owns the Outposts bucket. |
| `Bucket` | string | uri | yes | length 3..255 | Specifies the bucket being deleted.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |

Response: none

### `DeleteBucketLifecycleConfiguration`

- Note:<br>This action deletes an Amazon S3 on Outposts bucket's lifecycle configuration. To delete an S3 bucket's lifecycle configuration, see [DeleteBucketLifecycle](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketLifecycle.html) in the Amazon S3 API Reference.<br>Deletes the lifecycle configuration from the specified Outposts bucket. Amazon S3 on Outposts removes all the lifecycle configuration rules in the lifecycle subresource associated with the bucket. Your objects never expire, and Amazon S3 on Outposts no longer automatically deletes any objects on the basis of rules contained in the deleted lifecycle configuration. For more information, see [Using Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in Amazon S3 User Guide.<br>To use this operation, you must have permission to perform the `s3-outposts:PutLifecycleConfiguration` action. By default, the bucket owner has this permission and the Outposts bucket owner can grant this permission to others.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucketLifecycleConfiguration.html#API_control_DeleteBucketLifecycleConfiguration_Examples) section.<br>For more information about object expiration, see [Elements to Describe Lifecycle Actions](https://docs.aws.amazon.com/AmazonS3/latest/dev/intro-lifecycle-rules.html#intro-lifecycle-rules-actions).<br>Related actions include:<br>- [PutBucketLifecycleConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketLifecycleConfiguration.html)<br>- [GetBucketLifecycleConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketLifecycleConfiguration.html)
- HTTP: `DELETE /v20180820/bucket/{Bucket}/lifecycleconfiguration` (success 200)
- CLI: `aws s3control delete-bucket-lifecycle-configuration`
- boto3: `delete_bucket_lifecycle_configuration` (client `s3control`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3-outposts:PutLifecycleConfiguration`

Request (`DeleteBucketLifecycleConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID of the lifecycle configuration to delete. |
| `Bucket` | string | uri | yes | length 3..255 | Specifies the bucket.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |

Response: none

### `DeleteBucketPolicy`

- Note:<br>This action deletes an Amazon S3 on Outposts bucket policy. To delete an S3 bucket policy, see [DeleteBucketPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketPolicy.html) in the Amazon S3 API Reference.<br>This implementation of the DELETE action uses the policy subresource to delete the policy of a specified Amazon S3 on Outposts bucket. If you are using an identity other than the root user of the Amazon Web Services account that owns the bucket, the calling identity must have the `s3-outposts:DeleteBucketPolicy` permissions on the specified Outposts bucket and belong to the bucket owner's account to use this action. For more information, see [Using Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in Amazon S3 User Guide.<br>If you don't have `DeleteBucketPolicy` permissions, Amazon S3 returns a `403 Access Denied` error. If you have the correct permissions, but you're not using an identity that belongs to the bucket owner's account, Amazon S3 returns a `405 Method Not Allowed` error.<br>Important:<br>As a security precaution, the root user of the Amazon Web Services account that owns a bucket can always use this action, even if the policy explicitly denies the root user the ability to perform this action.<br>For more information about bucket policies, see [Using Bucket Policies and User Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-iam-policies.html).<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucketPolicy.html#API_control_DeleteBucketPolicy_Examples) section.<br>The following actions are related to `DeleteBucketPolicy`:<br>- [GetBucketPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketPolicy.html)<br>- [PutBucketPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketPolicy.html)
- HTTP: `DELETE /v20180820/bucket/{Bucket}/policy` (success 200)
- CLI: `aws s3control delete-bucket-policy`
- boto3: `delete_bucket_policy` (client `s3control`)
- IAM actions: `s3-outposts:DeleteBucketPolicy`

Request (`DeleteBucketPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID of the Outposts bucket. |
| `Bucket` | string | uri | yes | length 3..255 | Specifies the bucket.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |

Response: none

### `DeleteBucketReplication`

- Note:<br>This operation deletes an Amazon S3 on Outposts bucket's replication configuration. To delete an S3 bucket's replication configuration, see [DeleteBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketReplication.html) in the Amazon S3 API Reference.<br>Deletes the replication configuration from the specified S3 on Outposts bucket.<br>To use this operation, you must have permissions to perform the `s3-outposts:PutReplicationConfiguration` action. The Outposts bucket owner has this permission by default and can grant it to others. For more information about permissions, see [Setting up IAM with S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3OutpostsIAM.html) and [Managing access to S3 on Outposts buckets](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3OutpostsBucketPolicy.html) in the Amazon S3 User Guide.<br>Note:<br>It can take a while to propagate `PUT` or `DELETE` requests for a replication configuration to all S3 on Outposts systems. Therefore, the replication configuration that's returned by a `GET` request soon after a `PUT` or `DELETE` request might return a more recent result than what's on the Outpost. If an Outpost is offline, the delay in updating the replication configuration on that Outpost can be significant.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucketReplication.html#API_control_DeleteBucketReplication_Examples) section.<br>For information about S3 replication on Outposts configuration, see [Replicating objects for S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3OutpostsReplication.html) in the Amazon S3 User Guide.<br>The following operations are related to `DeleteBucketReplication`:<br>- [PutBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketReplication.html)<br>- [GetBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketReplication.html)
- HTTP: `DELETE /v20180820/bucket/{Bucket}/replication` (success 200)
- CLI: `aws s3control delete-bucket-replication`
- boto3: `delete_bucket_replication` (client `s3control`)
- IAM actions: not listed in the Service Authorization Reference
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `s3-outposts:PutReplicationConfiguration`

Request (`DeleteBucketReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the Outposts bucket to delete the replication configuration for. |
| `Bucket` | string | uri | yes | length 3..255 | Specifies the S3 on Outposts bucket to delete the replication configuration for.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |

Response: none

### `DeleteBucketTagging`

- Note:<br>This action deletes an Amazon S3 on Outposts bucket's tags. To delete an S3 bucket tags, see [DeleteBucketTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketTagging.html) in the Amazon S3 API Reference.<br>Deletes the tags from the Outposts bucket. For more information, see [Using Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in Amazon S3 User Guide.<br>To use this action, you must have permission to perform the `PutBucketTagging` action. By default, the bucket owner has this permission and can grant this permission to others.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucketTagging.html#API_control_DeleteBucketTagging_Examples) section.<br>The following actions are related to `DeleteBucketTagging`:<br>- [GetBucketTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketTagging.html)<br>- [PutBucketTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketTagging.html)
- HTTP: `DELETE /v20180820/bucket/{Bucket}/tagging` (success 204)
- CLI: `aws s3control delete-bucket-tagging`
- boto3: `delete_bucket_tagging` (client `s3control`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteBucketTaggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the Outposts bucket tag set to be removed. |
| `Bucket` | string | uri | yes | length 3..255 | The bucket ARN that has the tag set to be removed.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |

Response: none

### `DeleteJobTagging`

- Removes the entire tag set from the specified S3 Batch Operations job.<br>Permissions<br>To use the `DeleteJobTagging` operation, you must have permission to perform the `s3:DeleteJobTagging` action. For more information, see [Controlling access and labeling jobs using tags](https://docs.aws.amazon.com/AmazonS3/latest/dev/batch-ops-managing-jobs.html#batch-ops-job-tags) in the Amazon S3 User Guide.<br>Related actions include:<br>- [CreateJob](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateJob.html)<br>- [GetJobTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetJobTagging.html)<br>- [PutJobTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutJobTagging.html)
- HTTP: `DELETE /v20180820/jobs/{JobId}/tagging` (success 200)
- CLI: `aws s3control delete-job-tagging`
- boto3: `delete_job_tagging` (client `s3control`)
- IAM actions: `s3:DeleteJobTagging`

Request (`DeleteJobTaggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID associated with the S3 Batch Operations job. |
| `JobId` | string | uri | yes | length 5..36; pattern `^[a-zA-Z0-9\-\_]+$` | The ID for the S3 Batch Operations job whose tags you want to delete. |

Response (`DeleteJobTaggingResult`):

(no members)

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DeleteMultiRegionAccessPoint`

- Note:<br>This operation is not supported by directory buckets.<br>Deletes a Multi-Region Access Point. This action does not delete the buckets associated with the Multi-Region Access Point, only the Multi-Region Access Point itself.<br>This action will always be routed to the US West (Oregon) Region. For more information about the restrictions around working with Multi-Region Access Points, see [Multi-Region Access Point restrictions and limitations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointRestrictions.html) in the Amazon S3 User Guide.<br>This request is asynchronous, meaning that you might receive a response before the command has completed. When this request provides a response, it provides a token that you can use to monitor the status of the request with `DescribeMultiRegionAccessPointOperation`.<br>The following actions are related to `DeleteMultiRegionAccessPoint`:<br>- [CreateMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateMultiRegionAccessPoint.html)<br>- [DescribeMultiRegionAccessPointOperation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DescribeMultiRegionAccessPointOperation.html)<br>- [GetMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetMultiRegionAccessPoint.html)<br>- [ListMultiRegionAccessPoints](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListMultiRegionAccessPoints.html)
- HTTP: `POST /v20180820/async-requests/mrap/delete` (success 200)
- CLI: `aws s3control delete-multi-region-access-point`
- boto3: `delete_multi_region_access_point` (client `s3control`)
- IAM actions: `s3:DeleteMultiRegionAccessPoint`

Request (`DeleteMultiRegionAccessPointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for the owner of the Multi-Region Access Point. |
| `ClientToken` | string | body | yes | length 0..64; pattern `^\S+$` | An idempotency token used to identify the request and guarantee that requests are unique. |
| `Details` | [DeleteMultiRegionAccessPointInput](shapes-1.md#deletemultiregionaccesspointinput) | body | yes |  | A container element containing details about the Multi-Region Access Point. |

Response (`DeleteMultiRegionAccessPointResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `RequestTokenARN` | string | body | length 1..1024; pattern `^arn:.+$` | The request token associated with the request. You can use this token with [DescribeMultiRegionAccessPointOperation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DescribeMultiRegionAccessPointOperation.html) to determine the status of asynchronous requests. |

### `DeletePublicAccessBlock`

- Note:<br>This operation is not supported by directory buckets.<br>Removes the `PublicAccessBlock` configuration for an Amazon Web Services account. This operation might be restricted when the account is managed by organization-level Block Public Access policies. You’ll get an Access Denied (403) error when the account is managed by organization-level Block Public Access policies. Organization-level policies override account-level settings, preventing direct account-level modifications. For more information, see [Using Amazon S3 block public access](https://docs.aws.amazon.com/AmazonS3/latest/dev/access-control-block-public-access.html).<br>Related actions include:<br>- [GetPublicAccessBlock](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetPublicAccessBlock.html)<br>- [PutPublicAccessBlock](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutPublicAccessBlock.html)
- HTTP: `DELETE /v20180820/configuration/publicAccessBlock` (success 200)
- CLI: `aws s3control delete-public-access-block`
- boto3: `delete_public_access_block` (client `s3control`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeletePublicAccessBlockRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID for the Amazon Web Services account whose `PublicAccessBlock` configuration you want to remove. |

Response: none

### `DeleteStorageLensConfiguration`

- Note:<br>This operation is not supported by directory buckets.<br>Deletes the Amazon S3 Storage Lens configuration. For more information about S3 Storage Lens, see [Assessing your storage activity and usage with Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage_lens.html) in the Amazon S3 User Guide.<br>Note:<br>To use this action, you must have permission to perform the `s3:DeleteStorageLensConfiguration` action. For more information, see [Setting permissions to use Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage_lens_iam_permissions.html) in the Amazon S3 User Guide.
- HTTP: `DELETE /v20180820/storagelens/{ConfigId}` (success 200)
- CLI: `aws s3control delete-storage-lens-configuration`
- boto3: `delete_storage_lens_configuration` (client `s3control`)
- IAM actions: `s3:DeleteStorageLensConfiguration`

Request (`DeleteStorageLensConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-\_]+$` | The ID of the S3 Storage Lens configuration. |
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID of the requester. |

Response: none

### `DeleteStorageLensConfigurationTagging`

- Note:<br>This operation is not supported by directory buckets.<br>Deletes the Amazon S3 Storage Lens configuration tags. For more information about S3 Storage Lens, see [Assessing your storage activity and usage with Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage_lens.html) in the Amazon S3 User Guide.<br>Note:<br>To use this action, you must have permission to perform the `s3:DeleteStorageLensConfigurationTagging` action. For more information, see [Setting permissions to use Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage_lens_iam_permissions.html) in the Amazon S3 User Guide.
- HTTP: `DELETE /v20180820/storagelens/{ConfigId}/tagging` (success 200)
- CLI: `aws s3control delete-storage-lens-configuration-tagging`
- boto3: `delete_storage_lens_configuration_tagging` (client `s3control`)
- IAM actions: `s3:DeleteStorageLensConfigurationTagging`

Request (`DeleteStorageLensConfigurationTaggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-\_]+$` | The ID of the S3 Storage Lens configuration. |
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID of the requester. |

Response (`DeleteStorageLensConfigurationTaggingResult`):

(no members)

### `DeleteStorageLensGroup`

- Deletes an existing S3 Storage Lens group.<br>To use this operation, you must have the permission to perform the `s3:DeleteStorageLensGroup` action. For more information about the required Storage Lens Groups permissions, see [Setting account permissions to use S3 Storage Lens groups](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_iam_permissions.html#storage_lens_groups_permissions).<br>For information about Storage Lens groups errors, see [List of Amazon S3 Storage Lens error codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#S3LensErrorCodeList).
- HTTP: `DELETE /v20180820/storagelensgroup/{Name}` (success 204)
- CLI: `aws s3control delete-storage-lens-group`
- boto3: `delete_storage_lens_group` (client `s3control`)
- IAM actions: `s3:DeleteStorageLensGroup`

Request (`DeleteStorageLensGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-\_]+$` | The name of the Storage Lens group that you're trying to delete. |
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID used to create the Storage Lens group that you're trying to delete. |

Response: none

### `DescribeJob`

- Retrieves the configuration parameters and status for a Batch Operations job. For more information, see [S3 Batch Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/batch-ops.html) in the Amazon S3 User Guide.<br>Permissions<br>To use the `DescribeJob` operation, you must have permission to perform the `s3:DescribeJob` action.<br>Related actions include:<br>- [CreateJob](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateJob.html)<br>- [ListJobs](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListJobs.html)<br>- [UpdateJobPriority](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UpdateJobPriority.html)<br>- [UpdateJobStatus](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_UpdateJobStatus.html)
- HTTP: `GET /v20180820/jobs/{JobId}` (success 200)
- CLI: `aws s3control describe-job`
- boto3: `describe_job` (client `s3control`)
- IAM actions: `s3:DescribeJob`

Request (`DescribeJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID associated with the S3 Batch Operations job. |
| `JobId` | string | uri | yes | length 5..36; pattern `^[a-zA-Z0-9\-\_]+$` | The ID for the job whose information you want to retrieve. |

Response (`DescribeJobResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Job` | [JobDescriptor](shapes-1.md#jobdescriptor) | body |  | Contains the configuration parameters and status for the job specified in the `Describe Job` request. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `DescribeMultiRegionAccessPointOperation`

- Note:<br>This operation is not supported by directory buckets.<br>Retrieves the status of an asynchronous request to manage a Multi-Region Access Point. For more information about managing Multi-Region Access Points and how asynchronous requests work, see [Using Multi-Region Access Points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MrapOperations.html) in the Amazon S3 User Guide.<br>The following actions are related to `GetMultiRegionAccessPoint`:<br>- [CreateMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateMultiRegionAccessPoint.html)<br>- [DeleteMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteMultiRegionAccessPoint.html)<br>- [GetMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetMultiRegionAccessPoint.html)<br>- [ListMultiRegionAccessPoints](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListMultiRegionAccessPoints.html)
- HTTP: `GET /v20180820/async-requests/mrap/{RequestTokenARN+}` (success 200)
- CLI: `aws s3control describe-multi-region-access-point-operation`
- boto3: `describe_multi_region_access_point_operation` (client `s3control`)
- IAM actions: `s3:DescribeMultiRegionAccessPointOperation`

Request (`DescribeMultiRegionAccessPointOperationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for the owner of the Multi-Region Access Point. |
| `RequestTokenARN` | string | uri | yes | length 1..1024; pattern `^arn:.+$` | The request token associated with the request you want to know about. This request token is returned as part of the response when you make an asynchronous request. You provide this token to query about the status of the asynchronous action. |

Response (`DescribeMultiRegionAccessPointOperationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AsyncOperation` | [AsyncOperation](shapes-1.md#asyncoperation) | body |  | A container element containing the details of the asynchronous operation. |

### `DissociateAccessGrantsIdentityCenter`

- Dissociates the Amazon Web Services IAM Identity Center instance from the S3 Access Grants instance.<br>If your IAM Identity Center instance uses the simplified experience for trusted identity propagation, you can dissociate it. Your grants that use IAM Identity Center user and group IDs keep working. Grants with an application ARN stop giving access. To keep access for those users, create grants without an application ARN. Before you dissociate, confirm that your users can still access their data.<br>Permissions<br>You must have the `s3:DissociateAccessGrantsIdentityCenter` permission to use this operation.<br>Additional Permissions<br>You must have the `sso:DeleteApplication` permission to use this operation.
- HTTP: `DELETE /v20180820/accessgrantsinstance/identitycenter` (success 200)
- CLI: `aws s3control dissociate-access-grants-identity-center`
- boto3: `dissociate_access_grants_identity_center` (client `s3control`)
- IAM actions: `s3:DissociateAccessGrantsIdentityCenter`, `sso:DeleteApplication`

Request (`DissociateAccessGrantsIdentityCenterRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |

Response: none

### `GetAccessGrant`

- Get the details of an access grant from your S3 Access Grants instance.<br>Permissions<br>You must have the `s3:GetAccessGrant` permission to use this operation.
- HTTP: `GET /v20180820/accessgrantsinstance/grant/{AccessGrantId}` (success 200)
- CLI: `aws s3control get-access-grant`
- boto3: `get_access_grant` (client `s3control`)
- IAM actions: `s3:GetAccessGrant`

Request (`GetAccessGrantRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |
| `AccessGrantId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the access grant. S3 Access Grants auto-generates this ID when you create the access grant. |

Response (`GetAccessGrantResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreatedAt` | timestamp | body |  | The date and time when you created the access grant. |
| `AccessGrantId` | string | body | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the access grant. S3 Access Grants auto-generates this ID when you create the access grant. |
| `AccessGrantArn` | string | body | length 1..2048; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:access\-grants\/grant/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) of the access grant. |
| `Grantee` | [Grantee](shapes-1.md#grantee) | body |  | The user, group, role, or attribute to which you are granting access. The grantee can be an IAM user or role, a directory user or group, or an attribute. A directory user or group comes from your corporate directory. Your users can sign in through IAM Identity Center or through [IAM federation with trusted identity propagation (TIP)](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation.html). IAM Identity Center instances use the legacy experience until you turn on the [simplified experience for trusted identity propagation](https://docs.aws.amazon.com/singlesignon/latest/userguide/simplified-tip-overview.html). If your instance uses the legacy experience, associate it with your S3 Access Grants instance. |
| `Permission` | [Permission](shapes-1.md#permission) | body |  | The type of permission that was granted in the access grant. Can be one of the following values:<br>- `READ` – Grant read-only access to the S3 data.<br>- `WRITE` – Grant write-only access to the S3 data.<br>- `READWRITE` – Grant both read and write access to the S3 data. |
| `AccessGrantsLocationId` | string | body | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the registered location to which you are granting access. S3 Access Grants assigns this ID when you register the location. S3 Access Grants assigns the ID `default` to the default location `s3://` and assigns an auto-generated ID to other locations that you register. |
| `AccessGrantsLocationConfiguration` | [AccessGrantsLocationConfiguration](shapes-1.md#accessgrantslocationconfiguration) | body |  | The configuration options of the grant location. The grant location is the S3 path to the data to which you are granting access. |
| `GrantScope` | string | body | length 1..2000; pattern `^.+$` | The S3 path of the data to which you are granting access. It is the result of appending the `Subprefix` to the location scope. |
| `ApplicationArn` | string | body | length 10..1224; pattern `^arn:[^:]+:sso::\d{12}:application/.*$` | The Amazon Resource Name (ARN) of an Amazon Web Services IAM Identity Center application associated with your Identity Center instance. If the grant includes an application ARN, the grantee can only access the S3 data through this application.<br>Grants with an application ARN match only users who sign in through an IAM Identity Center instance that uses the legacy experience, not the simplified experience for trusted identity propagation. |

### `GetAccessGrantsInstance`

- Retrieves the S3 Access Grants instance for a Region in your account.<br>Permissions<br>You must have the `s3:GetAccessGrantsInstance` permission to use this operation.<br>Note:<br>`GetAccessGrantsInstance` is not supported for cross-account access. You can only call the API from the account that owns the S3 Access Grants instance.
- HTTP: `GET /v20180820/accessgrantsinstance` (success 200)
- CLI: `aws s3control get-access-grants-instance`
- boto3: `get_access_grants_instance` (client `s3control`)
- IAM actions: `s3:GetAccessGrantsInstance`

Request (`GetAccessGrantsInstanceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |

Response (`GetAccessGrantsInstanceResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessGrantsInstanceArn` | string | body | length 1..2048; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:access\-grants\/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) of the S3 Access Grants instance. |
| `AccessGrantsInstanceId` | string | body | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the S3 Access Grants instance. The ID is `default`. You can have one S3 Access Grants instance per Region per account. |
| `IdentityCenterArn` | string | body | length 10..1224; pattern `^arn:[^:]+:sso::(\d{12}){0,1}:instance/.*$`; deprecated: IdentityCenterArn has been deprecated. Use IdentityCenterInstanceArn or IdentityCenterApplicationArn. | If you associated your S3 Access Grants instance with an Amazon Web Services IAM Identity Center instance, this field returns the Amazon Resource Name (ARN) of the IAM Identity Center instance application; a subresource of the original Identity Center instance. S3 Access Grants creates this Identity Center application for the specific S3 Access Grants instance. |
| `IdentityCenterInstanceArn` | string | body | length 10..1224; pattern `^arn:[^:]+:sso::(\d{12}){0,1}:instance/.*$` | The Amazon Resource Name (ARN) of the Amazon Web Services IAM Identity Center instance that you are associating with your S3 Access Grants instance. An IAM Identity Center instance is your corporate identity directory that you added to the IAM Identity Center. You can use the [ListInstances](https://docs.aws.amazon.com/singlesignon/latest/APIReference/API_ListInstances.html) API operation to retrieve a list of your Identity Center instances and their ARNs. |
| `IdentityCenterApplicationArn` | string | body | length 10..1224; pattern `^arn:[^:]+:sso::\d{12}:application/.*$` | If you associated your S3 Access Grants instance with an Amazon Web Services IAM Identity Center instance, this field returns the Amazon Resource Name (ARN) of the IAM Identity Center instance application; a subresource of the original Identity Center instance. S3 Access Grants creates this Identity Center application for the specific S3 Access Grants instance. |
| `CreatedAt` | timestamp | body |  | The date and time when you created the S3 Access Grants instance. |

### `GetAccessGrantsInstanceForPrefix`

- Retrieve the S3 Access Grants instance that contains a particular prefix.<br>Permissions<br>You must have the `s3:GetAccessGrantsInstanceForPrefix` permission for the caller account to use this operation.<br>Additional Permissions<br>The prefix owner account must grant you the following permissions to their S3 Access Grants instance: `s3:GetAccessGrantsInstanceForPrefix`.
- HTTP: `GET /v20180820/accessgrantsinstance/prefix` (success 200)
- CLI: `aws s3control get-access-grants-instance-for-prefix`
- boto3: `get_access_grants_instance_for_prefix` (client `s3control`)
- IAM actions: `s3:GetAccessGrantsInstanceForPrefix`

Request (`GetAccessGrantsInstanceForPrefixRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The ID of the Amazon Web Services account that is making this request. |
| `S3Prefix` | string | query `s3prefix` | yes | length 1..2000; pattern `^.+$` | The S3 prefix of the access grants that you would like to retrieve. |

Response (`GetAccessGrantsInstanceForPrefixResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessGrantsInstanceArn` | string | body | length 1..2048; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:access\-grants\/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) of the S3 Access Grants instance. |
| `AccessGrantsInstanceId` | string | body | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the S3 Access Grants instance. The ID is `default`. You can have one S3 Access Grants instance per Region per account. |

### `GetAccessGrantsInstanceResourcePolicy`

- Returns the resource policy of the S3 Access Grants instance.<br>Permissions<br>You must have the `s3:GetAccessGrantsInstanceResourcePolicy` permission to use this operation.
- HTTP: `GET /v20180820/accessgrantsinstance/resourcepolicy` (success 200)
- CLI: `aws s3control get-access-grants-instance-resource-policy`
- boto3: `get_access_grants_instance_resource_policy` (client `s3control`)
- IAM actions: `s3:GetAccessGrantsInstanceResourcePolicy`

Request (`GetAccessGrantsInstanceResourcePolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |

Response (`GetAccessGrantsInstanceResourcePolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | body | length 1..350000 | The resource policy of the S3 Access Grants instance. |
| `Organization` | string | body | length 12..34; pattern `^o-[a-z0-9]{10,32}$` | The Organization of the resource policy of the S3 Access Grants instance. |
| `CreatedAt` | timestamp | body |  | The date and time when you created the S3 Access Grants instance resource policy. |

### `GetAccessGrantsLocation`

- Retrieves the details of a particular location registered in your S3 Access Grants instance.<br>Permissions<br>You must have the `s3:GetAccessGrantsLocation` permission to use this operation.
- HTTP: `GET /v20180820/accessgrantsinstance/location/{AccessGrantsLocationId}` (success 200)
- CLI: `aws s3control get-access-grants-location`
- boto3: `get_access_grants_location` (client `s3control`)
- IAM actions: `s3:GetAccessGrantsLocation`

Request (`GetAccessGrantsLocationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |
| `AccessGrantsLocationId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the registered location that you are retrieving. S3 Access Grants assigns this ID when you register the location. S3 Access Grants assigns the ID `default` to the default location `s3://` and assigns an auto-generated ID to other locations that you register. |

Response (`GetAccessGrantsLocationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `CreatedAt` | timestamp | body |  | The date and time when you registered the location. |
| `AccessGrantsLocationId` | string | body | length 1..64; pattern `^[a-zA-Z0-9\-]+$` | The ID of the registered location to which you are granting access. S3 Access Grants assigns this ID when you register the location. S3 Access Grants assigns the ID `default` to the default location `s3://` and assigns an auto-generated ID to other locations that you register. |
| `AccessGrantsLocationArn` | string | body | length 1..2048; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:access\-grants\/location/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) of the registered location. |
| `LocationScope` | string | body | length 1..2000; pattern `^.+$` | The S3 URI path to the registered location. The location scope can be the default S3 location `s3://`, the S3 path to a bucket, or the S3 path to a bucket and prefix. A prefix in S3 is a string of characters at the beginning of an object key name used to organize the objects that you store in your S3 buckets. For example, object key names that start with the `engineering/` prefix or object key names that start with the `marketing/campaigns/` prefix. |
| `IAMRoleArn` | string | body | length 1..2048; pattern `^arn:[^:]+:iam::\d{12}:role/` | The Amazon Resource Name (ARN) of the IAM role for the registered location. S3 Access Grants assumes this role to manage access to the registered location. |

### `GetAccessPoint`

- Returns configuration information about the specified access point.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPoint.html#API_control_GetAccessPoint_Examples) section.<br>The following actions are related to `GetAccessPoint`:<br>- [CreateAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateAccessPoint.html)<br>- [DeleteAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPoint.html)<br>- [ListAccessPoints](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessPoints.html)
- HTTP: `GET /v20180820/accesspoint/{Name}` (success 200)
- CLI: `aws s3control get-access-point`
- boto3: `get_access_point` (client `s3control`)
- IAM actions: `s3:GetAccessPoint`, `s3express:GetAccessPoint`, `s3-outposts:GetAccessPoint`

Request (`GetAccessPointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for the account that owns the specified access point. |
| `Name` | string | uri | yes | length 3..255 | The name of the access point whose configuration information you want to retrieve.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the access point accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/accesspoint/<my-accesspoint-name>`. For example, to access the access point `reports-ap` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/accesspoint/reports-ap`. The value must be URL encoded. |

Response (`GetAccessPointResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 3..255 | The name of the specified access point. |
| `Bucket` | string | body | length 0..255 | The name of the bucket associated with the specified access point. |
| `NetworkOrigin` | [NetworkOrigin](shapes-1.md#networkorigin) | body |  | Indicates whether this access point allows access from the public internet. If `VpcConfiguration` is specified for this access point, then `NetworkOrigin` is `VPC`, and the access point doesn't allow access from the public internet. Otherwise, `NetworkOrigin` is `Internet`, and the access point allows access from the public internet, subject to the access point and bucket access policies.<br>This will always be true for an Amazon S3 on Outposts access point |
| `VpcConfiguration` | [VpcConfiguration](shapes-2.md#vpcconfiguration) | body |  | Contains the virtual private cloud (VPC) configuration for the specified access point.<br>Note:<br>This element is empty if this access point is an Amazon S3 on Outposts access point that is used by other Amazon Web Services services. |
| `PublicAccessBlockConfiguration` | [PublicAccessBlockConfiguration](shapes-1.md#publicaccessblockconfiguration) | body |  |  |
| `CreationDate` | timestamp | body |  | The date and time when the specified access point was created. |
| `Alias` | string | body | length 0..63; pattern `^[0-9a-z\\-]{63}$` | The name or alias of the access point. |
| `AccessPointArn` | string | body | length 4..128 | The ARN of the access point. |
| `Endpoints` | map<string, string> | body |  | The VPC endpoint for the access point. |
| `BucketAccountId` | string | body | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID associated with the S3 bucket associated with this access point. |
| `DataSourceId` | string | body | length 0..191 | The unique identifier for the data source of the access point. |
| `DataSourceType` | string | body |  | The type of the data source that the access point is attached to. |

### `GetAccessPointConfigurationForObjectLambda`

- Note:<br>This operation is not supported by directory buckets.<br>Returns configuration for an Object Lambda Access Point.<br>The following actions are related to `GetAccessPointConfigurationForObjectLambda`:<br>- [PutAccessPointConfigurationForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessPointConfigurationForObjectLambda.html)
- HTTP: `GET /v20180820/accesspointforobjectlambda/{Name}/configuration` (success 200)
- CLI: `aws s3control get-access-point-configuration-for-object-lambda`
- boto3: `get_access_point_configuration_for_object_lambda` (client `s3control`)
- IAM actions: `s3:GetAccessPointConfigurationForObjectLambda`

Request (`GetAccessPointConfigurationForObjectLambdaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID for the account that owns the specified Object Lambda Access Point. |
| `Name` | string | uri | yes | length 3..45; pattern `^[a-z0-9]([a-z0-9\-]*[a-z0-9])?$` | The name of the Object Lambda Access Point you want to return the configuration for. |

Response (`GetAccessPointConfigurationForObjectLambdaResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Configuration` | [ObjectLambdaConfiguration](shapes-1.md#objectlambdaconfiguration) | body |  | Object Lambda Access Point configuration document. |

### `GetAccessPointForObjectLambda`

- Note:<br>This operation is not supported by directory buckets.<br>Returns configuration information about the specified Object Lambda Access Point<br>The following actions are related to `GetAccessPointForObjectLambda`:<br>- [CreateAccessPointForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateAccessPointForObjectLambda.html)<br>- [DeleteAccessPointForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPointForObjectLambda.html)<br>- [ListAccessPointsForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessPointsForObjectLambda.html)
- HTTP: `GET /v20180820/accesspointforobjectlambda/{Name}` (success 200)
- CLI: `aws s3control get-access-point-for-object-lambda`
- boto3: `get_access_point_for_object_lambda` (client `s3control`)
- IAM actions: `s3:GetAccessPointForObjectLambda`

Request (`GetAccessPointForObjectLambdaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID for the account that owns the specified Object Lambda Access Point. |
| `Name` | string | uri | yes | length 3..45; pattern `^[a-z0-9]([a-z0-9\-]*[a-z0-9])?$` | The name of the Object Lambda Access Point. |

Response (`GetAccessPointForObjectLambdaResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | body | length 3..45; pattern `^[a-z0-9]([a-z0-9\-]*[a-z0-9])?$` | The name of the Object Lambda Access Point. |
| `PublicAccessBlockConfiguration` | [PublicAccessBlockConfiguration](shapes-1.md#publicaccessblockconfiguration) | body |  | Configuration to block all public access. This setting is turned on and can not be edited. |
| `CreationDate` | timestamp | body |  | The date and time when the specified Object Lambda Access Point was created. |
| `Alias` | [ObjectLambdaAccessPointAlias](shapes-1.md#objectlambdaaccesspointalias) | body |  | The alias of the Object Lambda Access Point. |

### `GetAccessPointPolicy`

- Returns the access point policy associated with the specified access point.<br>The following actions are related to `GetAccessPointPolicy`:<br>- [PutAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessPointPolicy.html)<br>- [DeleteAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPointPolicy.html)
- HTTP: `GET /v20180820/accesspoint/{Name}/policy` (success 200)
- CLI: `aws s3control get-access-point-policy`
- boto3: `get_access_point_policy` (client `s3control`)
- IAM actions: `s3:GetAccessPointPolicy`, `s3express:GetAccessPointPolicy`, `s3-outposts:GetAccessPointPolicy`

Request (`GetAccessPointPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID for the account that owns the specified access point. |
| `Name` | string | uri | yes | length 3..255 | The name of the access point whose policy you want to retrieve.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the access point accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/accesspoint/<my-accesspoint-name>`. For example, to access the access point `reports-ap` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/accesspoint/reports-ap`. The value must be URL encoded. |

Response (`GetAccessPointPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | body |  | The access point policy associated with the specified access point. |

### `GetAccessPointPolicyForObjectLambda`

- Note:<br>This operation is not supported by directory buckets.<br>Returns the resource policy for an Object Lambda Access Point.<br>The following actions are related to `GetAccessPointPolicyForObjectLambda`:<br>- [DeleteAccessPointPolicyForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPointPolicyForObjectLambda.html)<br>- [PutAccessPointPolicyForObjectLambda](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutAccessPointPolicyForObjectLambda.html)
- HTTP: `GET /v20180820/accesspointforobjectlambda/{Name}/policy` (success 200)
- CLI: `aws s3control get-access-point-policy-for-object-lambda`
- boto3: `get_access_point_policy_for_object_lambda` (client `s3control`)
- IAM actions: `s3:GetAccessPointPolicyForObjectLambda`

Request (`GetAccessPointPolicyForObjectLambdaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID for the account that owns the specified Object Lambda Access Point. |
| `Name` | string | uri | yes | length 3..45; pattern `^[a-z0-9]([a-z0-9\-]*[a-z0-9])?$` | The name of the Object Lambda Access Point. |

Response (`GetAccessPointPolicyForObjectLambdaResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | body |  | Object Lambda Access Point resource policy document. |

### `GetAccessPointPolicyStatus`

- Note:<br>This operation is not supported by directory buckets.<br>Indicates whether the specified access point currently has a policy that allows public access. For more information about public access through access points, see [Managing Data Access with Amazon S3 access points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/access-points.html) in the Amazon S3 User Guide.
- HTTP: `GET /v20180820/accesspoint/{Name}/policyStatus` (success 200)
- CLI: `aws s3control get-access-point-policy-status`
- boto3: `get_access_point_policy_status` (client `s3control`)
- IAM actions: `s3:GetAccessPointPolicyStatus`

Request (`GetAccessPointPolicyStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID for the account that owns the specified access point. |
| `Name` | string | uri | yes | length 3..255 | The name of the access point whose policy status you want to retrieve. |

Response (`GetAccessPointPolicyStatusResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PolicyStatus` | [PolicyStatus](shapes-1.md#policystatus) | body |  | Indicates the current policy status of the specified access point. |

### `GetAccessPointPolicyStatusForObjectLambda`

- Note:<br>This operation is not supported by directory buckets.<br>Returns the status of the resource policy associated with an Object Lambda Access Point.
- HTTP: `GET /v20180820/accesspointforobjectlambda/{Name}/policyStatus` (success 200)
- CLI: `aws s3control get-access-point-policy-status-for-object-lambda`
- boto3: `get_access_point_policy_status_for_object_lambda` (client `s3control`)
- IAM actions: `s3:GetAccessPointPolicyStatusForObjectLambda`

Request (`GetAccessPointPolicyStatusForObjectLambdaRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID for the account that owns the specified Object Lambda Access Point. |
| `Name` | string | uri | yes | length 3..45; pattern `^[a-z0-9]([a-z0-9\-]*[a-z0-9])?$` | The name of the Object Lambda Access Point. |

Response (`GetAccessPointPolicyStatusForObjectLambdaResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PolicyStatus` | [PolicyStatus](shapes-1.md#policystatus) | body |  |  |

### `GetAccessPointScope`

- Returns the access point scope for a directory bucket.<br>To use this operation, you must have the permission to perform the `s3express:GetAccessPointScope` action.<br>For information about REST API errors, see [REST error responses](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#RESTErrorResponses).
- HTTP: `GET /v20180820/accesspoint/{Name}/scope` (success 200)
- CLI: `aws s3control get-access-point-scope`
- boto3: `get_access_point_scope` (client `s3control`)
- IAM actions: `s3express:GetAccessPointScope`

Request (`GetAccessPointScopeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID that owns the access point with the scope that you want to retrieve. |
| `Name` | string | uri | yes | length 3..255 | The name of the access point with the scope you want to retrieve. |

Response (`GetAccessPointScopeResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Scope` | [Scope](shapes-2.md#scope) | body |  | The contents of the access point scope. |

### `GetBucket`

- Gets an Amazon S3 on Outposts bucket. For more information, see [Using Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide.<br>If you are using an identity other than the root user of the Amazon Web Services account that owns the Outposts bucket, the calling identity must have the `s3-outposts:GetBucket` permissions on the specified Outposts bucket and belong to the Outposts bucket owner's account in order to use this action. Only users from Outposts bucket owner account with the right permissions can perform actions on an Outposts bucket.<br>If you don't have `s3-outposts:GetBucket` permissions or you're not using an identity that belongs to the bucket owner's account, Amazon S3 returns a `403 Access Denied` error.<br>The following actions are related to `GetBucket` for Amazon S3 on Outposts:<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucket.html#API_control_GetBucket_Examples) section.<br>- [PutObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObject.html)<br>- [CreateBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateBucket.html)<br>- [DeleteBucket](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucket.html)
- HTTP: `GET /v20180820/bucket/{Bucket}` (success 200)
- CLI: `aws s3control get-bucket`
- boto3: `get_bucket` (client `s3control`)
- IAM actions: `s3-outposts:GetBucket`

Request (`GetBucketRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the Outposts bucket. |
| `Bucket` | string | uri | yes | length 3..255 | Specifies the bucket.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |

Response (`GetBucketResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Bucket` | string | body | length 3..255 | The Outposts bucket requested. |
| `PublicAccessBlockEnabled` | boolean | body | model default `false` |  |
| `CreationDate` | timestamp | body |  | The creation date of the Outposts bucket. |

### `GetBucketLifecycleConfiguration`

- Note:<br>This action gets an Amazon S3 on Outposts bucket's lifecycle configuration. To get an S3 bucket's lifecycle configuration, see [GetBucketLifecycleConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLifecycleConfiguration.html) in the Amazon S3 API Reference.<br>Returns the lifecycle configuration information set on the Outposts bucket. For more information, see [Using Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) and for information about lifecycle configuration, see [Object Lifecycle Management](https://docs.aws.amazon.com/AmazonS3/latest/dev/object-lifecycle-mgmt.html) in Amazon S3 User Guide.<br>To use this action, you must have permission to perform the `s3-outposts:GetLifecycleConfiguration` action. The Outposts bucket owner has this permission, by default. The bucket owner can grant this permission to others. For more information about permissions, see [Permissions Related to Bucket Subresource Operations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/using-with-s3-actions.html#using-with-s3-actions-related-to-bucket-subresources) and [Managing Access Permissions to Your Amazon S3 Resources](https://docs.aws.amazon.com/AmazonS3/latest/userguide/s3-access-control.html).<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketLifecycleConfiguration.html#API_control_GetBucketLifecycleConfiguration_Examples) section.<br>`GetBucketLifecycleConfiguration` has the following special error:<br>- Error code: `NoSuchLifecycleConfiguration`<br>- Description: The lifecycle configuration does not exist.<br>- HTTP Status Code: 404 Not Found<br>- SOAP Fault Code Prefix: Client<br>The following actions are related to `GetBucketLifecycleConfiguration`:<br>- [PutBucketLifecycleConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketLifecycleConfiguration.html)<br>- [DeleteBucketLifecycleConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucketLifecycleConfiguration.html)
- HTTP: `GET /v20180820/bucket/{Bucket}/lifecycleconfiguration` (success 200)
- CLI: `aws s3control get-bucket-lifecycle-configuration`
- boto3: `get_bucket_lifecycle_configuration` (client `s3control`)
- IAM actions: `s3-outposts:GetLifecycleConfiguration`

Request (`GetBucketLifecycleConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the Outposts bucket. |
| `Bucket` | string | uri | yes | length 3..255 | The Amazon Resource Name (ARN) of the bucket.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |

Response (`GetBucketLifecycleConfigurationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Rules` | list<[LifecycleRule](shapes-1.md#lifecyclerule)> | body |  | Container for the lifecycle rule of the Outposts bucket. |

### `GetBucketPolicy`

- Note:<br>This action gets a bucket policy for an Amazon S3 on Outposts bucket. To get a policy for an S3 bucket, see [GetBucketPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketPolicy.html) in the Amazon S3 API Reference.<br>Returns the policy of a specified Outposts bucket. For more information, see [Using Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide.<br>If you are using an identity other than the root user of the Amazon Web Services account that owns the bucket, the calling identity must have the `GetBucketPolicy` permissions on the specified bucket and belong to the bucket owner's account in order to use this action.<br>Only users from Outposts bucket owner account with the right permissions can perform actions on an Outposts bucket. If you don't have `s3-outposts:GetBucketPolicy` permissions or you're not using an identity that belongs to the bucket owner's account, Amazon S3 returns a `403 Access Denied` error.<br>Important:<br>As a security precaution, the root user of the Amazon Web Services account that owns a bucket can always use this action, even if the policy explicitly denies the root user the ability to perform this action.<br>For more information about bucket policies, see [Using Bucket Policies and User Policies](https://docs.aws.amazon.com/AmazonS3/latest/dev/using-iam-policies.html).<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketPolicy.html#API_control_GetBucketPolicy_Examples) section.<br>The following actions are related to `GetBucketPolicy`:<br>- [GetObject](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetObject.html)<br>- [PutBucketPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketPolicy.html)<br>- [DeleteBucketPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucketPolicy.html)
- HTTP: `GET /v20180820/bucket/{Bucket}/policy` (success 200)
- CLI: `aws s3control get-bucket-policy`
- boto3: `get_bucket_policy` (client `s3control`)
- IAM actions: `s3-outposts:GetBucketPolicy`

Request (`GetBucketPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the Outposts bucket. |
| `Bucket` | string | uri | yes | length 3..255 | Specifies the bucket.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |

Response (`GetBucketPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | body |  | The policy of the Outposts bucket. |

### `GetBucketReplication`

- Note:<br>This operation gets an Amazon S3 on Outposts bucket's replication configuration. To get an S3 bucket's replication configuration, see [GetBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketReplication.html) in the Amazon S3 API Reference.<br>Returns the replication configuration of an S3 on Outposts bucket. For more information about S3 on Outposts, see [Using Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide. For information about S3 replication on Outposts configuration, see [Replicating objects for S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3OutpostsReplication.html) in the Amazon S3 User Guide.<br>Note:<br>It can take a while to propagate `PUT` or `DELETE` requests for a replication configuration to all S3 on Outposts systems. Therefore, the replication configuration that's returned by a `GET` request soon after a `PUT` or `DELETE` request might return a more recent result than what's on the Outpost. If an Outpost is offline, the delay in updating the replication configuration on that Outpost can be significant.<br>This action requires permissions for the `s3-outposts:GetReplicationConfiguration` action. The Outposts bucket owner has this permission by default and can grant it to others. For more information about permissions, see [Setting up IAM with S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3OutpostsIAM.html) and [Managing access to S3 on Outposts bucket](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3OutpostsBucketPolicy.html) in the Amazon S3 User Guide.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketReplication.html#API_control_GetBucketReplication_Examples) section.<br>If you include the `Filter` element in a replication configuration, you must also include the `DeleteMarkerReplication`, `Status`, and `Priority` elements. The response also returns those elements.<br>For information about S3 on Outposts replication failure reasons, see [Replication failure reasons](https://docs.aws.amazon.com/AmazonS3/latest/userguide/outposts-replication-eventbridge.html#outposts-replication-failure-codes) in the Amazon S3 User Guide.<br>The following operations are related to `GetBucketReplication`:<br>- [PutBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketReplication.html)<br>- [DeleteBucketReplication](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucketReplication.html)
- HTTP: `GET /v20180820/bucket/{Bucket}/replication` (success 200)
- CLI: `aws s3control get-bucket-replication`
- boto3: `get_bucket_replication` (client `s3control`)
- IAM actions: `s3-outposts:GetReplicationConfiguration`

Request (`GetBucketReplicationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the Outposts bucket. |
| `Bucket` | string | uri | yes | length 3..255 | Specifies the bucket to get the replication information for.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |

Response (`GetBucketReplicationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `ReplicationConfiguration` | [ReplicationConfiguration](shapes-1.md#replicationconfiguration) | body |  | A container for one or more replication rules. A replication configuration must have at least one rule and you can add up to 100 rules. The maximum size of a replication configuration is 128 KB. |

### `GetBucketTagging`

- Note:<br>This action gets an Amazon S3 on Outposts bucket's tags. To get an S3 bucket tags, see [GetBucketTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketTagging.html) in the Amazon S3 API Reference.<br>Returns the tag set associated with the Outposts bucket. For more information, see [Using Amazon S3 on Outposts](https://docs.aws.amazon.com/AmazonS3/latest/userguide/S3onOutposts.html) in the Amazon S3 User Guide.<br>To use this action, you must have permission to perform the `GetBucketTagging` action. By default, the bucket owner has this permission and can grant this permission to others.<br>`GetBucketTagging` has the following special error:<br>- Error code: `NoSuchTagSetError`<br>- Description: There is no tag set associated with the bucket.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketTagging.html#API_control_GetBucketTagging_Examples) section.<br>The following actions are related to `GetBucketTagging`:<br>- [PutBucketTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketTagging.html)<br>- [DeleteBucketTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucketTagging.html)
- HTTP: `GET /v20180820/bucket/{Bucket}/tagging` (success 200)
- CLI: `aws s3control get-bucket-tagging`
- boto3: `get_bucket_tagging` (client `s3control`)
- IAM actions: `s3-outposts:GetBucketTagging`

Request (`GetBucketTaggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the Outposts bucket. |
| `Bucket` | string | uri | yes | length 3..255 | Specifies the bucket.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |

Response (`GetBucketTaggingResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `TagSet` | list<[S3Tag](shapes-2.md#s3tag)> | body |  | The tags set of the Outposts bucket. |

### `GetBucketVersioning`

- Note:<br>This operation returns the versioning state for S3 on Outposts buckets only. To return the versioning state for an S3 bucket, see [GetBucketVersioning](https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketVersioning.html) in the Amazon S3 API Reference.<br>Returns the versioning state for an S3 on Outposts bucket. With S3 Versioning, you can save multiple distinct copies of your objects and recover from unintended user actions and application failures.<br>If you've never set versioning on your bucket, it has no versioning state. In that case, the `GetBucketVersioning` request does not return a versioning state value.<br>For more information about versioning, see [Versioning](https://docs.aws.amazon.com/AmazonS3/latest/userguide/Versioning.html) in the Amazon S3 User Guide.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketVersioning.html#API_control_GetBucketVersioning_Examples) section.<br>The following operations are related to `GetBucketVersioning` for S3 on Outposts.<br>- [PutBucketVersioning](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketVersioning.html)<br>- [PutBucketLifecycleConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutBucketLifecycleConfiguration.html)<br>- [GetBucketLifecycleConfiguration](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketLifecycleConfiguration.html)
- HTTP: `GET /v20180820/bucket/{Bucket}/versioning` (success 200)
- CLI: `aws s3control get-bucket-versioning`
- boto3: `get_bucket_versioning` (client `s3control`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetBucketVersioningRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 on Outposts bucket. |
| `Bucket` | string | uri | yes | length 3..255 | The S3 on Outposts bucket to return the versioning state for. |

Response (`GetBucketVersioningResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Status` | [BucketVersioningStatus](shapes-1.md#bucketversioningstatus) | body |  | The versioning state of the S3 on Outposts bucket. |
| `MFADelete` | [MFADeleteStatus](shapes-1.md#mfadeletestatus) | body |  | Specifies whether MFA delete is enabled in the bucket versioning configuration. This element is returned only if the bucket has been configured with MFA delete. If MFA delete has never been configured for the bucket, this element is not returned. |

### `GetDataAccess`

- Returns a temporary access credential from S3 Access Grants to the grantee or client application. The [temporary credential](https://docs.aws.amazon.com/STS/latest/APIReference/API_Credentials.html) is an Amazon Web Services STS token that grants them access to the S3 data. By default, S3 Access Grants searches for a matching grant in the instance of the Amazon Web Services account ID in the request. To also search instances shared with the caller through Amazon Web Services Resource Access Manager (RAM), set the `InstanceScope` parameter to `ALL`.<br>S3 Access Grants considers every identity in a request when it matches grants. It matches grants for the IAM role used for the session, the directory user, and the user's groups. For users who sign in through IAM federation, it also matches grants for the user's attributes. A user's grants can use the user's name or IAM Identity Center ID, and S3 Access Grants matches both. A group's grants can use the group's display name or ID, and S3 Access Grants matches both. Group grants and grants that use an IAM Identity Center ID match federated users only when your IAM identity provider is configured for [group-based access](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_group_access.html).<br>If more than one grant matches, S3 Access Grants returns credentials for the grant whose location most closely matches the requested target. If two grants match the target equally closely, a user grant takes priority over a group grant. A group grant takes priority over an attribute grant, and an attribute grant over an IAM grant.<br>In some cases, S3 Access Grants looks up the user in IAM Identity Center. This happens when your IAM identity provider is configured for group-based access, or when your IAM Identity Center instance uses the simplified experience. If S3 Access Grants can't find the user, it denies the request. No grant applies, including grants for the IAM role. Each user needs an IAM Identity Center username that matches their subject.<br>Permissions<br>You must have the `s3:GetDataAccess` permission to use this operation.<br>Additional Permissions<br>The IAM role that S3 Access Grants assumes must have the following permissions specified in the trust policy when registering the location: `sts:AssumeRole`, for directory users or groups `sts:SetContext`, and for IAM users or roles `sts:SetSourceIdentity`.
- HTTP: `GET /v20180820/accessgrantsinstance/dataaccess` (success 200)
- CLI: `aws s3control get-data-access`
- boto3: `get_data_access` (client `s3control`)
- IAM actions: `s3:GetDataAccess`
- Also named in the description (not mapped to this operation by the Service Authorization Reference): `sts:AssumeRole`, `sts:SetContext`, `sts:SetSourceIdentity`

Request (`GetDataAccessRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |
| `Target` | string | query `target` | yes | length 1..2000; pattern `^.+$` | The S3 URI path of the data to which you are requesting temporary access credentials. If the requesting account has an access grant for this data, S3 Access Grants vends temporary access credentials in the response. |
| `Permission` | [Permission](shapes-1.md#permission) | query `permission` | yes |  | The type of permission granted to your S3 data, which can be set to one of the following values:<br>- `READ` – Grant read-only access to the S3 data.<br>- `WRITE` – Grant write-only access to the S3 data.<br>- `READWRITE` – Grant both read and write access to the S3 data. |
| `DurationSeconds` | integer | query `durationSeconds` | no | range 900..43200 | The session duration, in seconds, of the temporary access credential that S3 Access Grants vends to the grantee or client application. The default value is 1 hour, but the grantee can specify a range from 900 seconds (15 minutes) up to 43200 seconds (12 hours). If the grantee requests a value higher than this maximum, the operation fails. |
| `Privilege` | [Privilege](shapes-1.md#privilege) | query `privilege` | no |  | The scope of the temporary access credential that S3 Access Grants vends to the grantee or client application.<br>- `Default` – The scope of the returned temporary access token is the scope of the grant that is closest to the target scope.<br>- `Minimal` – The scope of the returned temporary access token is the same as the requested target scope as long as the requested scope is the same as or a subset of the grant scope. |
| `TargetType` | [S3PrefixType](shapes-2.md#s3prefixtype) | query `targetType` | no |  | The type of `Target`. The only possible value is `Object`. Pass this value if the target data that you would like to access is a path to an object. Do not pass this value if the target data is a bucket or a bucket and a prefix. |
| `AuditContext` | string | query `auditContext` | no | length 1..2048; pattern `^[\u0020-\uD7FF\uE000-\uFFFD\uD800\uDC00-\uDBFF\uDFFF\t]*$` | The context to identify the job or query associated with the credential request. This information will be displayed in CloudTrail log in your account. |
| `InstanceScope` | [InstanceScope](shapes-1.md#instancescope) | query `instanceScope` | no |  | The scope of S3 Access Grants instances to search for a grant matching the requested S3 URI path.<br>- `SELF` – Searches only the instance of the Amazon Web Services account ID in the request.<br>- `ALL` – Searches the instance of the Amazon Web Services account ID in the request and all instances shared with the caller's account through Amazon Web Services Resource Access Manager (RAM). |

Response (`GetDataAccessResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Credentials` | [Credentials](shapes-1.md#credentials) | body | sensitive | The temporary credential token that S3 Access Grants vends. |
| `MatchedGrantTarget` | string | body | length 1..2000; pattern `^.+$` | The S3 URI path of the data to which you are being granted temporary access credentials. |
| `Grantee` | [Grantee](shapes-1.md#grantee) | body |  | The user, group, role, or attribute that you granted access to the S3 location scope. For directory identities, this API also returns the grants of the IAM role used for the identity-aware request. For more information on identity-aware sessions, see [Granting permissions to use identity-aware console sessions](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_credentials_temp_control-access_sts-setcontext.html). |
| `MatchedInstanceArn` | string | body | length 1..2048; pattern `^arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:access\-grants\/[a-zA-Z0-9\-]+$` | The Amazon Resource Name (ARN) of the S3 Access Grants instance containing the grant that matched the requested S3 URI path. |

### `GetJobTagging`

- Returns the tags on an S3 Batch Operations job.<br>Permissions<br>To use the `GetJobTagging` operation, you must have permission to perform the `s3:GetJobTagging` action. For more information, see [Controlling access and labeling jobs using tags](https://docs.aws.amazon.com/AmazonS3/latest/dev/batch-ops-managing-jobs.html#batch-ops-job-tags) in the Amazon S3 User Guide.<br>Related actions include:<br>- [CreateJob](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateJob.html)<br>- [PutJobTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutJobTagging.html)<br>- [DeleteJobTagging](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteJobTagging.html)
- HTTP: `GET /v20180820/jobs/{JobId}/tagging` (success 200)
- CLI: `aws s3control get-job-tagging`
- boto3: `get_job_tagging` (client `s3control`)
- IAM actions: `s3:GetJobTagging`

Request (`GetJobTaggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID associated with the S3 Batch Operations job. |
| `JobId` | string | uri | yes | length 5..36; pattern `^[a-zA-Z0-9\-\_]+$` | The ID for the S3 Batch Operations job whose tags you want to retrieve. |

Response (`GetJobTaggingResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[S3Tag](shapes-2.md#s3tag)> | body |  | The set of tags associated with the S3 Batch Operations job. |

Errors: [`InternalServiceException`](shapes-1.md#internalserviceexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-2.md#toomanyrequestsexception)

### `GetMultiRegionAccessPoint`

- Note:<br>This operation is not supported by directory buckets.<br>Returns configuration information about the specified Multi-Region Access Point.<br>This action will always be routed to the US West (Oregon) Region. For more information about the restrictions around working with Multi-Region Access Points, see [Multi-Region Access Point restrictions and limitations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointRestrictions.html) in the Amazon S3 User Guide.<br>The following actions are related to `GetMultiRegionAccessPoint`:<br>- [CreateMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateMultiRegionAccessPoint.html)<br>- [DeleteMultiRegionAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteMultiRegionAccessPoint.html)<br>- [DescribeMultiRegionAccessPointOperation](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DescribeMultiRegionAccessPointOperation.html)<br>- [ListMultiRegionAccessPoints](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListMultiRegionAccessPoints.html)
- HTTP: `GET /v20180820/mrap/instances/{Name+}` (success 200)
- CLI: `aws s3control get-multi-region-access-point`
- boto3: `get_multi_region_access_point` (client `s3control`)
- IAM actions: `s3:GetMultiRegionAccessPoint`

Request (`GetMultiRegionAccessPointRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for the owner of the Multi-Region Access Point. |
| `Name` | string | uri | yes | length 0..50; pattern `^[a-z0-9][-a-z0-9]{1,48}[a-z0-9]$` | The name of the Multi-Region Access Point whose configuration information you want to receive. The name of the Multi-Region Access Point is different from the alias. For more information about the distinction between the name and the alias of an Multi-Region Access Point, see [Rules for naming Amazon S3 Multi-Region Access Points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CreatingMultiRegionAccessPoints.html#multi-region-access-point-naming) in the Amazon S3 User Guide. |

Response (`GetMultiRegionAccessPointResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessPoint` | [MultiRegionAccessPointReport](shapes-1.md#multiregionaccesspointreport) | body |  | A container element containing the details of the requested Multi-Region Access Point. |

### `GetMultiRegionAccessPointPolicy`

- Note:<br>This operation is not supported by directory buckets.<br>Returns the access control policy of the specified Multi-Region Access Point.<br>This action will always be routed to the US West (Oregon) Region. For more information about the restrictions around working with Multi-Region Access Points, see [Multi-Region Access Point restrictions and limitations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointRestrictions.html) in the Amazon S3 User Guide.<br>The following actions are related to `GetMultiRegionAccessPointPolicy`:<br>- [GetMultiRegionAccessPointPolicyStatus](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetMultiRegionAccessPointPolicyStatus.html)<br>- [PutMultiRegionAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutMultiRegionAccessPointPolicy.html)
- HTTP: `GET /v20180820/mrap/instances/{Name+}/policy` (success 200)
- CLI: `aws s3control get-multi-region-access-point-policy`
- boto3: `get_multi_region_access_point_policy` (client `s3control`)
- IAM actions: `s3:GetMultiRegionAccessPointPolicy`

Request (`GetMultiRegionAccessPointPolicyRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for the owner of the Multi-Region Access Point. |
| `Name` | string | uri | yes | length 0..50; pattern `^[a-z0-9][-a-z0-9]{1,48}[a-z0-9]$` | Specifies the Multi-Region Access Point. The name of the Multi-Region Access Point is different from the alias. For more information about the distinction between the name and the alias of an Multi-Region Access Point, see [Rules for naming Amazon S3 Multi-Region Access Points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CreatingMultiRegionAccessPoints.html#multi-region-access-point-naming) in the Amazon S3 User Guide. |

Response (`GetMultiRegionAccessPointPolicyResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Policy` | [MultiRegionAccessPointPolicyDocument](shapes-1.md#multiregionaccesspointpolicydocument) | body |  | The policy associated with the specified Multi-Region Access Point. |

### `GetMultiRegionAccessPointPolicyStatus`

- Note:<br>This operation is not supported by directory buckets.<br>Indicates whether the specified Multi-Region Access Point has an access control policy that allows public access.<br>This action will always be routed to the US West (Oregon) Region. For more information about the restrictions around working with Multi-Region Access Points, see [Multi-Region Access Point restrictions and limitations](https://docs.aws.amazon.com/AmazonS3/latest/userguide/MultiRegionAccessPointRestrictions.html) in the Amazon S3 User Guide.<br>The following actions are related to `GetMultiRegionAccessPointPolicyStatus`:<br>- [GetMultiRegionAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetMultiRegionAccessPointPolicy.html)<br>- [PutMultiRegionAccessPointPolicy](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutMultiRegionAccessPointPolicy.html)
- HTTP: `GET /v20180820/mrap/instances/{Name+}/policystatus` (success 200)
- CLI: `aws s3control get-multi-region-access-point-policy-status`
- boto3: `get_multi_region_access_point_policy_status` (client `s3control`)
- IAM actions: `s3:GetMultiRegionAccessPointPolicyStatus`

Request (`GetMultiRegionAccessPointPolicyStatusRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for the owner of the Multi-Region Access Point. |
| `Name` | string | uri | yes | length 0..50; pattern `^[a-z0-9][-a-z0-9]{1,48}[a-z0-9]$` | Specifies the Multi-Region Access Point. The name of the Multi-Region Access Point is different from the alias. For more information about the distinction between the name and the alias of an Multi-Region Access Point, see [Rules for naming Amazon S3 Multi-Region Access Points](https://docs.aws.amazon.com/AmazonS3/latest/userguide/CreatingMultiRegionAccessPoints.html#multi-region-access-point-naming) in the Amazon S3 User Guide. |

Response (`GetMultiRegionAccessPointPolicyStatusResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Established` | [PolicyStatus](shapes-1.md#policystatus) | body |  |  |

### `GetMultiRegionAccessPointRoutes`

- Note:<br>This operation is not supported by directory buckets.<br>Returns the routing configuration for a Multi-Region Access Point, indicating which Regions are active or passive.<br>To obtain routing control changes and failover requests, use the Amazon S3 failover control infrastructure endpoints in these five Amazon Web Services Regions:<br>- `us-east-1`<br>- `us-west-2`<br>- `ap-southeast-2`<br>- `ap-northeast-1`<br>- `eu-west-1`
- HTTP: `GET /v20180820/mrap/instances/{Mrap+}/routes` (success 200)
- CLI: `aws s3control get-multi-region-access-point-routes`
- boto3: `get_multi_region_access_point_routes` (client `s3control`)
- IAM actions: `s3:GetMultiRegionAccessPointRoutes`

Request (`GetMultiRegionAccessPointRoutesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for the owner of the Multi-Region Access Point. |
| `Mrap` | string | uri | yes | length 0..200; pattern `^[a-zA-Z0-9\:.-]{3,200}$` | The Multi-Region Access Point ARN. |

Response (`GetMultiRegionAccessPointRoutesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Mrap` | string | body | length 0..200; pattern `^[a-zA-Z0-9\:.-]{3,200}$` | The Multi-Region Access Point ARN. |
| `Routes` | list<[MultiRegionAccessPointRoute](shapes-1.md#multiregionaccesspointroute)> | body |  | The different routes that make up the route configuration. Active routes return a value of `100`, and passive routes return a value of `0`. |

### `GetPublicAccessBlock`

- Note:<br>This operation is not supported by directory buckets.<br>Retrieves the `PublicAccessBlock` configuration for an Amazon Web Services account. This operation returns the effective account-level configuration, which may inherit from organization-level policies. For more information, see [Using Amazon S3 block public access](https://docs.aws.amazon.com/AmazonS3/latest/dev/access-control-block-public-access.html).<br>Related actions include:<br>- [DeletePublicAccessBlock](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeletePublicAccessBlock.html)<br>- [PutPublicAccessBlock](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_PutPublicAccessBlock.html)
- HTTP: `GET /v20180820/configuration/publicAccessBlock` (success 200)
- CLI: `aws s3control get-public-access-block`
- boto3: `get_public_access_block` (client `s3control`)
- IAM actions: `s3:GetAccountPublicAccessBlock`

Request (`GetPublicAccessBlockRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID for the Amazon Web Services account whose `PublicAccessBlock` configuration you want to retrieve. |

Response (`GetPublicAccessBlockOutput`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `PublicAccessBlockConfiguration` | [PublicAccessBlockConfiguration](shapes-1.md#publicaccessblockconfiguration) | payload |  | The `PublicAccessBlock` configuration currently in effect for this Amazon Web Services account. |

Errors: [`NoSuchPublicAccessBlockConfiguration`](shapes-1.md#nosuchpublicaccessblockconfiguration)

### `GetStorageLensConfiguration`

- Note:<br>This operation is not supported by directory buckets.<br>Gets the Amazon S3 Storage Lens configuration. For more information, see [Assessing your storage activity and usage with Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage_lens.html) in the Amazon S3 User Guide. For a complete list of S3 Storage Lens metrics, see [S3 Storage Lens metrics glossary](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_metrics_glossary.html) in the Amazon S3 User Guide.<br>Note:<br>To use this action, you must have permission to perform the `s3:GetStorageLensConfiguration` action. For more information, see [Setting permissions to use Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage_lens_iam_permissions.html) in the Amazon S3 User Guide.
- HTTP: `GET /v20180820/storagelens/{ConfigId}` (success 200)
- CLI: `aws s3control get-storage-lens-configuration`
- boto3: `get_storage_lens_configuration` (client `s3control`)
- IAM actions: `s3:GetStorageLensConfiguration`

Request (`GetStorageLensConfigurationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-\_]+$` | The ID of the Amazon S3 Storage Lens configuration. |
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID of the requester. |

Response (`GetStorageLensConfigurationResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StorageLensConfiguration` | [StorageLensConfiguration](shapes-2.md#storagelensconfiguration) | payload |  | The S3 Storage Lens configuration requested. |

### `GetStorageLensConfigurationTagging`

- Note:<br>This operation is not supported by directory buckets.<br>Gets the tags of Amazon S3 Storage Lens configuration. For more information about S3 Storage Lens, see [Assessing your storage activity and usage with Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage_lens.html) in the Amazon S3 User Guide.<br>Note:<br>To use this action, you must have permission to perform the `s3:GetStorageLensConfigurationTagging` action. For more information, see [Setting permissions to use Amazon S3 Storage Lens](https://docs.aws.amazon.com/AmazonS3/latest/dev/storage_lens_iam_permissions.html) in the Amazon S3 User Guide.
- HTTP: `GET /v20180820/storagelens/{ConfigId}/tagging` (success 200)
- CLI: `aws s3control get-storage-lens-configuration-tagging`
- boto3: `get_storage_lens_configuration_tagging` (client `s3control`)
- IAM actions: `s3:GetStorageLensConfigurationTagging`

Request (`GetStorageLensConfigurationTaggingRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `ConfigId` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-\_]+$` | The ID of the Amazon S3 Storage Lens configuration. |
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The account ID of the requester. |

Response (`GetStorageLensConfigurationTaggingResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `Tags` | list<[StorageLensTag](shapes-2.md#storagelenstag)> | body |  | The tags of S3 Storage Lens configuration requested. |

### `GetStorageLensGroup`

- Retrieves the Storage Lens group configuration details.<br>To use this operation, you must have the permission to perform the `s3:GetStorageLensGroup` action. For more information about the required Storage Lens Groups permissions, see [Setting account permissions to use S3 Storage Lens groups](https://docs.aws.amazon.com/AmazonS3/latest/userguide/storage_lens_iam_permissions.html#storage_lens_groups_permissions).<br>For information about Storage Lens groups errors, see [List of Amazon S3 Storage Lens error codes](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#S3LensErrorCodeList).
- HTTP: `GET /v20180820/storagelensgroup/{Name}` (success 200)
- CLI: `aws s3control get-storage-lens-group`
- boto3: `get_storage_lens_group` (client `s3control`)
- IAM actions: `s3:GetStorageLensGroup`

Request (`GetStorageLensGroupRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `Name` | string | uri | yes | length 1..64; pattern `^[a-zA-Z0-9\-\_]+$` | The name of the Storage Lens group that you're trying to retrieve the configuration details for. |
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID associated with the Storage Lens group that you're trying to retrieve the details for. |

Response (`GetStorageLensGroupResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `StorageLensGroup` | [StorageLensGroup](shapes-2.md#storagelensgroup) | payload |  | The name of the Storage Lens group that you're trying to retrieve the configuration details for. |

### `ListAccessGrants`

- Returns the list of access grants in your S3 Access Grants instance.<br>Permissions<br>You must have the `s3:ListAccessGrants` permission to use this operation.
- HTTP: `GET /v20180820/accessgrantsinstance/grants` (success 200)
- CLI: `aws s3control list-access-grants`
- boto3: `list_access_grants` (client `s3control`)
- IAM actions: `s3:ListAccessGrants`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAccessGrantsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |
| `NextToken` | string | query `nextToken` | no |  | A pagination token to request the next page of results. Pass this value into a subsequent `List Access Grants` request in order to retrieve the next page of results. |
| `MaxResults` | integer | query `maxResults` | no | range 0..1000; model default `0` | The maximum number of access grants that you would like returned in the `List Access Grants` response. If the results include the pagination token `NextToken`, make another call using the `NextToken` to determine if there are more results. |
| `GranteeType` | [GranteeType](shapes-1.md#granteetype) | query `granteetype` | no |  | The type of the grantee to which access has been granted. It can be one of the following values:<br>- `IAM` - An IAM user or role.<br>- `DIRECTORY_USER` - A user from your corporate directory. The user can sign in through IAM Identity Center or through IAM federation with your external identity provider.<br>- `DIRECTORY_GROUP` - A group from your corporate directory. Group grants match users who sign in through IAM Identity Center. They also match users who sign in through IAM federation when the IAM identity provider is configured for [group-based access](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_tip_federation_configure_group_access.html).<br>- `ATTRIBUTE` - A runtime claim that you map on your IAM identity provider, such as a department. The grant matches every user who signs in through IAM federation with this runtime claim and value. |
| `GranteeIdentifier` | string | query `granteeidentifier` | no |  | The unique identifier of the `Grantee`. The format depends on the grantee type:<br>- `IAM` - The IAM Amazon Resource Name (ARN) of the user or role.<br>- `DIRECTORY_USER` - The user's name, or the ID that IAM Identity Center uses for the user, for example, `a1b2c3d4-5678-90ab-cdef-EXAMPLE11111`. For IAM federation, the name is the subject that IAM sets from your identity provider token, for example, the user ID `00u1a2b3c4EXAMPLE`. For IAM Identity Center, the name is the user's username.<br>- `DIRECTORY_GROUP` - The group's display name in IAM Identity Center, for example, `finance-analysts`, or the group's IAM Identity Center ID.<br>- `ATTRIBUTE` - One runtime claim and its value, in the form `aws:TransactionContext/IdentityProvider/key=value`, for example, `aws:TransactionContext/IdentityProvider/department=Finance`. Each attribute grant contains one key and one value.<br>S3 Access Grants stores the identifier exactly as you enter it. It compares identifiers exactly, and the comparison is case sensitive. S3 Access Grants doesn't check that the user, group, or attribute exists when you create the grant.<br>User names can be up to 128 characters long. They can contain letters, numbers, spaces, and the characters `_ . : / = + - @`. Group names can be up to 128 characters long. They can contain any character that IAM Identity Center allows in a group display name, such as `R&D` or `Finance (EU)`. Attribute keys and values can each be up to 128 characters long. Both can contain letters, numbers, and the characters `_ . : / + - @`. Values can also contain spaces and `=`. As a best practice, use an immutable user ID from your identity provider instead of an email address.<br>The filter matches the identifier stored in the grant. A grant for a user's name and a grant for the same user's IAM Identity Center user ID are separate grants. |
| `Permission` | [Permission](shapes-1.md#permission) | query `permission` | no |  | The type of permission granted to your S3 data, which can be set to one of the following values:<br>- `READ` – Grant read-only access to the S3 data.<br>- `WRITE` – Grant write-only access to the S3 data.<br>- `READWRITE` – Grant both read and write access to the S3 data. |
| `GrantScope` | string | query `grantscope` | no | length 1..2000; pattern `^.+$` | The S3 path of the data to which you are granting access. It is the result of appending the `Subprefix` to the location scope. |
| `ApplicationArn` | string | query `application_arn` | no | length 10..1224; pattern `^arn:[^:]+:sso::\d{12}:application/.*$` | The Amazon Resource Name (ARN) of an Amazon Web Services IAM Identity Center application associated with your Identity Center instance. If the grant includes an application ARN, the grantee can only access the S3 data through this application.<br>Grants with an application ARN match only users who sign in through an IAM Identity Center instance that uses the legacy experience, not the simplified experience for trusted identity propagation. |

Response (`ListAccessGrantsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | A pagination token to request the next page of results. Pass this value into a subsequent `List Access Grants` request in order to retrieve the next page of results. |
| `AccessGrantsList` | list<[ListAccessGrantEntry](shapes-1.md#listaccessgrantentry)> | body |  | A container for a list of grants in an S3 Access Grants instance. |

### `ListAccessGrantsInstances`

- Returns a list of S3 Access Grants instances. An S3 Access Grants instance serves as a logical grouping for your individual access grants. You can only have one S3 Access Grants instance per Region per account.<br>Permissions<br>You must have the `s3:ListAccessGrantsInstances` permission to use this operation.
- HTTP: `GET /v20180820/accessgrantsinstances` (success 200)
- CLI: `aws s3control list-access-grants-instances`
- boto3: `list_access_grants_instances` (client `s3control`)
- IAM actions: `s3:ListAccessGrantsInstances`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAccessGrantsInstancesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |
| `NextToken` | string | query `nextToken` | no |  | A pagination token to request the next page of results. Pass this value into a subsequent `List Access Grants Instances` request in order to retrieve the next page of results. |
| `MaxResults` | integer | query `maxResults` | no | range 0..1000; model default `0` | The maximum number of access grants that you would like returned in the `List Access Grants` response. If the results include the pagination token `NextToken`, make another call using the `NextToken` to determine if there are more results. |

Response (`ListAccessGrantsInstancesResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | A pagination token to request the next page of results. Pass this value into a subsequent `List Access Grants Instances` request in order to retrieve the next page of results. |
| `AccessGrantsInstancesList` | list<[ListAccessGrantsInstanceEntry](shapes-1.md#listaccessgrantsinstanceentry)> | body |  | A container for a list of S3 Access Grants instances. |

### `ListAccessGrantsLocations`

- Returns a list of the locations registered in your S3 Access Grants instance.<br>Permissions<br>You must have the `s3:ListAccessGrantsLocations` permission to use this operation.
- HTTP: `GET /v20180820/accessgrantsinstance/locations` (success 200)
- CLI: `aws s3control list-access-grants-locations`
- boto3: `list_access_grants_locations` (client `s3control`)
- IAM actions: `s3:ListAccessGrantsLocations`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAccessGrantsLocationsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID of the S3 Access Grants instance. |
| `NextToken` | string | query `nextToken` | no |  | A pagination token to request the next page of results. Pass this value into a subsequent `List Access Grants Locations` request in order to retrieve the next page of results. |
| `MaxResults` | integer | query `maxResults` | no | range 0..1000; model default `0` | The maximum number of access grants that you would like returned in the `List Access Grants` response. If the results include the pagination token `NextToken`, make another call using the `NextToken` to determine if there are more results. |
| `LocationScope` | string | query `locationscope` | no | length 1..2000; pattern `^.+$` | The S3 path to the location that you are registering. The location scope can be the default S3 location `s3://`, the S3 path to a bucket `s3://<bucket>`, or the S3 path to a bucket and prefix `s3://<bucket>/<prefix>`. A prefix in S3 is a string of characters at the beginning of an object key name used to organize the objects that you store in your S3 buckets. For example, object key names that start with the `engineering/` prefix or object key names that start with the `marketing/campaigns/` prefix. |

Response (`ListAccessGrantsLocationsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | body |  | A pagination token to request the next page of results. Pass this value into a subsequent `List Access Grants Locations` request in order to retrieve the next page of results. |
| `AccessGrantsLocationsList` | list<[ListAccessGrantsLocationsEntry](shapes-1.md#listaccessgrantslocationsentry)> | body |  | A container for a list of registered locations in an S3 Access Grants instance. |

### `ListAccessPoints`

- Note:<br>This operation is not supported by directory buckets.<br>Returns a list of the access points. You can retrieve up to 1,000 access points per call. If the call returns more than 1,000 access points (or the number specified in `maxResults`, whichever is less), the response will include a continuation token that you can use to list the additional access points.<br>Returns only access points attached to S3 buckets by default. To return all access points specify `DataSourceType` as `ALL`.<br>All Amazon S3 on Outposts REST API requests for this action require an additional parameter of `x-amz-outpost-id` to be passed with the request. In addition, you must use an S3 on Outposts endpoint hostname prefix instead of `s3-control`. For an example of the request syntax for Amazon S3 on Outposts that uses the S3 on Outposts endpoint hostname prefix and the `x-amz-outpost-id` derived by using the access point ARN, see the [Examples](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPoint.html#API_control_GetAccessPoint_Examples) section.<br>The following actions are related to `ListAccessPoints`:<br>- [CreateAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateAccessPoint.html)<br>- [DeleteAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPoint.html)<br>- [GetAccessPoint](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPoint.html)
- HTTP: `GET /v20180820/accesspoint` (success 200)
- CLI: `aws s3control list-access-points`
- boto3: `list_access_points` (client `s3control`)
- IAM actions: `s3:ListAccessPoints`, `s3-outposts:ListAccessPoints`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `MaxResults`

Request (`ListAccessPointsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID for the account that owns the specified access points. |
| `Bucket` | string | query `bucket` | no | length 3..255 | The name of the bucket whose associated access points you want to list.<br>For using this parameter with Amazon S3 on Outposts with the REST API, you must specify the name and the x-amz-outpost-id as well.<br>For using this parameter with S3 on Outposts with the Amazon Web Services SDK and CLI, you must specify the ARN of the bucket accessed in the format `arn:aws:s3-outposts:<Region>:<account-id>:outpost/<outpost-id>/bucket/<my-bucket-name>`. For example, to access the bucket `reports` through Outpost `my-outpost` owned by account `123456789012` in Region `us-west-2`, use the URL encoding of `arn:aws:s3-outposts:us-west-2:123456789012:outpost/my-outpost/bucket/reports`. The value must be URL encoded. |
| `NextToken` | string | query `nextToken` | no | length 1..1024 | A continuation token. If a previous call to `ListAccessPoints` returned a continuation token in the `NextToken` field, then providing that value here causes Amazon S3 to retrieve the next page of results. |
| `MaxResults` | integer | query `maxResults` | no | range 0..1000; model default `0` | The maximum number of access points that you want to include in the list. If the specified bucket has more than this number of access points, then the response will include a continuation token in the `NextToken` field that you can use to retrieve the next page of access points. |
| `DataSourceId` | string | query `dataSourceId` | no | length 0..191 | The unique identifier for the data source of the access point. |
| `DataSourceType` | string | query `dataSourceType` | no |  | The type of the data source that the access point is attached to. Returns only access points attached to S3 buckets by default. To return all access points specify `DataSourceType` as `ALL`. |

Response (`ListAccessPointsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessPointList` | list<[AccessPoint](shapes-1.md#accesspoint)> | body |  | Contains identification and configuration information for one or more access points associated with the specified bucket. |
| `NextToken` | string | body | length 1..1024 | If the specified bucket has more access points than can be returned in one call to this API, this field contains a continuation token that you can provide in subsequent calls to this API to retrieve additional access points. |

### `ListAccessPointsForDirectoryBuckets`

- Returns a list of the access points that are owned by the Amazon Web Services account and that are associated with the specified directory bucket.<br>To list access points for general purpose buckets, see [ListAccesspoints](https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessPoints.html).<br>To use this operation, you must have the permission to perform the `s3express:ListAccessPointsForDirectoryBuckets` action.<br>For information about REST API errors, see [REST error responses](https://docs.aws.amazon.com/AmazonS3/latest/API/ErrorResponses.html#RESTErrorResponses).
- HTTP: `GET /v20180820/accesspointfordirectory` (success 200)
- CLI: `aws s3control list-access-points-for-directory-buckets`
- boto3: `list_access_points_for_directory_buckets` (client `s3control`)
- IAM actions: `s3express:ListAccessPointsForDirectoryBuckets`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `AccessPointList`, pageSize `MaxResults`

Request (`ListAccessPointsForDirectoryBucketsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `AccountId` | string | header `x-amz-account-id` | yes | length 0..64; pattern `^\d{12}$` | The Amazon Web Services account ID that owns the access points. |
| `DirectoryBucket` | string | query `directoryBucket` | no | length 3..255 | The name of the directory bucket associated with the access points you want to list. |
| `NextToken` | string | query `nextToken` | no | length 1..1024 | If `NextToken` is returned, there are more access points available than requested in the `maxResults` value. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. |
| `MaxResults` | integer | query `maxResults` | no | range 0..1000; model default `0` | The maximum number of access points that you would like returned in the `ListAccessPointsForDirectoryBuckets` response. If the directory bucket is associated with more than this number of access points, the results include the pagination token `NextToken`. Make another call using the `NextToken` to retrieve more results. |

Response (`ListAccessPointsForDirectoryBucketsResult`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `AccessPointList` | list<[AccessPoint](shapes-1.md#accesspoint)> | body |  | Contains identification and configuration information for one or more access points associated with the directory bucket. |
| `NextToken` | string | body | length 1..1024 | If `NextToken` is returned, there are more access points available than requested in the `maxResults` value. The value of `NextToken` is a unique pagination token for each page. Make the call again using the returned token to retrieve the next page. Keep all other arguments unchanged. Each pagination token expires after 24 hours. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/s3-control/service/2018-08-20/s3-control-2018-08-20.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: output members of the operation `CreateAccessGrantsInstance`: `IdentityCenterArn` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "IdentityCenterArn has been deprecated. Use IdentityCenterInstanceArn or IdentityCenterApplicationArn.").
- Deprecated: output members of the operation `GetAccessGrantsInstance`: `IdentityCenterArn` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "IdentityCenterArn has been deprecated. Use IdentityCenterInstanceArn or IdentityCenterApplicationArn.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3outposts.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_s3express.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below). "Also named in the description" lists permissions that the operation's own description names but the reference does not map to it.
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out. `CreateBucket`: the entry lists `s3:CreateBucket`, `s3:PutBucketAcl`, `s3:PutBucketObjectLockConfiguration`, `s3:PutBucketOwnershipControls`, `s3:PutBucketVersioning`; the actions table links `s3:CreateBucket` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_CreateBucket.html; `s3:PutBucketAcl` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketAcl.html; `s3:PutBucketObjectLockConfiguration` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutObjectLockConfiguration.html; `s3:PutBucketOwnershipControls` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketOwnershipControls.html; `s3:PutBucketVersioning` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketVersioning.html, so those actions are not shown; added: `s3-outposts:CreateBucket`, which the actions table links to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateBucket.html | `DeleteBucket`: the entry lists `s3:DeleteBucket`; the actions table links `s3:DeleteBucket` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucket.html, so that action is not shown; added: `s3-outposts:DeleteBucket`, which the actions table links to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucket.html | `DeleteBucketPolicy`: the entry lists `s3:DeleteBucketPolicy`; the actions table links `s3:DeleteBucketPolicy` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_DeleteBucketPolicy.html, so that action is not shown; added: `s3-outposts:DeleteBucketPolicy`, which the actions table links to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteBucketPolicy.html | `DeleteBucketReplication`: the entry lists `s3:PutReplicationConfiguration`; the actions table links `s3:PutReplicationConfiguration` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketReplication.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation | `DeleteBucketTagging`: the entry lists `s3:PutBucketTagging`; the actions table links `s3:PutBucketTagging` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutBucketTagging.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation | `DeletePublicAccessBlock`: the entry lists `s3:PutBucketPublicAccessBlock`; the actions table links `s3:PutBucketPublicAccessBlock` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_PutPublicAccessBlock.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation | `GetBucketLifecycleConfiguration`: the entry lists `s3:GetLifecycleConfiguration`, `s3express:GetLifecycleConfiguration`; the actions table links `s3:GetLifecycleConfiguration` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLifecycleConfiguration.html; `s3express:GetLifecycleConfiguration` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketLifecycleConfiguration.html, so those actions are not shown; added: `s3-outposts:GetLifecycleConfiguration`, which the actions table links to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketLifecycleConfiguration.html | `GetBucketPolicy`: the entry lists `s3:GetBucketPolicy`; the actions table links `s3:GetBucketPolicy` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketPolicy.html, so that action is not shown; added: `s3-outposts:GetBucketPolicy`, which the actions table links to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketPolicy.html | `GetBucketReplication`: the entry lists `s3:GetReplicationConfiguration`; the actions table links `s3:GetReplicationConfiguration` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketReplication.html, so that action is not shown; added: `s3-outposts:GetReplicationConfiguration`, which the actions table links to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketReplication.html | `GetBucketTagging`: the entry lists `s3:GetBucketTagging`; the actions table links `s3:GetBucketTagging` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketTagging.html, so that action is not shown; added: `s3-outposts:GetBucketTagging`, which the actions table links to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucketTagging.html | `GetBucketVersioning`: the entry lists `s3:GetBucketVersioning`; the actions table links `s3:GetBucketVersioning` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetBucketVersioning.html, so that action is not shown; shown as "not listed" because no other action is documented for this operation | `GetPublicAccessBlock`: the entry lists `s3:GetBucketPublicAccessBlock`; the actions table links `s3:GetBucketPublicAccessBlock` to https://docs.aws.amazon.com/AmazonS3/latest/API/API_GetPublicAccessBlock.html, so that action is not shown; added: `s3:GetAccountPublicAccessBlock`, which the actions table links to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetPublicAccessBlock.html.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `CreateAccessPoint`: `s3express:CreateAccessPoint` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateAccessPoint.html); `s3-outposts:CreateAccessPoint` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateAccessPoint.html) | `DeleteAccessPoint`: `s3express:DeleteAccessPoint` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPoint.html); `s3-outposts:DeleteAccessPoint` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPoint.html) | `DeleteAccessPointPolicy`: `s3express:DeleteAccessPointPolicy` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPointPolicy.html); `s3-outposts:DeleteAccessPointPolicy` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPointPolicy.html) | `DeleteAccessPointScope`: `s3express:DeleteAccessPointScope` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_DeleteAccessPointScope.html) | `GetAccessPoint`: `s3express:GetAccessPoint` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPoint.html); `s3-outposts:GetAccessPoint` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPoint.html) | `GetAccessPointPolicy`: `s3express:GetAccessPointPolicy` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPointPolicy.html); `s3-outposts:GetAccessPointPolicy` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPointPolicy.html) | `GetAccessPointScope`: `s3express:GetAccessPointScope` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessPointScope.html) | `GetBucket`: `s3-outposts:GetBucket` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetBucket.html) | `ListAccessPoints`: `s3-outposts:ListAccessPoints` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessPoints.html) | `ListAccessPointsForDirectoryBuckets`: `s3express:ListAccessPointsForDirectoryBuckets` (linked to https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_ListAccessPointsForDirectoryBuckets.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/s3control/2018-08-20/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `CreateAccessGrantsInstanceResult.AccessGrantsInstanceArn` says "The Amazon Resource Name (ARN) of the Amazon Web Services IAM Identity Center instance that you are associating with your S3 Access Grants instance."; that is the text of the sibling member `IdentityCenterInstanceArn`, while this member is the ARN of the S3 Access Grants instance: its pattern on the CreateAccessGrantsInstance page (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_CreateAccessGrantsInstance.html, retrieved 2026-12-02) is `arn:[a-z\-]+:s3:[a-z0-9\-]+:\d{12}:access\-grants\/[a-zA-Z0-9\-]+`, and that page repeats the model text. The Amazon S3 API Reference (GetAccessGrantsInstance, `AccessGrantsInstanceArn`) (https://docs.aws.amazon.com/AmazonS3/latest/API/API_control_GetAccessGrantsInstance.html, retrieved 2026-12-02) states "The Amazon Resource Name (ARN) of the S3 Access Grants instance.". The table shows the corrected text "The Amazon Resource Name (ARN) of the S3 Access Grants instance." instead of the model text.
- Source: https://docs.aws.amazon.com/cli/latest/reference/s3control/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
