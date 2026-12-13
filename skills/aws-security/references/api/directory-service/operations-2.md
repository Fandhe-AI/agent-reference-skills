---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/directory-service/service/2015-04-16/directory-service-2015-04-16.json
---

# AWS Directory Service operations (directory-service) (part 2/2)

## Signature / Usage

Operations of `directory-service` (sdkId `Directory Service`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `EnableClientAuthentication`

- Enables alternative client authentication methods for the specified directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.EnableClientAuthentication`
- CLI: `aws ds enable-client-authentication`
- boto3: `enable_client_authentication` (client `ds`)
- IAM actions: `ds:EnableClientAuthentication`

Request (`EnableClientAuthenticationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the specified directory. |
| `Type` | [ClientAuthenticationType](shapes-1.md#clientauthenticationtype) | yes |  | The type of client authentication to enable. Currently only the value `SmartCard` is supported. Smart card authentication in AD Connector requires that you enable Kerberos Constrained Delegation for the Service User to the LDAP service in your self-managed AD. |

Response (`EnableClientAuthenticationResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`InvalidClientAuthStatusException`](shapes-1.md#invalidclientauthstatusexception), [`NoAvailableCertificateException`](shapes-1.md#noavailablecertificateexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `EnableDirectoryDataAccess`

- Enables access to directory data via the Directory Service Data API for the specified directory. For more information, see [Directory Service Data API Reference](https://docs.aws.amazon.com/directoryservicedata/latest/DirectoryServiceDataAPIReference/Welcome.html).
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.EnableDirectoryDataAccess`
- CLI: `aws ds enable-directory-data-access`
- boto3: `enable_directory_data_access` (client `ds`)
- IAM actions: `ds:EnableDirectoryDataAccess`

Request (`EnableDirectoryDataAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The directory identifier. |

Response (`EnableDirectoryDataAccessResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`DirectoryInDesiredStateException`](shapes-1.md#directoryindesiredstateexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `EnableLDAPS`

- Activates the switch for the specific directory to always use LDAP secure calls.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.EnableLDAPS`
- CLI: `aws ds enable-ldaps`
- boto3: `enable_ldaps` (client `ds`)
- IAM actions: `ds:EnableLDAPS`

Request (`EnableLDAPSRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory. |
| `Type` | [LDAPSType](shapes-1.md#ldapstype) | yes |  | The type of LDAP security to enable. Currently only the value `Client` is supported. |

Response (`EnableLDAPSResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InvalidLDAPSStatusException`](shapes-1.md#invalidldapsstatusexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`NoAvailableCertificateException`](shapes-1.md#noavailablecertificateexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `EnableRadius`

- Enables multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS) server for an AD Connector or Microsoft AD directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.EnableRadius`
- CLI: `aws ds enable-radius`
- boto3: `enable_radius` (client `ds`)
- IAM actions: `ds:EnableRadius`

Request (`EnableRadiusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which to enable MFA. |
| `RadiusSettings` | [RadiusSettings](shapes-1.md#radiussettings) | yes |  | A RadiusSettings object that contains information about the RADIUS server. |

Response (`EnableRadiusResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

### `EnableSso`

- Enables single sign-on for a directory. Single sign-on allows users in your directory to access certain Amazon Web Services services from a computer joined to the directory without having to enter their credentials separately.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.EnableSso`
- CLI: `aws ds enable-sso`
- boto3: `enable_sso` (client `ds`)
- IAM actions: `ds:EnableSso`

Request (`EnableSsoRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which to enable single-sign on. |
| `UserName` | string | no | length 1..; pattern `^[a-zA-Z0-9._-]+$` | The username of an alternate account to use to enable single-sign on. This is only used for AD Connector directories. This account must have privileges to add a service principal name.<br>If the AD Connector service account does not have privileges to add a service principal name, you can specify an alternate account with the UserName and Password parameters. These credentials are only used to enable single sign-on and are not stored by the service. The AD Connector service account is not changed. |
| `Password` | string | no | length 1..128; sensitive | The password of an alternate account to use to enable single-sign on. This is only used for AD Connector directories. For more information, see the UserName parameter. |

Response (`EnableSsoResult`):

(no members)

Errors: [`AuthenticationFailedException`](shapes-1.md#authenticationfailedexception), [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InsufficientPermissionsException`](shapes-1.md#insufficientpermissionsexception), [`ServiceException`](shapes-1.md#serviceexception)

### `GetDirectoryLimits`

- Obtains directory limit information for the current Region.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.GetDirectoryLimits`
- CLI: `aws ds get-directory-limits`
- boto3: `get_directory_limits` (client `ds`)
- IAM actions: `ds:GetDirectoryLimits`

Request (`GetDirectoryLimitsRequest`):

(no members)

Response (`GetDirectoryLimitsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DirectoryLimits` | [DirectoryLimits](shapes-1.md#directorylimits) |  | A DirectoryLimits object that contains the directory limits for the current Region. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `GetDirectoryLimits`, lines 7867-7883 of the model file, verbatim): To get directory limits

```json
          {
            "title": "To get directory limits",
            "documentation": "The following example obtains directory limit information for the current region.",
            "output": {
              "DirectoryLimits": {
                "CloudOnlyDirectoriesCurrentCount": 2,
                "CloudOnlyDirectoriesLimit": 10,
                "CloudOnlyDirectoriesLimitReached": false,
                "CloudOnlyMicrosoftADCurrentCount": 2,
                "CloudOnlyMicrosoftADLimit": 10,
                "CloudOnlyMicrosoftADLimitReached": false,
                "ConnectedDirectoriesCurrentCount": 1,
                "ConnectedDirectoriesLimit": 10,
                "ConnectedDirectoriesLimitReached": false
              }
            }
          }
```

### `GetSnapshotLimits`

- Obtains the manual snapshot limits for a directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.GetSnapshotLimits`
- CLI: `aws ds get-snapshot-limits`
- boto3: `get_snapshot_limits` (client `ds`)
- IAM actions: `ds:GetSnapshotLimits`

Request (`GetSnapshotLimitsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | Contains the identifier of the directory to obtain the limits for. |

Response (`GetSnapshotLimitsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotLimits` | [SnapshotLimits](shapes-1.md#snapshotlimits) |  | A SnapshotLimits object that contains the manual snapshot limits for the specified directory. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `GetSnapshotLimits`, lines 7932-7945 of the model file, verbatim): To get snapshot limits

```json
          {
            "title": "To get snapshot limits",
            "documentation": "The following example obtains the manual snapshot limits for a specified directory.",
            "input": {
              "DirectoryId": "d-92654abfed"
            },
            "output": {
              "SnapshotLimits": {
                "ManualSnapshotsCurrentCount": 1,
                "ManualSnapshotsLimit": 5,
                "ManualSnapshotsLimitReached": false
              }
            }
          }
```

### `ListADAssessments`

- Retrieves a list of directory assessments for the specified directory or all assessments in your account. Use this operation to monitor assessment status and manage multiple assessments.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.ListADAssessments`
- CLI: `aws ds list-ad-assessments`
- boto3: `list_ad_assessments` (client `ds`)
- IAM actions: `ds:ListADAssessments`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Assessments`, pageSize `Limit`

Request (`ListADAssessmentsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which to list assessments. If not specified, all assessments in your account are returned. |
| `NextToken` | string | no |  | The pagination token from a previous request to ListADAssessments. Pass null if this is the first request. |
| `Limit` | integer | no | range 1..100 | The maximum number of assessment summaries to return. |

Response (`ListADAssessmentsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Assessments` | list<[AssessmentSummary](shapes-1.md#assessmentsummary)> |  | A list of assessment summaries containing basic information about each directory assessment. |
| `NextToken` | string |  | If not null, more results are available. Pass this value for the `NextToken` parameter in a subsequent request to retrieve the next set of items. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListCertificates`

- For the specified directory, lists all the certificates registered for a secure LDAP or client certificate authentication.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.ListCertificates`
- CLI: `aws ds list-certificates`
- boto3: `list_certificates` (client `ds`)
- IAM actions: `ds:ListCertificates`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `CertificatesInfo`, pageSize `Limit`

Request (`ListCertificatesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory. |
| `NextToken` | string | no |  | A token for requesting another page of certificates if the `NextToken` response element indicates that more certificates are available. Use the value of the returned `NextToken` element in your request until the token comes back as `null`. Pass `null` if this is the first call. |
| `Limit` | integer | no | range 1..50 | The number of items that should show up on one page |

Response (`ListCertificatesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `NextToken` | string |  | Indicates whether another page of certificates is available when the number of available certificates exceeds the page limit. |
| `CertificatesInfo` | list<[CertificateInfo](shapes-1.md#certificateinfo)> |  | A list of certificates with basic details including certificate ID, certificate common name, certificate state. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `ListIpRoutes`

- Lists the address blocks that you have added to a directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.ListIpRoutes`
- CLI: `aws ds list-ip-routes`
- boto3: `list_ip_routes` (client `ds`)
- IAM actions: `ds:ListIpRoutes`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `IpRoutesInfo`, pageSize `Limit`

Request (`ListIpRoutesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | Identifier (ID) of the directory for which you want to retrieve the IP addresses. |
| `NextToken` | string | no |  | The ListIpRoutes.NextToken value from a previous call to ListIpRoutes. Pass null if this is the first call. |
| `Limit` | integer | no | range 0.. | Maximum number of items to return. If this value is zero, the maximum number of items is specified by the limitations of the operation. |

Response (`ListIpRoutesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `IpRoutesInfo` | list<[IpRouteInfo](shapes-1.md#iprouteinfo)> |  | A list of IpRoutes. |
| `NextToken` | string |  | If not null, more results are available. Pass this value for the NextToken parameter in a subsequent call to ListIpRoutes to retrieve the next set of items. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `ListIpRoutes`, lines 8760-8778 of the model file, verbatim): To list IP routes

```json
          {
            "title": "To list IP routes",
            "documentation": "The following example lists the address blocks that have been added to a specified directory.",
            "input": {
              "DirectoryId": "d-92654abfed",
              "Limit": 0
            },
            "output": {
              "IpRoutesInfo": [
                {
                  "AddedDateTime": 1481577631.63,
                  "CidrIp": "12.12.12.12/32",
                  "Description": "example",
                  "DirectoryId": "d-92654abfed",
                  "IpRouteStatusMsg": "Added"
                }
              ]
            }
          }
```

### `ListLogSubscriptions`

- Lists the active log subscriptions for the Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.ListLogSubscriptions`
- CLI: `aws ds list-log-subscriptions`
- boto3: `list_log_subscriptions` (client `ds`)
- IAM actions: `ds:ListLogSubscriptions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LogSubscriptions`, pageSize `Limit`

Request (`ListLogSubscriptionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | If a DirectoryID is provided, lists only the log subscription associated with that directory. If no DirectoryId is provided, lists all log subscriptions associated with your Amazon Web Services account. If there are no log subscriptions for the Amazon Web Services account or the directory, an empty list will be returned. |
| `NextToken` | string | no |  | The token for the next set of items to return. |
| `Limit` | integer | no | range 0.. | The maximum number of items returned. |

Response (`ListLogSubscriptionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LogSubscriptions` | list<[LogSubscription](shapes-1.md#logsubscription)> |  | A list of active LogSubscription objects for calling the Amazon Web Services account. |
| `NextToken` | string |  | The token for the next set of items to return. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ServiceException`](shapes-1.md#serviceexception)

### `ListSchemaExtensions`

- Lists all schema extensions applied to a Microsoft AD Directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.ListSchemaExtensions`
- CLI: `aws ds list-schema-extensions`
- boto3: `list_schema_extensions` (client `ds`)
- IAM actions: `ds:ListSchemaExtensions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SchemaExtensionsInfo`, pageSize `Limit`

Request (`ListSchemaExtensionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory from which to retrieve the schema extension information. |
| `NextToken` | string | no |  | The `ListSchemaExtensions.NextToken` value from a previous call to `ListSchemaExtensions`. Pass null if this is the first call. |
| `Limit` | integer | no | range 0.. | The maximum number of items to return. |

Response (`ListSchemaExtensionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SchemaExtensionsInfo` | list<[SchemaExtensionInfo](shapes-1.md#schemaextensioninfo)> |  | Information about the schema extensions applied to the directory. |
| `NextToken` | string |  | If not null, more results are available. Pass this value for the `NextToken` parameter in a subsequent call to `ListSchemaExtensions` to retrieve the next set of items. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `ListSchemaExtensions`, lines 8938-8958 of the model file, verbatim): To list schema extensions

```json
          {
            "title": "To list schema extensions",
            "documentation": "The following example lists all schema extensions applied to a specified Microsoft AD Directory.",
            "input": {
              "DirectoryId": "d-92654abfed",
              "Limit": 0
            },
            "output": {
              "SchemaExtensionsInfo": [
                {
                  "Description": "example text",
                  "DirectoryId": "d-92654abfed",
                  "EndDateTime": 1481586088.301,
                  "SchemaExtensionId": "e-926731d2a0",
                  "SchemaExtensionStatus": "Cancelled",
                  "SchemaExtensionStatusReason": "Cancellation is complete. No schema updates were applied to your directory.",
                  "StartDateTime": 1481584463.548
                }
              ]
            }
          }
```

### `ListTagsForResource`

- Lists all tags on a directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.ListTagsForResource`
- CLI: `aws ds list-tags-for-resource`
- boto3: `list_tags_for_resource` (client `ds`)
- IAM actions: `ds:ListTagsForResource`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Tags`, pageSize `Limit`

Request (`ListTagsForResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | pattern `^[d]-[0-9a-f]{10}$` | Identifier (ID) of the directory for which you want to retrieve tags. |
| `NextToken` | string | no |  | Reserved for future use. |
| `Limit` | integer | no | range 0.. | Reserved for future use. |

Response (`ListTagsForResourceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Tags` | list<[Tag](shapes-1.md#tag)> |  | List of tags returned by the ListTagsForResource operation. |
| `NextToken` | string |  | Reserved for future use. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `ListTagsForResource`, lines 9043-9058 of the model file, verbatim): To list tags for a directory

```json
          {
            "title": "To list tags for a directory",
            "documentation": "The following example lists all tags associated with a specified directory.",
            "input": {
              "ResourceId": "d-92654abfed",
              "Limit": 0
            },
            "output": {
              "Tags": [
                {
                  "Key": "environment",
                  "Value": "production"
                }
              ]
            }
          }
```

### `RegisterCertificate`

- Registers a certificate for a secure LDAP or client certificate authentication.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.RegisterCertificate`
- CLI: `aws ds register-certificate`
- boto3: `register_certificate` (client `ds`)
- IAM actions: `ds:RegisterCertificate`

Request (`RegisterCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory. |
| `CertificateData` | string | yes | length 1..8192 | The certificate PEM string that needs to be registered. |
| `Type` | [CertificateType](shapes-1.md#certificatetype) | no |  | The function that the registered certificate performs. Valid values include `ClientLDAPS` or `ClientCertAuth`. The default value is `ClientLDAPS`. |
| `ClientCertAuthSettings` | [ClientCertAuthSettings](shapes-1.md#clientcertauthsettings) | no |  | A `ClientCertAuthSettings` object that contains client certificate authentication settings. |

Response (`RegisterCertificateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CertificateId` | string | pattern `^c-[0-9a-f]{10}$` | The identifier of the certificate. |

Errors: [`CertificateAlreadyExistsException`](shapes-1.md#certificatealreadyexistsexception), [`CertificateLimitExceededException`](shapes-1.md#certificatelimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InvalidCertificateException`](shapes-1.md#invalidcertificateexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `RegisterEventTopic`

- Associates a directory with an Amazon SNS topic. This establishes the directory as a publisher to the specified Amazon SNS topic. You can then receive email or text (SMS) messages when the status of your directory changes. You get notified if your directory goes from an Active status to an Impaired or Inoperable status. You also receive a notification when the directory returns to an Active status.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.RegisterEventTopic`
- CLI: `aws ds register-event-topic`
- boto3: `register_event_topic` (client `ds`)
- IAM actions: `ds:RegisterEventTopic`

Request (`RegisterEventTopicRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The Directory ID that will publish status messages to the Amazon SNS topic. |
| `TopicName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_-]+$` | The Amazon SNS topic name to which the directory will publish status messages. This Amazon SNS topic must be in the same region as the specified Directory ID. |

Response (`RegisterEventTopicResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `RegisterEventTopic`, lines 9781-9789 of the model file, verbatim): To register an event topic

```json
          {
            "title": "To register an event topic",
            "documentation": "The following example associates a directory with an SNS topic.",
            "input": {
              "DirectoryId": "d-92654abfed",
              "TopicName": "snstopicexample"
            },
            "output": {}
          }
```

### `RejectSharedDirectory`

- Rejects a directory sharing request that was sent from the directory owner account.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.RejectSharedDirectory`
- CLI: `aws ds reject-shared-directory`
- boto3: `reject_shared_directory` (client `ds`)
- IAM actions: `ds:RejectSharedDirectory`

Request (`RejectSharedDirectoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SharedDirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | Identifier of the shared directory in the directory consumer account. This identifier is different for each directory owner account. |

Response (`RejectSharedDirectoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SharedDirectoryId` | string | pattern `^d-[0-9a-f]{10}$` | Identifier of the shared directory in the directory consumer account. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryAlreadySharedException`](shapes-1.md#directoryalreadysharedexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

### `RemoveIpRoutes`

- Removes IP address blocks from a directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.RemoveIpRoutes`
- CLI: `aws ds remove-ip-routes`
- boto3: `remove_ip_routes` (client `ds`)
- IAM actions: `ds:RemoveIpRoutes`

Request (`RemoveIpRoutesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | Identifier (ID) of the directory from which you want to remove the IP addresses. |
| `CidrIps` | list<string> | no | model default `[]` | IP address blocks that you want to remove. |
| `CidrIpv6s` | list<string> | no |  | IPv6 address blocks that you want to remove. |

Response (`RemoveIpRoutesResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `RemoveIpRoutes`, lines 9926-9936 of the model file, verbatim): To remove IP routes

```json
          {
            "title": "To remove IP routes",
            "documentation": "The following example removes IP address blocks from a specified directory.",
            "input": {
              "DirectoryId": "d-92654abfed",
              "CidrIps": [
                "12.12.12.12/32"
              ]
            },
            "output": {}
          }
```

### `RemoveRegion`

- Stops all replication and removes the domain controllers from the specified Region. You cannot remove the primary Region with this operation. Instead, use the `DeleteDirectory` API.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.RemoveRegion`
- CLI: `aws ds remove-region`
- boto3: `remove_region` (client `ds`)
- IAM actions: `ds:RemoveRegion`

Request (`RemoveRegionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which you want to remove Region replication. |

Response (`RemoveRegionResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `RemoveTagsFromResource`

- Removes tags from a directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.RemoveTagsFromResource`
- CLI: `aws ds remove-tags-from-resource`
- boto3: `remove_tags_from_resource` (client `ds`)
- IAM actions: `ds:RemoveTagsFromResource`

Request (`RemoveTagsFromResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | pattern `^[d]-[0-9a-f]{10}$` | Identifier (ID) of the directory from which to remove the tag. |
| `TagKeys` | list<string> | yes |  | The tag key (name) of the tag to be removed. |

Response (`RemoveTagsFromResourceResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `RemoveTagsFromResource`, lines 10055-10065 of the model file, verbatim): To remove tags from a directory

```json
          {
            "title": "To remove tags from a directory",
            "documentation": "The following example removes a tag from a specified directory.",
            "input": {
              "ResourceId": "d-92654abfed",
              "TagKeys": [
                "environment"
              ]
            },
            "output": {}
          }
```

### `ResetUserPassword`

- Resets the password for any user in your Managed Microsoft AD or Simple AD directory. Disabled users will become enabled and can be authenticated following the API call.<br>You can reset the password for any user in your directory with the following exceptions:<br>- For Simple AD, you cannot reset the password for any user that is a member of either the Domain Admins or Enterprise Admins group except for the administrator user.<br>- For Managed Microsoft AD, you can only reset the password for a user that is in an OU based off of the NetBIOS name that you typed when you created your directory. For example, you cannot reset the password for a user in the Amazon Web Services Reserved OU. For more information about the OU structure for an Managed Microsoft AD directory, see [What Gets Created](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/ms_ad_getting_started_what_gets_created.html) in the Directory Service Administration Guide.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.ResetUserPassword`
- CLI: `aws ds reset-user-password`
- boto3: `reset_user_password` (client `ds`)
- IAM actions: `ds:ResetUserPassword`

Request (`ResetUserPasswordRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | Identifier of the Managed Microsoft AD or Simple AD directory in which the user resides. |
| `UserName` | string | yes | length 1..64; pattern `^(?!.*\\\|.*"\|.*\/\|.*\[\|.*\]\|.*:\|.*;\|.*\\|\|.*=\|.*,\|.*\+\|.*\*\|.*\?\|.*<\|.*>\|.*@).*$` | The user name of the user whose password will be reset. |
| `NewPassword` | string | yes | length 1..127; sensitive | The new password that will be reset. |

Response (`ResetUserPasswordResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidPasswordException`](shapes-1.md#invalidpasswordexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception), [`UserDoesNotExistException`](shapes-1.md#userdoesnotexistexception)

### `RestoreFromSnapshot`

- Restores a directory using an existing directory snapshot.<br>When you restore a directory from a snapshot, any changes made to the directory after the snapshot date are overwritten.<br>This action returns as soon as the restore operation is initiated. You can monitor the progress of the restore operation by calling the DescribeDirectories operation with the directory identifier. When the DirectoryDescription.Stage value changes to `Active`, the restore operation is complete.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.RestoreFromSnapshot`
- CLI: `aws ds restore-from-snapshot`
- boto3: `restore_from_snapshot` (client `ds`)
- IAM actions: `ds:RestoreFromSnapshot`

Request (`RestoreFromSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | yes | pattern `^s-[0-9a-f]{10}$` | The identifier of the snapshot to restore from. |

Response (`RestoreFromSnapshotResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `RestoreFromSnapshot`, lines 10218-10225 of the model file, verbatim): To restore a snapshot

```json
          {
            "title": "To restore a snapshot",
            "documentation": "The following example restores a directory using an existing directory snapshot.",
            "input": {
              "SnapshotId": "s-9267f6da4e"
            },
            "output": {}
          }
```

### `ShareDirectory`

- Shares a specified directory (`DirectoryId`) in your Amazon Web Services account (directory owner) with another Amazon Web Services account (directory consumer). With this operation you can use your directory from any Amazon Web Services account and from any Amazon VPC within an Amazon Web Services Region.<br>When you share your Managed Microsoft AD directory, Directory Service creates a shared directory in the directory consumer account. This shared directory contains the metadata to provide access to the directory within the directory owner account. The shared directory is visible in all VPCs in the directory consumer account.<br>The `ShareMethod` parameter determines whether the specified directory can be shared between Amazon Web Services accounts inside the same Amazon Web Services organization (`ORGANIZATIONS`). It also determines whether you can share the directory with any other Amazon Web Services account either inside or outside of the organization (`HANDSHAKE`).<br>The `ShareNotes` parameter is only used when `HANDSHAKE` is called, which sends a directory sharing request to the directory consumer.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.ShareDirectory`
- CLI: `aws ds share-directory`
- boto3: `share_directory` (client `ds`)
- IAM actions: `ds:ShareDirectory`

Request (`ShareDirectoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | Identifier of the Managed Microsoft AD directory that you want to share with other Amazon Web Services accounts. |
| `ShareNotes` | string | no | length 0..1024; sensitive | A directory share request that is sent by the directory owner to the directory consumer. The request includes a typed message to help the directory consumer administrator determine whether to approve or reject the share invitation. |
| `ShareTarget` | [ShareTarget](shapes-1.md#sharetarget) | yes |  | Identifier for the directory consumer account with whom the directory is to be shared. |
| `ShareMethod` | [ShareMethod](shapes-1.md#sharemethod) | yes |  | The method used when sharing a directory to determine whether the directory should be shared within your Amazon Web Services organization (`ORGANIZATIONS`) or with any Amazon Web Services account by sending a directory sharing request (`HANDSHAKE`). |

Response (`ShareDirectoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SharedDirectoryId` | string | pattern `^d-[0-9a-f]{10}$` | Identifier of the directory that is stored in the directory consumer account that is shared from the specified directory (`DirectoryId`). |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryAlreadySharedException`](shapes-1.md#directoryalreadysharedexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`InvalidTargetException`](shapes-1.md#invalidtargetexception), [`OrganizationsException`](shapes-1.md#organizationsexception), [`ServiceException`](shapes-1.md#serviceexception), [`ShareLimitExceededException`](shapes-1.md#sharelimitexceededexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `StartADAssessment`

- Initiates a directory assessment to validate your self-managed AD environment for hybrid domain join. The assessment checks compatibility and connectivity of the self-managed AD environment.<br>A directory assessment is automatically created when you create a hybrid directory. There are two types of assessments: `CUSTOMER` and `SYSTEM`. Your Amazon Web Services account has a limit of 100 `CUSTOMER` directory assessments.<br>The assessment process typically takes 30 minutes or more to complete. The assessment process is asynchronous and you can monitor it with `DescribeADAssessment`.<br>The `InstanceIds` must have a one-to-one correspondence with `CustomerDnsIps`, meaning that if the IP address for instance i-10243410 is 10.24.34.100 and the IP address for instance i-10243420 is 10.24.34.200, then the input arrays must maintain the same order relationship, either [10.24.34.100, 10.24.34.200] paired with [i-10243410, i-10243420] or [10.24.34.200, 10.24.34.100] paired with [i-10243420, i-10243410].<br>Note: You must provide exactly one `DirectoryId` or `AssessmentConfiguration`.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.StartADAssessment`
- CLI: `aws ds start-ad-assessment`
- boto3: `start_ad_assessment` (client `ds`)
- IAM actions: `ds:StartADAssessment`

Request (`StartADAssessmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssessmentConfiguration` | [AssessmentConfiguration](shapes-1.md#assessmentconfiguration) | no |  | Configuration parameters for the directory assessment, including DNS server information, domain name, Amazon VPC subnet, and Amazon Web Services System Manager managed node details. |
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which to perform the assessment. This should be an existing directory. If the assessment is not for an existing directory, this parameter should be omitted. |

Response (`StartADAssessmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssessmentId` | string | pattern `^da-[0-9a-f]{18}$` | The unique identifier of the newly started directory assessment. Use this identifier to monitor assessment progress and retrieve results. |

Errors: [`ADAssessmentLimitExceededException`](shapes-1.md#adassessmentlimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `StartSchemaExtension`

- Applies a schema extension to a Microsoft AD directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.StartSchemaExtension`
- CLI: `aws ds start-schema-extension`
- boto3: `start_schema_extension` (client `ds`)
- IAM actions: `ds:StartSchemaExtension`

Request (`StartSchemaExtensionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which the schema extension will be applied to. |
| `CreateSnapshotBeforeSchemaExtension` | boolean | yes | model default `false` | If true, creates a snapshot of the directory before applying the schema extension. |
| `LdifContent` | string | yes | length 1..500000 | The LDIF file represented as a string. To construct the LdifContent string, precede each line as it would be formatted in an ldif file with \n. See the example request below for more details. The file size can be no larger than 1MB. |
| `Description` | string | yes | length 0..128; pattern `^([a-zA-Z0-9_])[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | A description of the schema extension. |

Response (`StartSchemaExtensionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SchemaExtensionId` | string | pattern `^e-[0-9a-f]{10}$` | The identifier of the schema extension that will be applied. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`SnapshotLimitExceededException`](shapes-1.md#snapshotlimitexceededexception)

Example from the model (`smithy.api#examples` of `StartSchemaExtension`, lines 11109-11121 of the model file, verbatim): To start a schema extension

```json
          {
            "title": "To start a schema extension",
            "documentation": "The following example applies a schema extension to a specified Microsoft AD directory.",
            "input": {
              "CreateSnapshotBeforeSchemaExtension": true,
              "DirectoryId": "d-92654abfed",
              "LdifContent": "dn: CN=User,CN=Schema,CN=Configuration,DC=sales,DC=example,DC=com\nchangetype: modify\nadd: mayContain\nmayContain: drink\n-\n\nDN:\nchangetype: modify\nreplace: schemaupdatenow\nschemaupdatenow: 1\n-",
              "Description": "Adds maycontain attribute to user class. Precede each line as it would be formatted in an ldif file."
            },
            "output": {
              "SchemaExtensionId": "e-926731dc50"
            }
          }
```

### `UnshareDirectory`

- Stops the directory sharing between the directory owner and consumer accounts.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.UnshareDirectory`
- CLI: `aws ds unshare-directory`
- boto3: `unshare_directory` (client `ds`)
- IAM actions: `ds:UnshareDirectory`

Request (`UnshareDirectoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the Managed Microsoft AD directory that you want to stop sharing. |
| `UnshareTarget` | [UnshareTarget](shapes-1.md#unsharetarget) | yes |  | Identifier for the directory consumer account with whom the directory has to be unshared. |

Response (`UnshareDirectoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SharedDirectoryId` | string | pattern `^d-[0-9a-f]{10}$` | Identifier of the directory stored in the directory consumer account that is to be unshared from the specified directory (`DirectoryId`). |

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryNotSharedException`](shapes-1.md#directorynotsharedexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidTargetException`](shapes-1.md#invalidtargetexception), [`ServiceException`](shapes-1.md#serviceexception)

### `UpdateConditionalForwarder`

- Updates a conditional forwarder that has been set up for your Amazon Web Services directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.UpdateConditionalForwarder`
- CLI: `aws ds update-conditional-forwarder`
- boto3: `update_conditional_forwarder` (client `ds`)
- IAM actions: `ds:UpdateConditionalForwarder`

Request (`UpdateConditionalForwarderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The directory ID of the Amazon Web Services directory for which to update the conditional forwarder. |
| `RemoteDomainName` | string | yes | length 0..1024; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The fully qualified domain name (FQDN) of the remote domain with which you will set up a trust relationship. |
| `DnsIpAddrs` | list<string> | no | model default `[]` | The updated IP addresses of the remote DNS server associated with the conditional forwarder. |
| `DnsIpv6Addrs` | list<string> | no |  | The updated IPv6 addresses of the remote DNS server associated with the conditional forwarder. |

Response (`UpdateConditionalForwarderResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `UpdateConditionalForwarder`, lines 11705-11716 of the model file, verbatim): To update a conditional forwarder

```json
          {
            "title": "To update a conditional forwarder",
            "documentation": "The following example updates a conditional forwarder for a specified directory.",
            "input": {
              "DirectoryId": "d-92654abfed",
              "RemoteDomainName": "sales.example.com",
              "DnsIpAddrs": [
                "172.168.101.11"
              ]
            },
            "output": {}
          }
```

### `UpdateDirectorySetup`

- Updates directory configuration for the specified update type.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.UpdateDirectorySetup`
- CLI: `aws ds update-directory-setup`
- boto3: `update_directory_setup` (client `ds`)
- IAM actions: `ds:UpdateDirectorySetup`

Request (`UpdateDirectorySetupRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory to update. |
| `UpdateType` | [UpdateType](shapes-1.md#updatetype) | yes |  | The type of update to perform on the directory. |
| `OSUpdateSettings` | [OSUpdateSettings](shapes-1.md#osupdatesettings) | no |  | Operating system configuration to apply during the directory update operation. |
| `DirectorySizeUpdateSettings` | [DirectorySizeUpdateSettings](shapes-1.md#directorysizeupdatesettings) | no |  | Directory size configuration to apply during the update operation. |
| `NetworkUpdateSettings` | [NetworkUpdateSettings](shapes-1.md#networkupdatesettings) | no |  | Network configuration to apply during the directory update operation. |
| `CreateSnapshotBeforeUpdate` | boolean | no |  | Specifies whether to create a directory snapshot before performing the update. |

Response (`UpdateDirectorySetupResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`DirectoryInDesiredStateException`](shapes-1.md#directoryindesiredstateexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`SnapshotLimitExceededException`](shapes-1.md#snapshotlimitexceededexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `UpdateHybridAD`

- Updates the configuration of an existing hybrid directory. You can recover hybrid directory administrator account or modify self-managed instance settings.<br>Updates are applied asynchronously. Use DescribeHybridADUpdate to monitor the progress of configuration changes.<br>The `InstanceIds` must have a one-to-one correspondence with `CustomerDnsIps`, meaning that if the IP address for instance i-10243410 is 10.24.34.100 and the IP address for instance i-10243420 is 10.24.34.200, then the input arrays must maintain the same order relationship, either [10.24.34.100, 10.24.34.200] paired with [i-10243410, i-10243420] or [10.24.34.200, 10.24.34.100] paired with [i-10243420, i-10243410].<br>Note:<br>You must provide at least one update to UpdateHybridADRequest$HybridAdministratorAccountUpdate or UpdateHybridADRequest$SelfManagedInstancesSettings.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.UpdateHybridAD`
- CLI: `aws ds update-hybrid-ad`
- boto3: `update_hybrid_ad` (client `ds`)
- IAM actions: `ds:UpdateHybridAD`

Request (`UpdateHybridADRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the hybrid directory to update. |
| `HybridAdministratorAccountUpdate` | [HybridAdministratorAccountUpdate](shapes-1.md#hybridadministratoraccountupdate) | no |  | We create a hybrid directory administrator account when we create a hybrid directory. Use `HybridAdministratorAccountUpdate` to recover the hybrid directory administrator account if you have deleted it.<br>To recover your hybrid directory administrator account, we need temporary access to a user in your self-managed AD with administrator permissions in the form of a secret from Amazon Web Services Secrets Manager. We use these credentials once during recovery and don't store them.<br>If your hybrid directory administrator account exists, then you don’t need to use `HybridAdministratorAccountUpdate`, even if you have updated your self-managed AD administrator user. |
| `SelfManagedInstancesSettings` | [HybridCustomerInstancesSettings](shapes-1.md#hybridcustomerinstancessettings) | no |  | Updates to the self-managed AD configuration, including DNS server IP addresses and Amazon Web Services System Manager managed node identifiers. |

Response (`UpdateHybridADResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DirectoryId` | string | pattern `^d-[0-9a-f]{10}$` | The identifier of the updated hybrid directory. |
| `AssessmentId` | string | pattern `^da-[0-9a-f]{18}$` | The identifier of the assessment performed to validate the update configuration. This assessment ensures the updated settings are compatible with your environment. |

Errors: [`ADAssessmentLimitExceededException`](shapes-1.md#adassessmentlimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `UpdateNumberOfDomainControllers`

- Adds or removes domain controllers to or from the directory. Based on the difference between current value and new value (provided through this API call), domain controllers will be added or removed. It may take up to 45 minutes for any new domain controllers to become fully active once the requested number of domain controllers is updated. During this time, you cannot make another update request.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.UpdateNumberOfDomainControllers`
- CLI: `aws ds update-number-of-domain-controllers`
- boto3: `update_number_of_domain_controllers` (client `ds`)
- IAM actions: `ds:UpdateNumberOfDomainControllers`

Request (`UpdateNumberOfDomainControllersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | Identifier of the directory to which the domain controllers will be added or removed. |
| `DesiredNumber` | integer | yes | range 2.. | The number of domain controllers desired in the directory. |

Response (`UpdateNumberOfDomainControllersResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`DomainControllerLimitExceededException`](shapes-1.md#domaincontrollerlimitexceededexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `UpdateRadius`

- Updates the Remote Authentication Dial In User Service (RADIUS) server information for an AD Connector or Microsoft AD directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.UpdateRadius`
- CLI: `aws ds update-radius`
- boto3: `update_radius` (client `ds`)
- IAM actions: `ds:UpdateRadius`

Request (`UpdateRadiusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which to update the RADIUS server information. |
| `RadiusSettings` | [RadiusSettings](shapes-1.md#radiussettings) | yes |  | A RadiusSettings object that contains information about the RADIUS server. |

Response (`UpdateRadiusResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

### `UpdateSettings`

- Updates the configurable settings for the specified directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.UpdateSettings`
- CLI: `aws ds update-settings`
- boto3: `update_settings` (client `ds`)
- IAM actions: `ds:UpdateSettings`

Request (`UpdateSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which to update settings. |
| `Settings` | list<[Setting](shapes-1.md#setting)> | yes |  | The list of Setting objects. |

Response (`UpdateSettingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DirectoryId` | string | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`IncompatibleSettingsException`](shapes-1.md#incompatiblesettingsexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception), [`UnsupportedSettingsException`](shapes-1.md#unsupportedsettingsexception)

### `UpdateTrust`

- Updates the trust that has been set up between your Managed Microsoft AD directory and an self-managed Active Directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.UpdateTrust`
- CLI: `aws ds update-trust`
- boto3: `update_trust` (client `ds`)
- IAM actions: `ds:UpdateTrust`

Request (`UpdateTrustRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustId` | string | yes | pattern `^t-[0-9a-f]{10}$` | Identifier of the trust relationship. |
| `SelectiveAuth` | [SelectiveAuth](shapes-1.md#selectiveauth) | no |  | Updates selective authentication for the trust. |

Response (`UpdateTrustResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RequestId` | string | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |
| `TrustId` | string | pattern `^t-[0-9a-f]{10}$` | Identifier of the trust relationship. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

### `VerifyTrust`

- Directory Service for Microsoft Active Directory allows you to configure and verify trust relationships.<br>This action verifies a trust relationship between your Managed Microsoft AD directory and an external domain.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.VerifyTrust`
- CLI: `aws ds verify-trust`
- boto3: `verify_trust` (client `ds`)
- IAM actions: `ds:VerifyTrust`

Request (`VerifyTrustRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustId` | string | yes | pattern `^t-[0-9a-f]{10}$` | The unique Trust ID of the trust relationship to verify. |

Response (`VerifyTrustResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrustId` | string | pattern `^t-[0-9a-f]{10}$` | The unique Trust ID of the trust relationship that was verified. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `VerifyTrust`, lines 12413-12422 of the model file, verbatim): To verify a trust

```json
          {
            "title": "To verify a trust",
            "documentation": "The following example verifies a trust relationship between your Microsoft AD in the AWS cloud and an external domain.",
            "input": {
              "TrustId": "t-9267353df0"
            },
            "output": {
              "TrustId": "t-9267353df0"
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/directory-service/service/2015-04-16/directory-service-2015-04-16.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ds/2015-04-16/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 3 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ds/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
