---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudhsm/service/2014-05-30/cloudhsm-2014-05-30.json
---

# Amazon CloudHSM operations (cloudhsm)

## Signature / Usage

Operations of `cloudhsm` (sdkId `CloudHSM`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddTagsToResource`, built from the `awsJson1_1` protocol (`X-Amz-Target: <service>.<operation>`); no values or body.

```http
POST / HTTP/1.1
X-Amz-Target: CloudHsmFrontendService.AddTagsToResource
```

## Options / Props

### `AddTagsToResource`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Adds or overwrites one or more tags for the specified AWS CloudHSM resource.<br>Each tag consists of a key and a value. Tag keys must be unique to each resource.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.AddTagsToResource`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `add_tags_to_resource` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`AddTagsToResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | pattern `^[\w :+=./\\-]*$` | The Amazon Resource Name (ARN) of the AWS CloudHSM resource to tag. |
| `TagList` | list<[Tag](shapes-1.md#tag)> | yes |  | One or more tags. |

Response (`AddTagsToResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | string | pattern `^[\w :+=./\\-]*$` | The status of the operation. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateHapg`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Creates a high-availability partition group. A high-availability partition group is a group of partitions that spans multiple physical HSMs.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.CreateHapg`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `create_hapg` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CreateHapgRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Label` | string | yes | pattern `^[a-zA-Z0-9_.-]{1,64}$` | The label of the new high-availability partition group. |

Response (`CreateHapgResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HapgArn` | string | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:hapg-[0-9a-f]{8}$` | The ARN of the high-availability partition group. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateHsm`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Creates an uninitialized HSM instance.<br>There is an upfront fee charged for each HSM instance that you create with the `CreateHsm` operation. If you accidentally provision an HSM and want to request a refund, delete the instance using the DeleteHsm operation, go to the [AWS Support Center](https://console.aws.amazon.com/support/home), create a new case, and select Account and Billing Support.<br>Important:<br>It can take up to 20 minutes to create and provision an HSM. You can monitor the status of the HSM with the DescribeHsm operation. The HSM is ready to be initialized when the status changes to `RUNNING`.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.CreateHsm`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `create_hsm` (client `cloudhsm`)
- IAM actions: `cloudhsm:CreateHsm`, `ec2:AuthorizeSecurityGroupEgress`, `ec2:AuthorizeSecurityGroupIngress`, `ec2:CreateNetworkInterface`, `ec2:CreateSecurityGroup`, `ec2:DeleteNetworkInterface`, `ec2:DescribeNetworkInterfaces`, `ec2:DescribeSecurityGroups`, `ec2:DescribeSubnets`, `ec2:RevokeSecurityGroupEgress`

Request (`CreateHsmRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SubnetId` | string | yes | pattern `^subnet-[0-9a-f]{8}$` | The identifier of the subnet in your VPC in which to place the HSM. |
| `SshKey` | string | yes | pattern `^[a-zA-Z0-9+/= ._:\\@-]*$` | The SSH public key to install on the HSM. |
| `EniIp` | string | no | pattern `^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$` | The IP address to assign to the HSM's ENI.<br>If an IP address is not specified, an IP address will be randomly chosen from the CIDR range of the subnet. |
| `IamRoleArn` | string | yes | pattern `^arn:aws(-iso)?:iam::[0-9]{12}:role/[a-zA-Z0-9_\+=,\.\-@]{1,64}$` | The ARN of an IAM role to enable the AWS CloudHSM service to allocate an ENI on your behalf. |
| `ExternalId` | string | no | pattern `^[\w :+=./-]*$` | The external ID from `IamRoleArn`, if present. |
| `SubscriptionType` | [SubscriptionType](shapes-1.md#subscriptiontype) | yes |  |  |
| `ClientToken` | string | no | pattern `^[a-zA-Z0-9]{1,64}$` | A user-defined token to ensure idempotence. Subsequent calls to this operation with the same token will be ignored. |
| `SyslogIp` | string | no | pattern `^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$` | The IP address for the syslog monitoring server. The AWS CloudHSM service only supports one syslog monitoring server. |

Response (`CreateHsmResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HsmArn` | string | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:hsm-[0-9a-f]{8}$` | The ARN of the HSM. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `CreateLunaClient`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Creates an HSM client.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.CreateLunaClient`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `create_luna_client` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`CreateLunaClientRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Label` | string | no | pattern `^[a-zA-Z0-9_.-]{2,64}$` | The label for the client. |
| `Certificate` | string | yes | length 600..2400; pattern `^[\w :+=./\n-]*$` | The contents of a Base64-Encoded X.509 v3 certificate to be installed on the HSMs used by this client. |

Response (`CreateLunaClientResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientArn` | string | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:client-[0-9a-f]{8}$` | The ARN of the client. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DeleteHapg`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Deletes a high-availability partition group.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.DeleteHapg`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_hapg` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteHapgRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HapgArn` | string | yes | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:hapg-[0-9a-f]{8}$` | The ARN of the high-availability partition group to delete. |

Response (`DeleteHapgResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | string | pattern `^[\w :+=./\\-]*$` | The status of the action. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DeleteHsm`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Deletes an HSM. After completion, this operation cannot be undone and your key material cannot be recovered.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.DeleteHsm`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_hsm` (client `cloudhsm`)
- IAM actions: `cloudhsm:DeleteHsm`, `ec2:DeleteNetworkInterface`

Request (`DeleteHsmRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HsmArn` | string | yes | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:hsm-[0-9a-f]{8}$` | The ARN of the HSM to delete. |

Response (`DeleteHsmResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | string | pattern `^[\w :+=./\\-]*$` | The status of the operation. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DeleteLunaClient`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Deletes a client.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.DeleteLunaClient`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `delete_luna_client` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DeleteLunaClientRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientArn` | string | yes | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:client-[0-9a-f]{8}$` | The ARN of the client to delete. |

Response (`DeleteLunaClientResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | string | pattern `^[\w :+=./\\-]*$` | The status of the action. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeHapg`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Retrieves information about a high-availability partition group.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.DescribeHapg`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_hapg` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DescribeHapgRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HapgArn` | string | yes | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:hapg-[0-9a-f]{8}$` | The ARN of the high-availability partition group to describe. |

Response (`DescribeHapgResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HapgArn` | string | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:hapg-[0-9a-f]{8}$` | The ARN of the high-availability partition group. |
| `HapgSerial` | string | pattern `^[\w :+=./\\-]*$` | The serial number of the high-availability partition group. |
| `HsmsLastActionFailed` | list<string> |  |  |
| `HsmsPendingDeletion` | list<string> |  |  |
| `HsmsPendingRegistration` | list<string> |  |  |
| `Label` | string | pattern `^[a-zA-Z0-9_.-]{1,64}$` | The label for the high-availability partition group. |
| `LastModifiedTimestamp` | string | pattern `^\d*$` | The date and time the high-availability partition group was last modified. |
| `PartitionSerialList` | list<string> |  | The list of partition serial numbers that belong to the high-availability partition group. |
| `State` | [CloudHsmObjectState](shapes-1.md#cloudhsmobjectstate) |  | The state of the high-availability partition group. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeHsm`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Retrieves information about an HSM. You can identify the HSM by its ARN or its serial number.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.DescribeHsm`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_hsm` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DescribeHsmRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HsmArn` | string | no | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:hsm-[0-9a-f]{8}$` | The ARN of the HSM. Either the `HsmArn` or the `SerialNumber` parameter must be specified. |
| `HsmSerialNumber` | string | no | pattern `^\d{1,16}$` | The serial number of the HSM. Either the `HsmArn` or the `HsmSerialNumber` parameter must be specified. |

Response (`DescribeHsmResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HsmArn` | string | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:hsm-[0-9a-f]{8}$` | The ARN of the HSM. |
| `Status` | [HsmStatus](shapes-1.md#hsmstatus) |  | The status of the HSM. |
| `StatusDetails` | string | pattern `^[\w :+=./\\-]*$` | Contains additional information about the status of the HSM. |
| `AvailabilityZone` | string | pattern `^[a-zA-Z0-9\-]*$` | The Availability Zone that the HSM is in. |
| `EniId` | string | pattern `^eni-[0-9a-f]{8}$` | The identifier of the elastic network interface (ENI) attached to the HSM. |
| `EniIp` | string | pattern `^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$` | The IP address assigned to the HSM's ENI. |
| `SubscriptionType` | [SubscriptionType](shapes-1.md#subscriptiontype) |  |  |
| `SubscriptionStartDate` | string | pattern `^\d*$` | The subscription start date. |
| `SubscriptionEndDate` | string | pattern `^\d*$` | The subscription end date. |
| `VpcId` | string | pattern `^vpc-[0-9a-f]{8}$` | The identifier of the VPC that the HSM is in. |
| `SubnetId` | string | pattern `^subnet-[0-9a-f]{8}$` | The identifier of the subnet that the HSM is in. |
| `IamRoleArn` | string | pattern `^arn:aws(-iso)?:iam::[0-9]{12}:role/[a-zA-Z0-9_\+=,\.\-@]{1,64}$` | The ARN of the IAM role assigned to the HSM. |
| `SerialNumber` | string | pattern `^\d{1,16}$` | The serial number of the HSM. |
| `VendorName` | string | pattern `^[\w :+=./\\-]*$` | The name of the HSM vendor. |
| `HsmType` | string | pattern `^[\w :+=./\\-]*$` | The HSM model type. |
| `SoftwareVersion` | string | pattern `^[\w :+=./\\-]*$` | The HSM software version. |
| `SshPublicKey` | string | pattern `^[a-zA-Z0-9+/= ._:\\@-]*$` | The public SSH key. |
| `SshKeyLastUpdated` | string | pattern `^\d*$` | The date and time that the SSH key was last updated. |
| `ServerCertUri` | string | pattern `^[\w :+=./\\-]*$` | The URI of the certificate server. |
| `ServerCertLastUpdated` | string | pattern `^\d*$` | The date and time that the server certificate was last updated. |
| `Partitions` | list<string> |  | The list of partitions on the HSM. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `DescribeLunaClient`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Retrieves information about an HSM client.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.DescribeLunaClient`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `describe_luna_client` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`DescribeLunaClientRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientArn` | string | no | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:client-[0-9a-f]{8}$` | The ARN of the client. |
| `CertificateFingerprint` | string | no | pattern `^([0-9a-fA-F][0-9a-fA-F]:){15}[0-9a-fA-F][0-9a-fA-F]$` | The certificate fingerprint. |

Response (`DescribeLunaClientResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientArn` | string | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:client-[0-9a-f]{8}$` | The ARN of the client. |
| `Certificate` | string | length 600..2400; pattern `^[\w :+=./\n-]*$` | The certificate installed on the HSMs used by this client. |
| `CertificateFingerprint` | string | pattern `^([0-9a-fA-F][0-9a-fA-F]:){15}[0-9a-fA-F][0-9a-fA-F]$` | The certificate fingerprint. |
| `LastModifiedTimestamp` | string | pattern `^\d*$` | The date and time the client was last modified. |
| `Label` | string | pattern `^[a-zA-Z0-9_.-]{1,64}$` | The label of the client. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `GetConfig`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Gets the configuration files necessary to connect to all high availability partition groups the client is associated with.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.GetConfig`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `get_config` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`GetConfigRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientArn` | string | yes | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:client-[0-9a-f]{8}$` | The ARN of the client. |
| `ClientVersion` | [ClientVersion](shapes-1.md#clientversion) | yes |  | The client version. |
| `HapgList` | list<string> | yes |  | A list of ARNs that identify the high-availability partition groups that are associated with the client. |

Response (`GetConfigResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConfigType` | string | pattern `^[\w :+=./\\-]*$` | The type of credentials. |
| `ConfigFile` | string | pattern `^[\w :+=./\\-]*$` | The chrystoki.conf configuration file. |
| `ConfigCred` | string | pattern `^[\w :+=./\\-]*$` | The certificate file containing the server.pem files of the HSMs. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListAvailableZones`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Lists the Availability Zones that have available AWS CloudHSM capacity.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.ListAvailableZones`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_available_zones` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ListAvailableZonesRequest`):

(no members)

Response (`ListAvailableZonesResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AZList` | list<string> |  | The list of Availability Zones that have available AWS CloudHSM capacity. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListHapgs`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Lists the high-availability partition groups for the account.<br>This operation supports pagination with the use of the `NextToken` member. If more results are available, the `NextToken` member of the response contains a token that you pass in the next call to `ListHapgs` to retrieve the next set of items.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.ListHapgs`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_hapgs` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ListHapgsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | pattern `^[a-zA-Z0-9+/]*$` | The `NextToken` value from a previous call to `ListHapgs`. Pass null if this is the first call. |

Response (`ListHapgsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HapgList` | list<string> |  | The list of high-availability partition groups. |
| `NextToken` | string | pattern `^[a-zA-Z0-9+/]*$` | If not null, more results are available. Pass this value to `ListHapgs` to retrieve the next set of items. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListHsms`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Retrieves the identifiers of all of the HSMs provisioned for the current customer.<br>This operation supports pagination with the use of the `NextToken` member. If more results are available, the `NextToken` member of the response contains a token that you pass in the next call to `ListHsms` to retrieve the next set of items.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.ListHsms`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_hsms` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ListHsmsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | pattern `^[a-zA-Z0-9+/]*$` | The `NextToken` value from a previous call to `ListHsms`. Pass null if this is the first call. |

Response (`ListHsmsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HsmList` | list<string> |  | The list of ARNs that identify the HSMs. |
| `NextToken` | string | pattern `^[a-zA-Z0-9+/]*$` | If not null, more results are available. Pass this value to `ListHsms` to retrieve the next set of items. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListLunaClients`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Lists all of the clients.<br>This operation supports pagination with the use of the `NextToken` member. If more results are available, the `NextToken` member of the response contains a token that you pass in the next call to `ListLunaClients` to retrieve the next set of items.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.ListLunaClients`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_luna_clients` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ListLunaClientsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NextToken` | string | no | pattern `^[a-zA-Z0-9+/]*$` | The `NextToken` value from a previous call to `ListLunaClients`. Pass null if this is the first call. |

Response (`ListLunaClientsResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientList` | list<string> |  | The list of clients. |
| `NextToken` | string | pattern `^[a-zA-Z0-9+/]*$` | If not null, more results are available. Pass this to `ListLunaClients` to retrieve the next set of items. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ListTagsForResource`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Returns a list of all tags for the specified AWS CloudHSM resource.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.ListTagsForResource`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `list_tags_for_resource` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | pattern `^[\w :+=./\\-]*$` | The Amazon Resource Name (ARN) of the AWS CloudHSM resource. |

Response (`ListTagsForResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TagList` | list<[Tag](shapes-1.md#tag)> |  | One or more tags. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ModifyHapg`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Modifies an existing high-availability partition group.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.ModifyHapg`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `modify_hapg` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ModifyHapgRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HapgArn` | string | yes | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:hapg-[0-9a-f]{8}$` | The ARN of the high-availability partition group to modify. |
| `Label` | string | no | pattern `^[a-zA-Z0-9_.-]{1,64}$` | The new label for the high-availability partition group. |
| `PartitionSerialList` | list<string> | no |  | The list of partition serial numbers to make members of the high-availability partition group. |

Response (`ModifyHapgResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HapgArn` | string | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:hapg-[0-9a-f]{8}$` | The ARN of the high-availability partition group. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ModifyHsm`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Modifies an HSM.<br>Important:<br>This operation can result in the HSM being offline for up to 15 minutes while the AWS CloudHSM service is reconfigured. If you are modifying a production HSM, you should ensure that your AWS CloudHSM service is configured for high availability, and consider executing this operation during a maintenance window.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.ModifyHsm`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `modify_hsm` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ModifyHsmRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `HsmArn` | string | yes | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:hsm-[0-9a-f]{8}$` | The ARN of the HSM to modify. |
| `SubnetId` | string | no | pattern `^subnet-[0-9a-f]{8}$` | The new identifier of the subnet that the HSM is in. The new subnet must be in the same Availability Zone as the current subnet. |
| `EniIp` | string | no | pattern `^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$` | The new IP address for the elastic network interface (ENI) attached to the HSM.<br>If the HSM is moved to a different subnet, and an IP address is not specified, an IP address will be randomly chosen from the CIDR range of the new subnet. |
| `IamRoleArn` | string | no | pattern `^arn:aws(-iso)?:iam::[0-9]{12}:role/[a-zA-Z0-9_\+=,\.\-@]{1,64}$` | The new IAM role ARN. |
| `ExternalId` | string | no | pattern `^[\w :+=./-]*$` | The new external ID. |
| `SyslogIp` | string | no | pattern `^\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}$` | The new IP address for the syslog monitoring server. The AWS CloudHSM service only supports one syslog monitoring server. |

Response (`ModifyHsmResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `HsmArn` | string | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:hsm-[0-9a-f]{8}$` | The ARN of the HSM. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

### `ModifyLunaClient`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Modifies the certificate used by the client.<br>This action can potentially start a workflow to install the new certificate on the client's HSMs.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.ModifyLunaClient`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `modify_luna_client` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`ModifyLunaClientRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ClientArn` | string | yes | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:client-[0-9a-f]{8}$` | The ARN of the client. |
| `Certificate` | string | yes | length 600..2400; pattern `^[\w :+=./\n-]*$` | The new certificate for the client. |

Response (`ModifyLunaClientResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientArn` | string | pattern `^arn:aws(-iso)?:cloudhsm:[a-zA-Z0-9\-]*:[0-9]{12}:client-[0-9a-f]{8}$` | The ARN of the client. |

Errors: [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception)

### `RemoveTagsFromResource`

- Deprecated: This API is deprecated.
- This is documentation for AWS CloudHSM Classic. For more information, see [AWS CloudHSM Classic FAQs](http://aws.amazon.com/cloudhsm/faqs-classic/), the [AWS CloudHSM Classic User Guide](https://docs.aws.amazon.com/cloudhsm/classic/userguide/), and the [AWS CloudHSM Classic API Reference](https://docs.aws.amazon.com/cloudhsm/classic/APIReference/).<br>For information about the current version of AWS CloudHSM, see [AWS CloudHSM](http://aws.amazon.com/cloudhsm/), the [AWS CloudHSM User Guide](https://docs.aws.amazon.com/cloudhsm/latest/userguide/), and the [AWS CloudHSM API Reference](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/).<br>Removes one or more tags from the specified AWS CloudHSM resource.<br>To remove a tag, specify only the tag key to remove (not the value). To overwrite the value for an existing tag, use AddTagsToResource.
- HTTP: `POST /` with `X-Amz-Target: CloudHsmFrontendService.RemoveTagsFromResource`
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `remove_tags_from_resource` (client `cloudhsm`)
- IAM actions: not listed in the Service Authorization Reference

Request (`RemoveTagsFromResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceArn` | string | yes | pattern `^[\w :+=./\\-]*$` | The Amazon Resource Name (ARN) of the AWS CloudHSM resource. |
| `TagKeyList` | list<string> | yes |  | The tag key or keys to remove.<br>Specify only the tag key to remove (not the value). To overwrite the value for an existing tag, use AddTagsToResource. |

Response (`RemoveTagsFromResourceResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Status` | string | pattern `^[\w :+=./\\-]*$` | The status of the operation. |

Errors: [`CloudHsmInternalException`](shapes-1.md#cloudhsminternalexception), [`CloudHsmServiceException`](shapes-1.md#cloudhsmserviceexception), [`InvalidRequestException`](shapes-1.md#invalidrequestexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/cloudhsm/service/2014-05-30/cloudhsm-2014-05-30.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `AddTagsToResource` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `CreateHapg` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `CreateHsm` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `CreateLunaClient` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `DeleteHapg` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `DeleteHsm` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `DeleteLunaClient` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `DescribeHapg` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `DescribeHsm` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `DescribeLunaClient` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `GetConfig` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `ListAvailableZones` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `ListHapgs` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `ListHsms` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `ListLunaClients` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `ListTagsForResource` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `ModifyHapg` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `ModifyHsm` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `ModifyLunaClient` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Deprecated: the operation `RemoveTagsFromResource` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This API is deprecated.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_cloudhsm.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/cloudhsm/2014-05-30/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/cloudhsm/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
