---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/signer/service/2017-08-25/signer-2017-08-25.json
---

# AWS Signer operations (signer)

## Signature / Usage

Operations of `signer` (sdkId `signer`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

Generated example (not in the official docs): the request line of `AddProfilePermission`, built from the `smithy.api#http` trait; no values or body.

```http
POST /signing-profiles/{profileName}/permissions HTTP/1.1
```

## Options / Props

### `AddProfilePermission`

- Adds cross-account permissions to a signing profile.
- HTTP: `POST /signing-profiles/{profileName}/permissions` (success 200)
- CLI: `aws signer add-profile-permission`
- boto3: `add_profile_permission` (client `signer`)
- IAM actions: `signer:AddProfilePermission`

Request (`AddProfilePermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileName` | string | uri | yes | length 2..64; pattern `^[a-zA-Z0-9_]{2,}$` | The human-readable name of the signing profile. |
| `profileVersion` | string | body | no | length 10..10; pattern `^[a-zA-Z0-9]{10}$` | The version of the signing profile. |
| `action` | string | body | yes |  | For cross-account signing. Grant a designated account permission to perform one or more of the following actions. Each action is associated with a specific API's operations. For more information about cross-account signing, see [Using cross-account signing with signing profiles](http://docs.aws.amazon.com/signer/latest/developerguide/signing-profile-cross-account.html) in the AWS Signer Developer Guide.<br>You can designate the following actions to an account.<br>- `signer:StartSigningJob`. This action isn't supported for container image workflows. For details, see StartSigningJob.<br>- `signer:SignPayload`. This action isn't supported for AWS Lambda workflows. For details, see SignPayload<br>- `signer:GetSigningProfile`. For details, see GetSigningProfile.<br>- `signer:RevokeSignature`. For details, see RevokeSignature. |
| `principal` | string | body | yes |  | The AWS principal receiving cross-account permissions. This may be an IAM role or another AWS account ID. |
| `revisionId` | string | body | no |  | A unique identifier for the current profile revision. |
| `statementId` | string | body | yes |  | A unique identifier for the cross-account permission statement. |

Response (`AddProfilePermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `revisionId` | string | body |  | A unique identifier for the current profile revision. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ServiceLimitExceededException`](shapes-1.md#servicelimitexceededexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `CancelSigningProfile`

- Changes the state of an `ACTIVE` signing profile to `CANCELED`. A canceled profile is still viewable with the `ListSigningProfiles` operation, but it cannot perform new signing jobs. See [Data Retention](https://docs.aws.amazon.com/signer/latest/developerguide/retention.html) for more information on scheduled deletion of a canceled signing profile.
- HTTP: `DELETE /signing-profiles/{profileName}` (success 200)
- CLI: `aws signer cancel-signing-profile`
- boto3: `cancel_signing_profile` (client `signer`)
- IAM actions: `signer:CancelSigningProfile`

Request (`CancelSigningProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileName` | string | uri | yes | length 2..64; pattern `^[a-zA-Z0-9_]{2,}$` | The name of the signing profile to be canceled. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `DescribeSigningJob`

- Returns information about a specific code signing job. You specify the job by using the `jobId` value that is returned by the StartSigningJob operation.
- HTTP: `GET /signing-jobs/{jobId}` (success 200)
- CLI: `aws signer describe-signing-job`
- boto3: `describe_signing_job` (client `signer`)
- IAM actions: `signer:DescribeSigningJob`

Request (`DescribeSigningJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobId` | string | uri | yes |  | The ID of the signing job on input. |

Response (`DescribeSigningJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | body |  | The ID of the signing job on output. |
| `source` | [Source](shapes-1.md#source) | body |  | The object that contains the name of your S3 bucket or your raw code. |
| `signingMaterial` | [SigningMaterial](shapes-1.md#signingmaterial) | body |  | The Amazon Resource Name (ARN) of your code signing certificate. |
| `platformId` | string | body |  | The microcontroller platform to which your signed code image will be distributed. |
| `platformDisplayName` | string | body |  | A human-readable name for the signing platform associated with the signing job. |
| `profileName` | string | body | length 2..64; pattern `^[a-zA-Z0-9_]{2,}$` | The name of the profile that initiated the signing operation. |
| `profileVersion` | string | body | length 10..10; pattern `^[a-zA-Z0-9]{10}$` | The version of the signing profile used to initiate the signing job. |
| `overrides` | [SigningPlatformOverrides](shapes-1.md#signingplatformoverrides) | body |  | A list of any overrides that were applied to the signing operation. |
| `signingParameters` | map<string, string> | body |  | Map of user-assigned key-value pairs used during signing. These values contain any information that you specified for use in your signing job. |
| `createdAt` | timestamp | body |  | Date and time that the signing job was created. |
| `completedAt` | timestamp | body |  | Date and time that the signing job was completed. |
| `signatureExpiresAt` | timestamp | body |  | Thr expiration timestamp for the signature generated by the signing job. |
| `requestedBy` | string | body |  | The IAM principal that requested the signing job. |
| `status` | [SigningStatus](shapes-1.md#signingstatus) | body |  | Status of the signing job. |
| `statusReason` | string | body |  | String value that contains the status reason. |
| `revocationRecord` | [SigningJobRevocationRecord](shapes-1.md#signingjobrevocationrecord) | body |  | A revocation record if the signature generated by the signing job has been revoked. Contains a timestamp and the ID of the IAM entity that revoked the signature. |
| `signedObject` | [SignedObject](shapes-1.md#signedobject) | body |  | Name of the S3 bucket where the signed code image is saved by AWS Signer. |
| `jobOwner` | string | body | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID of the job owner. |
| `jobInvoker` | string | body | length 12..12; pattern `^[0-9]{12}$` | The IAM entity that initiated the signing job. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetRevocationStatus`

- Retrieves the revocation status of one or more of the signing profile, signing job, and signing certificate.
- HTTP: `GET /revocations` (success 200)
- CLI: `aws signer get-revocation-status`
- boto3: `get_revocation_status` (client `signer`)
- IAM actions: `signer:GetRevocationStatus`

Request (`GetRevocationStatusRequest`):

Adapted (not in the official docs): the `certificateHashes` row splits the fourth command of the hash example into three commands (`openssl sha384 ... > parentCertTbsHash`, `xxd -p childCertTbsHash > certificateHash.hex` and `xxd -p parentCertTbsHash >> certificateHash.hex`).

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `signatureTimestamp` | timestamp | query `signatureTimestamp` | yes |  | The timestamp of the signature that validates the profile or job. |
| `platformId` | string | query `platformId` | yes |  | The ID of a signing platform. |
| `profileVersionArn` | string | query `profileVersionArn` | yes | length 20..2048 | The version of a signing profile. |
| `jobArn` | string | query `jobArn` | yes | length 20..2048 | The ARN of a signing job. |
| `certificateHashes` | list<string> | query `certificateHashes` | yes |  | A list of composite signed hashes that identify certificates.<br>A certificate identifier consists of a subject certificate TBS hash (signed by the parent CA) combined with a parent CA TBS hash (signed by the parent CA’s CA). Root certificates are defined as their own CA.<br>The following example shows how to calculate a hash for this parameter using OpenSSL commands:<br>`openssl asn1parse -in childCert.pem -strparse 4 -out childCert.tbs`<br>`openssl sha384 < childCert.tbs -binary > childCertTbsHash`<br>`openssl asn1parse -in parentCert.pem -strparse 4 -out parentCert.tbs`<br>`openssl sha384 < parentCert.tbs -binary > parentCertTbsHash`<br>`xxd -p childCertTbsHash > certificateHash.hex`<br>`xxd -p parentCertTbsHash >> certificateHash.hex`<br>`cat certificateHash.hex \| tr -d '\n'` |

Response (`GetRevocationStatusResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `revokedEntities` | list<string> | body |  | A list of revoked entities (including zero or more of the signing profile ARN, signing job ARN, and certificate hashes) supplied as input to the API. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `GetSigningPlatform`

- Returns information on a specific signing platform.
- HTTP: `GET /signing-platforms/{platformId}` (success 200)
- CLI: `aws signer get-signing-platform`
- boto3: `get_signing_platform` (client `signer`)
- IAM actions: `signer:GetSigningPlatform`

Request (`GetSigningPlatformRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `platformId` | string | uri | yes |  | The ID of the target signing platform. |

Response (`GetSigningPlatformResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `platformId` | string | body |  | The ID of the target signing platform. |
| `displayName` | string | body |  | The display name of the target signing platform. |
| `partner` | string | body |  | A list of partner entities that use the target signing platform. |
| `target` | string | body |  | The validation template that is used by the target signing platform. |
| `category` | [Category](shapes-1.md#category) | body |  | The category type of the target signing platform. |
| `signingConfiguration` | [SigningConfiguration](shapes-1.md#signingconfiguration) | body |  | A list of configurations applied to the target platform at signing. |
| `signingImageFormat` | [SigningImageFormat](shapes-1.md#signingimageformat) | body |  | The format of the target platform's signing image. |
| `maxSizeInMB` | integer | body | model default `0` | The maximum size (in MB) of the payload that can be signed by the target platform. |
| `revocationSupported` | boolean | body | model default `false` | A flag indicating whether signatures generated for the signing platform can be revoked. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `GetSigningProfile`

- Returns information on a specific signing profile.
- HTTP: `GET /signing-profiles/{profileName}` (success 200)
- CLI: `aws signer get-signing-profile`
- boto3: `get_signing_profile` (client `signer`)
- IAM actions: `signer:GetSigningProfile`

Request (`GetSigningProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileName` | string | uri | yes | length 2..64; pattern `^[a-zA-Z0-9_]{2,}$` | The name of the target signing profile. |
| `profileOwner` | string | query `profileOwner` | no | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID of the profile owner. |

Response (`GetSigningProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profileName` | string | body | length 2..64; pattern `^[a-zA-Z0-9_]{2,}$` | The name of the target signing profile. |
| `profileVersion` | string | body | length 10..10; pattern `^[a-zA-Z0-9]{10}$` | The current version of the signing profile. |
| `profileVersionArn` | string | body | length 20..2048 | The signing profile ARN, including the profile version. |
| `revocationRecord` | [SigningProfileRevocationRecord](shapes-1.md#signingprofilerevocationrecord) | body |  |  |
| `signingMaterial` | [SigningMaterial](shapes-1.md#signingmaterial) | body |  | The ARN of the certificate that the target profile uses for signing operations. |
| `platformId` | string | body |  | The ID of the platform that is used by the target signing profile. |
| `platformDisplayName` | string | body |  | A human-readable name for the signing platform associated with the signing profile. |
| `signatureValidityPeriod` | [SignatureValidityPeriod](shapes-1.md#signaturevalidityperiod) | body |  |  |
| `overrides` | [SigningPlatformOverrides](shapes-1.md#signingplatformoverrides) | body |  | A list of overrides applied by the target signing profile for signing operations. |
| `signingParameters` | map<string, string> | body |  | A map of key-value pairs for signing operations that is attached to the target signing profile. |
| `status` | [SigningProfileStatus](shapes-1.md#signingprofilestatus) | body |  | The status of the target signing profile. |
| `statusReason` | string | body |  | Reason for the status of the target signing profile. |
| `arn` | string | body |  | The Amazon Resource Name (ARN) for the signing profile. |
| `tags` | map<string, string> | body | length 1..200 | A list of tags associated with the signing profile. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListProfilePermissions`

- Lists the cross-account permissions associated with a signing profile.
- HTTP: `GET /signing-profiles/{profileName}/permissions` (success 200)
- CLI: `aws signer list-profile-permissions`
- boto3: `list_profile_permissions` (client `signer`)
- IAM actions: `signer:ListProfilePermissions`

Request (`ListProfilePermissionsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileName` | string | uri | yes | length 2..64; pattern `^[a-zA-Z0-9_]{2,}$` | Name of the signing profile containing the cross-account permissions. |
| `nextToken` | string | query `nextToken` | no |  | String for specifying the next set of paginated results. |

Response (`ListProfilePermissionsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `revisionId` | string | body |  | The identifier for the current revision of profile permissions. |
| `policySizeBytes` | integer | body | model default `0` | Total size of the policy associated with the Signing Profile in bytes. |
| `permissions` | list<[Permission](shapes-1.md#permission)> | body |  | List of permissions associated with the Signing Profile. |
| `nextToken` | string | body |  | String for specifying the next set of paginated results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSigningJobs`

- Lists all your signing jobs. You can use the `maxResults` parameter to limit the number of signing jobs that are returned in the response. If additional jobs remain to be listed, AWS Signer returns a `nextToken` value. Use this value in subsequent calls to `ListSigningJobs` to fetch the remaining values. You can continue calling `ListSigningJobs` with your `maxResults` parameter and with new values that Signer returns in the `nextToken` parameter until all of your signing jobs have been returned.
- HTTP: `GET /signing-jobs` (success 200)
- CLI: `aws signer list-signing-jobs`
- boto3: `list_signing_jobs` (client `signer`)
- IAM actions: `signer:ListSigningJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListSigningJobsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `status` | [SigningStatus](shapes-1.md#signingstatus) | query `status` | no |  | A status value with which to filter your results. |
| `platformId` | string | query `platformId` | no |  | The ID of microcontroller platform that you specified for the distribution of your code image. |
| `requestedBy` | string | query `requestedBy` | no |  | The IAM principal that requested the signing job. |
| `maxResults` | integer | query `maxResults` | no | range 1..25 | Specifies the maximum number of items to return in the response. Use this parameter when paginating results. If additional items exist beyond the number you specify, the `nextToken` element is set in the response. Use the `nextToken` value in a subsequent request to retrieve additional items. |
| `nextToken` | string | query `nextToken` | no |  | String for specifying the next set of paginated results to return. After you receive a response with truncated results, use this parameter in a subsequent request. Set it to the value of `nextToken` from the response that you just received. |
| `isRevoked` | boolean | query `isRevoked` | no | model default `false` | Filters results to return only signing jobs with revoked signatures. |
| `signatureExpiresBefore` | timestamp | query `signatureExpiresBefore` | no |  | Filters results to return only signing jobs with signatures expiring before a specified timestamp. |
| `signatureExpiresAfter` | timestamp | query `signatureExpiresAfter` | no |  | Filters results to return only signing jobs with signatures expiring after a specified timestamp. |
| `jobInvoker` | string | query `jobInvoker` | no | length 12..12; pattern `^[0-9]{12}$` | Filters results to return only signing jobs initiated by a specified IAM entity. |

Response (`ListSigningJobsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobs` | list<[SigningJob](shapes-1.md#signingjob)> | body |  | A list of your signing jobs. |
| `nextToken` | string | body |  | String for specifying the next set of paginated results. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSigningPlatforms`

- Lists all signing platforms available in AWS Signer that match the request parameters. If additional jobs remain to be listed, Signer returns a `nextToken` value. Use this value in subsequent calls to `ListSigningPlatforms` to fetch the remaining values. You can continue calling `ListSigningPlatforms` with your `maxResults` parameter and with new values that Signer returns in the `nextToken` parameter until all of your signing jobs have been returned.
- HTTP: `GET /signing-platforms` (success 200)
- CLI: `aws signer list-signing-platforms`
- boto3: `list_signing_platforms` (client `signer`)
- IAM actions: `signer:ListSigningPlatforms`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListSigningPlatformsRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `category` | string | query `category` | no |  | The category type of a signing platform. |
| `partner` | string | query `partner` | no |  | Any partner entities connected to a signing platform. |
| `target` | string | query `target` | no |  | The validation template that is used by the target signing platform. |
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of results to be returned by this operation. |
| `nextToken` | string | query `nextToken` | no |  | Value for specifying the next set of paginated results to return. After you receive a response with truncated results, use this parameter in a subsequent request. Set it to the value of `nextToken` from the response that you just received. |

Response (`ListSigningPlatformsResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `platforms` | list<[SigningPlatform](shapes-1.md#signingplatform)> | body |  | A list of all platforms that match the request parameters. |
| `nextToken` | string | body |  | Value for specifying the next set of paginated results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `ListSigningProfiles`

- Lists all available signing profiles in your AWS account. Returns only profiles with an `ACTIVE` status unless the `includeCanceled` request field is set to `true`. If additional jobs remain to be listed, AWS Signer returns a `nextToken` value. Use this value in subsequent calls to `ListSigningProfiles` to fetch the remaining values. You can continue calling `ListSigningProfiles` with your `maxResults` parameter and with new values that Signer returns in the `nextToken` parameter until all of your signing jobs have been returned.
- HTTP: `GET /signing-profiles` (success 200)
- CLI: `aws signer list-signing-profiles`
- boto3: `list_signing_profiles` (client `signer`)
- IAM actions: `signer:ListSigningProfiles`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, pageSize `maxResults`

Request (`ListSigningProfilesRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `includeCanceled` | boolean | query `includeCanceled` | no | model default `false` | Designates whether to include profiles with the status of `CANCELED`. |
| `maxResults` | integer | query `maxResults` | no | range 1..25 | The maximum number of profiles to be returned. |
| `nextToken` | string | query `nextToken` | no |  | Value for specifying the next set of paginated results to return. After you receive a response with truncated results, use this parameter in a subsequent request. Set it to the value of `nextToken` from the response that you just received. |
| `platformId` | string | query `platformId` | no |  | Filters results to return only signing jobs initiated for a specified signing platform. |
| `statuses` | list<[SigningProfileStatus](shapes-1.md#signingprofilestatus)> | query `statuses` | no |  | Filters results to return only signing jobs with statuses in the specified list. |

Response (`ListSigningProfilesResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `profiles` | list<[SigningProfile](shapes-1.md#signingprofile)> | body |  | A list of profiles that are available in the AWS account. This includes profiles with the status of `CANCELED` if the `includeCanceled` parameter is set to `true`. |
| `nextToken` | string | body |  | Value for specifying the next set of paginated results to return. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `ListTagsForResource`

- Returns a list of the tags associated with a signing profile resource.
- HTTP: `GET /tags/{resourceArn}` (success 200)
- CLI: `aws signer list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `signer`)
- IAM actions: `signer:ListTagsForResource`

Request (`ListTagsForResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) for the signing profile. |

Response (`ListTagsForResourceResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `tags` | map<string, string> | body | length 1..200 | A list of tags associated with the signing profile. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `PutSigningProfile`

- Creates a signing profile. A signing profile is a code-signing template that can be used to carry out a pre-defined signing job.
- HTTP: `PUT /signing-profiles/{profileName}` (success 200)
- CLI: `aws signer put-signing-profile`
- boto3: `put_signing_profile` (client `signer`)
- IAM actions: `signer:PutSigningProfile`, `signer:TagResource`

Request (`PutSigningProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileName` | string | uri | yes | length 2..64; pattern `^[a-zA-Z0-9_]{2,}$` | The name of the signing profile to be created. |
| `signingMaterial` | [SigningMaterial](shapes-1.md#signingmaterial) | body | no |  | The AWS Certificate Manager certificate that will be used to sign code with the new signing profile. |
| `signatureValidityPeriod` | [SignatureValidityPeriod](shapes-1.md#signaturevalidityperiod) | body | no |  | The default validity period override for any signature generated using this signing profile. If unspecified, the default is 135 months. |
| `platformId` | string | body | yes |  | The ID of the signing platform to be created. |
| `overrides` | [SigningPlatformOverrides](shapes-1.md#signingplatformoverrides) | body | no |  | A subfield of `platform`. This specifies any different configuration options that you want to apply to the chosen platform (such as a different `hash-algorithm` or `signing-algorithm`). |
| `signingParameters` | map<string, string> | body | no |  | Map of key-value pairs for signing. These can include any information that you want to use during signing. |
| `tags` | map<string, string> | body | no | length 1..200 | Tags to be associated with the signing profile that is being created. |

Response (`PutSigningProfileResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | body |  | The Amazon Resource Name (ARN) of the signing profile created. |
| `profileVersion` | string | body | length 10..10; pattern `^[a-zA-Z0-9]{10}$` | The version of the signing profile being created. |
| `profileVersionArn` | string | body | length 20..2048 | The signing profile ARN, including the profile version. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `RemoveProfilePermission`

- Removes cross-account permissions from a signing profile.
- HTTP: `DELETE /signing-profiles/{profileName}/permissions/{statementId}` (success 200)
- CLI: `aws signer remove-profile-permission`
- boto3: `remove_profile_permission` (client `signer`)
- IAM actions: `signer:RemoveProfilePermission`

Request (`RemoveProfilePermissionRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileName` | string | uri | yes | length 2..64; pattern `^[a-zA-Z0-9_]{2,}$` | A human-readable name for the signing profile with permissions to be removed. |
| `revisionId` | string | query `revisionId` | yes |  | An identifier for the current revision of the signing profile permissions. |
| `statementId` | string | uri | yes |  | A unique identifier for the cross-account permissions statement. |

Response (`RemoveProfilePermissionResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `revisionId` | string | body |  | An identifier for the current revision of the profile permissions. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `RevokeSignature`

- Changes the state of a signing job to `REVOKED`. This indicates that the signature is no longer valid.
- HTTP: `PUT /signing-jobs/{jobId}/revoke` (success 200)
- CLI: `aws signer revoke-signature`
- boto3: `revoke_signature` (client `signer`)
- IAM actions: `signer:RevokeSignature`

Request (`RevokeSignatureRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `jobId` | string | uri | yes |  | ID of the signing job to be revoked. |
| `jobOwner` | string | body | no | length 12..12; pattern `^[0-9]{12}$` | AWS account ID of the job owner. |
| `reason` | string | body | yes | length 1..500 | The reason for revoking the signing job. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `RevokeSigningProfile`

- Changes the state of a signing profile to `REVOKED`. This indicates that signatures generated using the signing profile after an effective start date are no longer valid. A revoked profile is still viewable with the `ListSigningProfiles` operation, but it cannot perform new signing jobs. See [Data Retention](https://docs.aws.amazon.com/signer/latest/developerguide/retention.html) for more information on scheduled deletion of a revoked signing profile.
- HTTP: `PUT /signing-profiles/{profileName}/revoke` (success 200)
- CLI: `aws signer revoke-signing-profile`
- boto3: `revoke_signing_profile` (client `signer`)
- IAM actions: `signer:RevokeSigningProfile`

Request (`RevokeSigningProfileRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileName` | string | uri | yes | length 2..64; pattern `^[a-zA-Z0-9_]{2,}$` | The name of the signing profile to be revoked. |
| `profileVersion` | string | body | yes | length 10..10; pattern `^[a-zA-Z0-9]{10}$` | The version of the signing profile to be revoked. |
| `reason` | string | body | yes | length 1..500 | The reason for revoking a signing profile. |
| `effectiveTime` | timestamp | body | yes |  | A timestamp for when revocation of a Signing Profile should become effective. Signatures generated using the signing profile after this timestamp are not trusted. |

Response: none

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `SignPayload`

- Signs a binary payload and returns a signature envelope.
- HTTP: `POST /signing-jobs/with-payload` (success 200)
- CLI: `aws signer sign-payload`
- boto3: `sign_payload` (client `signer`)
- IAM actions: `signer:SignPayload`

Request (`SignPayloadRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `profileName` | string | body | yes | length 2..64; pattern `^[a-zA-Z0-9_]{2,}$` | The name of the signing profile. |
| `profileOwner` | string | body | no | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID of the profile owner. |
| `payload` | blob | body | yes | length 1..4096 | Specifies the object digest (hash) to sign. |
| `payloadFormat` | string | body | yes |  | Payload content type. The single valid type is `application/vnd.cncf.notary.payload.v1+json`. |

Response (`SignPayloadResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | body |  | Unique identifier of the signing job. |
| `jobOwner` | string | body | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID of the job owner. |
| `metadata` | map<string, string> | body |  | Information including the signing profile ARN and the signing job ID. |
| `signature` | blob | body |  | A cryptographic signature. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `StartSigningJob`

- Initiates a signing job to be performed on the code provided. Signing jobs are viewable by the `ListSigningJobs` operation. Note the following requirements:<br>- You must create an Amazon S3 source bucket. For more information, see [Creating a Bucket](http://docs.aws.amazon.com/AmazonS3/latest/gsg/CreatingABucket.html) in the Amazon S3 Getting Started Guide.<br>- Your S3 source bucket must be version enabled.<br>- You must create an S3 destination bucket. AWS Signer uses your S3 destination bucket to write your signed code.<br>- You specify the name of the source and destination buckets when calling the `StartSigningJob` operation.<br>- You must ensure the S3 buckets are from the same Region as the signing profile. Cross-Region signing isn't supported.<br>- You must also specify a request token that identifies your request to Signer.<br>You can call the DescribeSigningJob and the ListSigningJobs actions after you call `StartSigningJob`.<br>For a Java example that shows how to use this action, see [StartSigningJob](https://docs.aws.amazon.com/signer/latest/developerguide/api-startsigningjob.html).
- HTTP: `POST /signing-jobs` (success 200)
- CLI: `aws signer start-signing-job`
- boto3: `start_signing_job` (client `signer`)
- IAM actions: `signer:StartSigningJob`

Request (`StartSigningJobRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `source` | [Source](shapes-1.md#source) | body | yes |  | The S3 bucket that contains the object to sign or a BLOB that contains your raw code. |
| `destination` | [Destination](shapes-1.md#destination) | body | yes |  | The S3 bucket in which to save your signed object. The destination contains the name of your bucket and an optional prefix. |
| `profileName` | string | body | yes | length 2..64; pattern `^[a-zA-Z0-9_]{2,}$` | The name of the signing profile. |
| `clientRequestToken` | string | body | yes |  | String that identifies the signing request. All calls after the first that use this token return the same response as the first call. |
| `profileOwner` | string | body | no | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID of the signing profile owner. |

Response (`StartSigningJobResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `jobId` | string | body |  | The ID of your signing job. |
| `jobOwner` | string | body | length 12..12; pattern `^[0-9]{12}$` | The AWS account ID of the signing job owner. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`ResourceNotFoundException`](shapes-1.md#resourcenotfoundexception), [`ThrottlingException`](shapes-1.md#throttlingexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception), [`ValidationException`](shapes-1.md#validationexception)

### `TagResource`

- Adds one or more tags to a signing profile. Tags are labels that you can use to identify and organize your AWS resources. Each tag consists of a key and an optional value. To specify the signing profile, use its Amazon Resource Name (ARN). To specify the tag, use a key-value pair.
- HTTP: `POST /tags/{resourceArn}` (success 200)
- CLI: `aws signer tag-resource`
- boto3: `tag_resource` (client `signer`)
- IAM actions: `signer:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) for the signing profile. |
| `tags` | map<string, string> | body | yes | length 1..200 | One or more tags to be associated with the signing profile. |

Response (`TagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

### `UntagResource`

- Removes one or more tags from a signing profile. To remove the tags, specify a list of tag keys.
- HTTP: `DELETE /tags/{resourceArn}` (success 200)
- CLI: `aws signer untag-resource`
- boto3: `untag_resource` (client `signer`)
- IAM actions: `signer:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes |  | The Amazon Resource Name (ARN) for the signing profile. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 1..200 | A list of tag keys to be removed from the signing profile. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalServiceErrorException`](shapes-1.md#internalserviceerrorexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`TooManyRequestsException`](shapes-1.md#toomanyrequestsexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/signer/service/2017-08-25/signer-2017-08-25.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_signer.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/signer/2017-08-25/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Corrected from the official docs: the model documentation of `ListSigningPlatforms` says "Use this value in subsequent calls to ListSigningJobs to fetch the remaining values. You can continue calling ListSigningJobs with your maxResults parameter"; the paragraph repeats the `ListSigningJobs` documentation, but the `nextToken` returned by `ListSigningPlatforms` is passed to the `nextToken` request parameter of `ListSigningPlatforms` itself: the model's `smithy.api#paginated` trait of `ListSigningPlatforms` has inputToken `nextToken` and outputToken `nextToken`, and the botocore 1.44.15 paginator `ListSigningPlatforms` has result_key `platforms`. The API Reference page repeats the model text in the operation summary. The AWS Signer API Reference (ListSigningPlatforms, request parameter `nextToken`) (https://docs.aws.amazon.com/signer/latest/api/API_ListSigningPlatforms.html, retrieved 2026-12-15) states "After you receive a response with truncated results, use this parameter in a subsequent request. Set it to the value of `nextToken` from the response that you just received.". The page shows the corrected text "Lists all signing platforms available in AWS Signer that match the request parameters. If additional jobs remain to be listed, Signer returns a `nextToken` value. Use this value in subsequent calls to `ListSigningPlatforms` to fetch the remaining values. You can continue calling `ListSigningPlatforms` with your `maxResults` parameter and with new values that Signer returns in the `nextToken` parameter until all of your signing jobs have been returned." instead of the model text.
- Corrected from the official docs: the model documentation of `ListSigningProfiles` says "Use this value in subsequent calls to ListSigningJobs to fetch the remaining values. You can continue calling ListSigningJobs with your maxResults parameter"; the paragraph repeats the `ListSigningJobs` documentation, but the `nextToken` returned by `ListSigningProfiles` is passed to the `nextToken` request parameter of `ListSigningProfiles` itself: the model's `smithy.api#paginated` trait of `ListSigningProfiles` has inputToken `nextToken` and outputToken `nextToken`, and the botocore 1.44.15 paginator `ListSigningProfiles` has result_key `profiles`. The API Reference page repeats the model text in the operation summary. The AWS Signer API Reference (ListSigningProfiles, request parameter `nextToken`) (https://docs.aws.amazon.com/signer/latest/api/API_ListSigningProfiles.html, retrieved 2026-12-15) states "After you receive a response with truncated results, use this parameter in a subsequent request. Set it to the value of `nextToken` from the response that you just received.". The page shows the corrected text "Lists all available signing profiles in your AWS account. Returns only profiles with an `ACTIVE` status unless the `includeCanceled` request field is set to `true`. If additional jobs remain to be listed, AWS Signer returns a `nextToken` value. Use this value in subsequent calls to `ListSigningProfiles` to fetch the remaining values. You can continue calling `ListSigningProfiles` with your `maxResults` parameter and with new values that Signer returns in the `nextToken` parameter until all of your signing jobs have been returned." instead of the model text.
- Adapted from the official docs: in the `certificateHashes` example, the model puts `openssl sha384 < parentCert.tbs -binary > parentCertTbsHash`, `xxd -p childCertTbsHash > certificateHash.hex` and `xxd -p parentCertTbsHash >> certificateHash.hex` in one code element with no separator (the AWS Signer API Reference page https://docs.aws.amazon.com/signer/latest/api/API_GetRevocationStatus.html and the AWS CLI command reference https://docs.aws.amazon.com/cli/latest/reference/signer/get-revocation-status.html, both retrieved 2026-12-15, repeat the joined text). Run as one line, the shell passes `xxd`, `-p` and the file names to `openssl sha384` as extra arguments instead of running `xxd`; the example writes `certificateHash.hex` with `>` and then appends to it with `>>`, and the next command reads `certificateHash.hex`, so the table shows the three commands as separate code spans.
- Source: https://docs.aws.amazon.com/cli/latest/reference/signer/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
