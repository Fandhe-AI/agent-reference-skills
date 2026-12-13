---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/directory-service/service/2015-04-16/directory-service-2015-04-16.json
---

# AWS Directory Service operations (directory-service) (part 1/2)

## Signature / Usage

Operations of `directory-service` (sdkId `Directory Service`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `AcceptSharedDirectory`

- Accepts a directory sharing request that was sent from the directory owner account.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.AcceptSharedDirectory`
- CLI: `aws ds accept-shared-directory`
- boto3: `accept_shared_directory` (client `ds`)
- IAM actions: `ds:AcceptSharedDirectory`

Request (`AcceptSharedDirectoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SharedDirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | Identifier of the shared directory in the directory consumer account. This identifier is different for each directory owner account. |

Response (`AcceptSharedDirectoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SharedDirectory` | [SharedDirectory](shapes-1.md#shareddirectory) |  | The shared directory in the directory consumer account. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryAlreadySharedException`](shapes-1.md#directoryalreadysharedexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

### `AddIpRoutes`

- If the DNS server for your self-managed domain uses a publicly addressable IP address, you must add a CIDR address block to correctly route traffic to and from your Microsoft AD on Amazon Web Services. AddIpRoutes adds this address block. You can also use AddIpRoutes to facilitate routing traffic that uses public IP ranges from your Microsoft AD on Amazon Web Services to a peer VPC.<br>Before you call AddIpRoutes, ensure that all of the required permissions have been explicitly granted through a policy. For details about what permissions are required to run the AddIpRoutes operation, see [Directory Service API Permissions: Actions, Resources, and Conditions Reference](http://docs.aws.amazon.com/directoryservice/latest/admin-guide/UsingWithDS_IAM_ResourcePermissions.html).
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.AddIpRoutes`
- CLI: `aws ds add-ip-routes`
- boto3: `add_ip_routes` (client `ds`)
- IAM actions: `ds:AddIpRoutes`

Request (`AddIpRoutesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | Identifier (ID) of the directory to which to add the address block. |
| `IpRoutes` | list<[IpRoute](shapes-1.md#iproute)> | yes |  | IP address blocks, using CIDR format, of the traffic to route. This is often the IP address block of the DNS server used for your self-managed domain. |
| `UpdateSecurityGroupForDirectoryControllers` | boolean | no | model default `false` | If set to true, updates the inbound and outbound rules of the security group that has the description: "Amazon Web Services created security group for directory ID directory controllers." Following are the new rules:<br>Inbound:<br>- Type: Custom UDP Rule, Protocol: UDP, Range: 88, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: Custom UDP Rule, Protocol: UDP, Range: 123, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: Custom UDP Rule, Protocol: UDP, Range: 138, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: Custom UDP Rule, Protocol: UDP, Range: 389, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: Custom UDP Rule, Protocol: UDP, Range: 464, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: Custom UDP Rule, Protocol: UDP, Range: 445, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: Custom TCP Rule, Protocol: TCP, Range: 88, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: Custom TCP Rule, Protocol: TCP, Range: 135, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: Custom TCP Rule, Protocol: TCP, Range: 445, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: Custom TCP Rule, Protocol: TCP, Range: 464, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: Custom TCP Rule, Protocol: TCP, Range: 636, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: Custom TCP Rule, Protocol: TCP, Range: 1024-65535, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: Custom TCP Rule, Protocol: TCP, Range: 3268-33269, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: DNS (UDP), Protocol: UDP, Range: 53, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: DNS (TCP), Protocol: TCP, Range: 53, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: LDAP, Protocol: TCP, Range: 389, Source: Managed Microsoft AD VPC IPv4 CIDR<br>- Type: All ICMP, Protocol: All, Range: N/A, Source: Managed Microsoft AD VPC IPv4 CIDR<br>Outbound:<br>- Type: All traffic, Protocol: All, Range: All, Destination: 0.0.0.0/0<br>These security rules impact an internal network interface that is not exposed publicly. |

Response (`AddIpRoutesResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`IpRouteLimitExceededException`](shapes-1.md#iproutelimitexceededexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `AddIpRoutes`, lines 163-176 of the model file, verbatim): To add a CIDR address block that routes traffic for Microsoft AD

```json
          {
            "title": "To add a CIDR address block that routes traffic for Microsoft AD",
            "documentation": "The following example adds a CIDR address block to correctly route traffic to and from your Microsoft AD on AWS.",
            "input": {
              "DirectoryId": "d-92654abfed",
              "IpRoutes": [
                {
                  "Description": "my IpRoute",
                  "CidrIp": "12.12.12.12/32"
                }
              ]
            },
            "output": {}
          }
```

### `AddRegion`

- Adds two domain controllers in the specified Region for the specified directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.AddRegion`
- CLI: `aws ds add-region`
- boto3: `add_region` (client `ds`)
- IAM actions: `ds:AddRegion`

Request (`AddRegionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory to which you want to add Region replication. |
| `RegionName` | string | yes | length 8..32 | The name of the Region where you want to add domain controllers for replication. For example, `us-east-1`. |
| `VPCSettings` | [DirectoryVpcSettings](shapes-1.md#directoryvpcsettings) | yes |  |  |

Response (`AddRegionResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryAlreadyInRegionException`](shapes-1.md#directoryalreadyinregionexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`RegionLimitExceededException`](shapes-1.md#regionlimitexceededexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `AddTagsToResource`

- Adds or overwrites one or more tags for the specified directory. Each directory can have a maximum of 50 tags. Each tag consists of a key and optional value. Tag keys must be unique to each resource.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.AddTagsToResource`
- CLI: `aws ds add-tags-to-resource`
- boto3: `add_tags_to_resource` (client `ds`)
- IAM actions: `ds:AddTagsToResource`

Request (`AddTagsToResourceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ResourceId` | string | yes | pattern `^[d]-[0-9a-f]{10}$` | Identifier (ID) for the directory to which to add the tag. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | yes |  | The tags to be assigned to the directory. |

Response (`AddTagsToResourceResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`TagLimitExceededException`](shapes-1.md#taglimitexceededexception)

Example from the model (`smithy.api#examples` of `AddTagsToResource`, lines 323-336 of the model file, verbatim): To add tags to a directory

```json
          {
            "title": "To add tags to a directory",
            "documentation": "The following example adds or overwrites one or more tags for the specified directory.",
            "input": {
              "ResourceId": "d-92654abfed",
              "Tags": [
                {
                  "Key": "environment",
                  "Value": "production"
                }
              ]
            },
            "output": {}
          }
```

### `CancelSchemaExtension`

- Cancels an in-progress schema extension to a Microsoft AD directory. Once a schema extension has started replicating to all domain controllers, the task can no longer be canceled. A schema extension can be canceled during any of the following states; `Initializing`, `CreatingSnapshot`, and `UpdatingSchema`.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.CancelSchemaExtension`
- CLI: `aws ds cancel-schema-extension`
- boto3: `cancel_schema_extension` (client `ds`)
- IAM actions: `ds:CancelSchemaExtension`

Request (`CancelSchemaExtensionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory whose schema extension will be canceled. |
| `SchemaExtensionId` | string | yes | pattern `^e-[0-9a-f]{10}$` | The identifier of the schema extension that will be canceled. |

Response (`CancelSchemaExtensionResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `CancelSchemaExtension`, lines 873-881 of the model file, verbatim): To cancel a Microsoft AD schema extension that is in progress

```json
          {
            "title": "To cancel a Microsoft AD schema extension that is in progress",
            "documentation": "The following example cancels an in-progress schema extension to a Microsoft AD directory.",
            "input": {
              "DirectoryId": "d-92654abfed",
              "SchemaExtensionId": "e-926731d2a0"
            },
            "output": {}
          }
```

### `ConnectDirectory`

- Creates an AD Connector to connect to a self-managed directory.<br>Before you call `ConnectDirectory`, ensure that all of the required permissions have been explicitly granted through a policy. For details about what permissions are required to run the `ConnectDirectory` operation, see [Directory Service API Permissions: Actions, Resources, and Conditions Reference](http://docs.aws.amazon.com/directoryservice/latest/admin-guide/UsingWithDS_IAM_ResourcePermissions.html).
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.ConnectDirectory`
- CLI: `aws ds connect-directory`
- boto3: `connect_directory` (client `ds`)
- IAM actions: `ds:AddTagsToResource`, `ds:ConnectDirectory`

Request (`ConnectDirectoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+$` | The fully qualified name of your self-managed directory, such as `corp.example.com`. |
| `ShortName` | string | no | pattern `^[^\\/:*?"<>\|.]+[^\\/:*?"<>\|]*$` | The NetBIOS name of your self-managed directory, such as `CORP`. |
| `Password` | string | yes | length 1..128; sensitive | The password for your self-managed user account. |
| `Description` | string | no | length 0..128; pattern `^([a-zA-Z0-9_])[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | A description for the directory. |
| `Size` | [DirectorySize](shapes-1.md#directorysize) | yes |  | The size of the directory. |
| `ConnectSettings` | [DirectoryConnectSettings](shapes-1.md#directoryconnectsettings) | yes |  | A DirectoryConnectSettings object that contains additional information for the operation. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to AD Connector. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The network type for your directory. The default value is `IPv4` or `IPv6` based on the provided subnet capabilities. |

Response (`ConnectDirectoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DirectoryId` | string | pattern `^d-[0-9a-f]{10}$` | The identifier of the new directory. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryLimitExceededException`](shapes-1.md#directorylimitexceededexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

### `CreateAlias`

- Creates an alias for a directory and assigns the alias to the directory. The alias is used to construct the access URL for the directory, such as `http://<alias>.awsapps.com`.<br>Important:<br>After an alias has been created, it cannot be deleted or reused, so this operation should only be used when absolutely necessary.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.CreateAlias`
- CLI: `aws ds create-alias`
- boto3: `create_alias` (client `ds`)
- IAM actions: `ds:CreateAlias`

Request (`CreateAliasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which to create the alias. |
| `Alias` | string | yes | length 1..62; pattern `^(?!D-\|d-)([\da-zA-Z]+)([-]*[\da-zA-Z])*$` | The requested alias.<br>The alias must be unique amongst all aliases in Amazon Web Services. This operation throws an `EntityAlreadyExistsException` error if the alias already exists. |

Response (`CreateAliasResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DirectoryId` | string | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory. |
| `Alias` | string | length 1..62; pattern `^(?!D-\|d-)([\da-zA-Z]+)([-]*[\da-zA-Z])*$` | The alias for the directory. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `CreateAlias`, lines 1541-1552 of the model file, verbatim): To create an alias for a directory

```json
          {
            "title": "To create an alias for a directory",
            "documentation": "The following example creates an alias for a directory.",
            "input": {
              "DirectoryId": "d-92654abfed",
              "Alias": "salesorg"
            },
            "output": {
              "DirectoryId": "d-92654abfed",
              "Alias": "salesorg"
            }
          }
```

### `CreateComputer`

- Creates an Active Directory computer object in the specified directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.CreateComputer`
- CLI: `aws ds create-computer`
- boto3: `create_computer` (client `ds`)
- IAM actions: `ds:CreateComputer`

Request (`CreateComputerRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory in which to create the computer account. |
| `ComputerName` | string | yes | length 1..15 | The name of the computer account. |
| `Password` | string | yes | length 8..64; pattern `^[\u0020-\u00FF]+$`; sensitive | A one-time password that is used to join the computer to the directory. You should generate a random, strong password to use for this parameter. |
| `OrganizationalUnitDistinguishedName` | string | no | length 1..2000 | The fully-qualified distinguished name of the organizational unit to place the computer account in. |
| `ComputerAttributes` | list<[Attribute](shapes-1.md#attribute)> | no |  | An array of Attribute objects that contain any LDAP attributes to apply to the computer account. |

Response (`CreateComputerResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Computer` | [Computer](shapes-1.md#computer) |  | A Computer object that represents the computer account. |

Errors: [`AuthenticationFailedException`](shapes-1.md#authenticationfailedexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CreateConditionalForwarder`

- Creates a conditional forwarder associated with your Amazon Web Services directory. Conditional forwarders are required in order to set up a trust relationship with another domain. The conditional forwarder points to the trusted domain.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.CreateConditionalForwarder`
- CLI: `aws ds create-conditional-forwarder`
- boto3: `create_conditional_forwarder` (client `ds`)
- IAM actions: `ds:CreateConditionalForwarder`

Request (`CreateConditionalForwarderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The directory ID of the Amazon Web Services directory for which you are creating the conditional forwarder. |
| `RemoteDomainName` | string | yes | length 0..1024; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The fully qualified domain name (FQDN) of the remote domain with which you will set up a trust relationship. |
| `DnsIpAddrs` | list<string> | no | model default `[]` | The IP addresses of the remote DNS server associated with RemoteDomainName. |
| `DnsIpv6Addrs` | list<string> | no |  | The IPv6 addresses of the remote DNS server associated with RemoteDomainName. |

Response (`CreateConditionalForwarderResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `CreateConditionalForwarder`, lines 1763-1774 of the model file, verbatim): To create a conditional forwarder

```json
          {
            "title": "To create a conditional forwarder",
            "documentation": "The following example creates a conditional forwarder associated with your AWS directory.",
            "input": {
              "DirectoryId": "d-92654abfed",
              "RemoteDomainName": "sales.example.com",
              "DnsIpAddrs": [
                "172.30.21.228"
              ]
            },
            "output": {}
          }
```

### `CreateDirectory`

- Creates a Simple AD directory. For more information, see [Simple Active Directory](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/directory_simple_ad.html) in the Directory Service Admin Guide.<br>Before you call `CreateDirectory`, ensure that all of the required permissions have been explicitly granted through a policy. For details about what permissions are required to run the `CreateDirectory` operation, see [Directory Service API Permissions: Actions, Resources, and Conditions Reference](http://docs.aws.amazon.com/directoryservice/latest/admin-guide/UsingWithDS_IAM_ResourcePermissions.html).
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.CreateDirectory`
- CLI: `aws ds create-directory`
- boto3: `create_directory` (client `ds`)
- IAM actions: `ds:AddTagsToResource`, `ds:CreateDirectory`

Request (`CreateDirectoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+$` | The fully qualified name for the directory, such as `corp.example.com`. |
| `ShortName` | string | no | pattern `^[^\\/:*?"<>\|.]+[^\\/:*?"<>\|]*$` | The NetBIOS name of the directory, such as `CORP`. |
| `Password` | string | yes | pattern `^(?=^.{8,64}$)((?=.*\d)(?=.*[A-Z])(?=.*[a-z])\|(?=.*\d)(?=.*[^A-Za-z0-9\s])(?=.*[a-z])\|(?=.*[^A-Za-z0-9\s])(?=.*[A-Z])(?=.*[a-z])\|(?=.*\d)(?=.*[A-Z])(?=.*[^A-Za-z0-9\s]))^`; sensitive | The password for the directory administrator. The directory creation process creates a directory administrator account with the user name `Administrator` and this password.<br>If you need to change the password for the administrator account, you can use the ResetUserPassword API call.<br>The regex pattern for this string is made up of the following conditions:<br>- Length (?=^.{8,64}$) – Must be between 8 and 64 characters<br>AND any 3 of the following password complexity rules required by Active Directory:<br>- Numbers and upper case and lowercase (?=.\*\d)(?=.\*[A-Z])(?=.\*[a-z])<br>- Numbers and special characters and lower case (?=.\*\d)(?=.\*[^A-Za-z0-9\s])(?=.\*[a-z])<br>- Special characters and upper case and lower case (?=.\*[^A-Za-z0-9\s])(?=.\*[A-Z])(?=.\*[a-z])<br>- Numbers and upper case and special characters (?=.\*\d)(?=.\*[A-Z])(?=.\*[^A-Za-z0-9\s])<br>For additional information about how Active Directory passwords are enforced, see [Password must meet complexity requirements](https://docs.microsoft.com/en-us/windows/security/threat-protection/security-policy-settings/password-must-meet-complexity-requirements) on the Microsoft website. |
| `Description` | string | no | length 0..128; pattern `^([a-zA-Z0-9_])[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | A description for the directory. |
| `Size` | [DirectorySize](shapes-1.md#directorysize) | yes |  | The size of the directory. |
| `VpcSettings` | [DirectoryVpcSettings](shapes-1.md#directoryvpcsettings) | no |  | A DirectoryVpcSettings object that contains additional information for the operation. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the Simple AD directory. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The network type for your directory. Simple AD supports IPv4 and Dual-stack only. |

Response (`CreateDirectoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DirectoryId` | string | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory that was created. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryLimitExceededException`](shapes-1.md#directorylimitexceededexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

### `CreateHybridAD`

- Creates a hybrid directory that connects your self-managed Active Directory (AD) infrastructure and Amazon Web Services.<br>You must have a successful directory assessment using StartADAssessment to validate your environment compatibility before you use this operation.<br>Updates are applied asynchronously. Use DescribeDirectories to monitor the progress of directory creation.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.CreateHybridAD`
- CLI: `aws ds create-hybrid-ad`
- boto3: `create_hybrid_ad` (client `ds`)
- IAM actions: `ds:AddTagsToResource`, `ds:CreateHybridAD`

Request (`CreateHybridADRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretArn` | string | yes | pattern `^arn:aws:secretsmanager:[a-z0-9-]+:\d{12}:secret:[a-zA-Z0-9/_+=.@-]+-[a-zA-Z0-9]{6}$` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that contains the credentials for the service account used to join hybrid domain controllers to your self-managed AD domain. This secret is used once and not stored.<br>The secret must contain key-value pairs with keys matching `customerAdAdminDomainUsername` and `customerAdAdminDomainPassword`. For example: `{"customerAdAdminDomainUsername":"carlos_salazar","customerAdAdminDomainPassword":"ExamplePassword123!"}`. |
| `AssessmentId` | string | yes | pattern `^da-[0-9a-f]{18}$` | The unique identifier of the successful directory assessment that validates your self-managed AD environment. You must have a successful directory assessment before you create a hybrid directory. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the directory. Each tag consists of a key and value pair. You can specify multiple tags as a list. |

Response (`CreateHybridADResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DirectoryId` | string | pattern `^d-[0-9a-f]{10}$` | The unique identifier of the newly created hybrid directory. |

Errors: [`ADAssessmentLimitExceededException`](shapes-1.md#adassessmentlimitexceededexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryLimitExceededException`](shapes-1.md#directorylimitexceededexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CreateLogSubscription`

- Creates a subscription to forward real-time Directory Service domain controller security logs to the specified Amazon CloudWatch log group in your Amazon Web Services account.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.CreateLogSubscription`
- CLI: `aws ds create-log-subscription`
- boto3: `create_log_subscription` (client `ds`)
- IAM actions: `ds:CreateLogSubscription`

Request (`CreateLogSubscriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | Identifier of the directory to which you want to subscribe and receive real-time logs to your specified CloudWatch log group. |
| `LogGroupName` | string | yes | length 1..512; pattern `^[-._/#A-Za-z0-9]+$` | The name of the CloudWatch log group where the real-time domain controller logs are forwarded. |

Response (`CreateLogSubscriptionResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InsufficientPermissionsException`](shapes-1.md#insufficientpermissionsexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CreateMicrosoftAD`

- Creates a Microsoft AD directory in the Amazon Web Services Cloud. For more information, see [Managed Microsoft AD](https://docs.aws.amazon.com/directoryservice/latest/admin-guide/directory_microsoft_ad.html) in the Directory Service Admin Guide.<br>Before you call CreateMicrosoftAD, ensure that all of the required permissions have been explicitly granted through a policy. For details about what permissions are required to run the CreateMicrosoftAD operation, see [Directory Service API Permissions: Actions, Resources, and Conditions Reference](http://docs.aws.amazon.com/directoryservice/latest/admin-guide/UsingWithDS_IAM_ResourcePermissions.html).
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.CreateMicrosoftAD`
- CLI: `aws ds create-microsoft-ad`
- boto3: `create_microsoft_ad` (client `ds`)
- IAM actions: `ds:AddTagsToResource`, `ds:CreateMicrosoftAD`

Request (`CreateMicrosoftADRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+$` | The fully qualified domain name for the Managed Microsoft AD directory, such as `corp.example.com`. This name will resolve inside your VPC only. It does not need to be publicly resolvable. |
| `ShortName` | string | no | pattern `^[^\\/:*?"<>\|.]+[^\\/:*?"<>\|]*$` | The NetBIOS name for your domain, such as `CORP`. If you don't specify a NetBIOS name, it will default to the first part of your directory DNS. For example, `CORP` for the directory DNS `corp.example.com`. |
| `Password` | string | yes | pattern `^(?=^.{8,64}$)((?=.*\d)(?=.*[A-Z])(?=.*[a-z])\|(?=.*\d)(?=.*[^A-Za-z0-9\s])(?=.*[a-z])\|(?=.*[^A-Za-z0-9\s])(?=.*[A-Z])(?=.*[a-z])\|(?=.*\d)(?=.*[A-Z])(?=.*[^A-Za-z0-9\s]))^`; sensitive | The password for the default administrative user named `Admin`.<br>If you need to change the password for the administrator account, you can use the ResetUserPassword API call. |
| `Description` | string | no | length 0..128; pattern `^([a-zA-Z0-9_])[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | A description for the directory. This label will appear on the Amazon Web Services console `Directory Details` page after the directory is created. |
| `VpcSettings` | [DirectoryVpcSettings](shapes-1.md#directoryvpcsettings) | yes |  | Contains VPC information for the CreateDirectory or CreateMicrosoftAD operation. |
| `Edition` | [DirectoryEdition](shapes-1.md#directoryedition) | no |  | Managed Microsoft AD is available in two editions: `Standard` and `Enterprise`. `Enterprise` is the default. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | The tags to be assigned to the Managed Microsoft AD directory. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The network type for your domain. The default value is `IPv4` or `IPv6` based on the provided subnet capabilities. |

Response (`CreateMicrosoftADResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DirectoryId` | string | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory that was created. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryLimitExceededException`](shapes-1.md#directorylimitexceededexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `CreateSnapshot`

- Creates a snapshot of a Simple AD or Microsoft AD directory in the Amazon Web Services cloud.<br>Note:<br>You cannot take snapshots of AD Connector directories.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.CreateSnapshot`
- CLI: `aws ds create-snapshot`
- boto3: `create_snapshot` (client `ds`)
- IAM actions: `ds:CreateSnapshot`

Request (`CreateSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory of which to take a snapshot. |
| `Name` | string | no | length 0..128; pattern `^([a-zA-Z0-9_])[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | The descriptive name to apply to the snapshot. |

Response (`CreateSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotId` | string | pattern `^s-[0-9a-f]{10}$` | The identifier of the snapshot that was created. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`SnapshotLimitExceededException`](shapes-1.md#snapshotlimitexceededexception)

Example from the model (`smithy.api#examples` of `CreateSnapshot`, lines 2239-2249 of the model file, verbatim): To create a snapshot of a directory

```json
          {
            "title": "To create a snapshot of a directory",
            "documentation": "The following example creates a snapshot of a Simple AD or Microsoft AD directory in the AWS cloud.",
            "input": {
              "DirectoryId": "d-92654abfed",
              "Name": "ad.example.com"
            },
            "output": {
              "SnapshotId": "s-9267f8d3f0"
            }
          }
```

### `CreateTrust`

- Directory Service for Microsoft Active Directory allows you to configure trust relationships. For example, you can establish a trust between your Managed Microsoft AD directory, and your existing self-managed Microsoft Active Directory. This would allow you to provide users and groups access to resources in either domain, with a single set of credentials.<br>This action initiates the creation of the Amazon Web Services side of a trust relationship between an Managed Microsoft AD directory and an external domain. You can create either a forest trust or an external trust.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.CreateTrust`
- CLI: `aws ds create-trust`
- boto3: `create_trust` (client `ds`)
- IAM actions: `ds:CreateTrust`

Request (`CreateTrustRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The Directory ID of the Managed Microsoft AD directory for which to establish the trust relationship. |
| `RemoteDomainName` | string | yes | length 0..1024; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The Fully Qualified Domain Name (FQDN) of the external domain for which to create the trust relationship. |
| `TrustPassword` | string | yes | length 1..128; pattern `^(\p{LD}\|\p{Punct}\| )+$`; sensitive | The trust password. The trust password must be the same password that was used when creating the trust relationship on the external domain. |
| `TrustDirection` | [TrustDirection](shapes-1.md#trustdirection) | yes |  | The direction of the trust relationship. |
| `TrustType` | [TrustType](shapes-1.md#trusttype) | no |  | The trust relationship type. `Forest` is the default. |
| `ConditionalForwarderIpAddrs` | list<string> | no |  | The IP addresses of the remote DNS server associated with RemoteDomainName. |
| `ConditionalForwarderIpv6Addrs` | list<string> | no |  | The IPv6 addresses of the remote DNS server associated with RemoteDomainName. |
| `SelectiveAuth` | [SelectiveAuth](shapes-1.md#selectiveauth) | no |  | Optional parameter to enable selective authentication for the trust. |

Response (`CreateTrustResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrustId` | string | pattern `^t-[0-9a-f]{10}$` | A unique identifier for the trust relationship that was created. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeleteADAssessment`

- Deletes a directory assessment and all associated data. This operation permanently removes the assessment results, validation reports, and configuration information.<br>You cannot delete system-initiated assessments. You can delete customer-created assessments even if they are in progress.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DeleteADAssessment`
- CLI: `aws ds delete-ad-assessment`
- boto3: `delete_ad_assessment` (client `ds`)
- IAM actions: `ds:DeleteADAssessment`

Request (`DeleteADAssessmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssessmentId` | string | yes | pattern `^da-[0-9a-f]{18}$` | The unique identifier of the directory assessment to delete. |

Response (`DeleteADAssessmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `AssessmentId` | string | pattern `^da-[0-9a-f]{18}$` | The unique identifier of the deleted directory assessment. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeleteConditionalForwarder`

- Deletes a conditional forwarder that has been set up for your Amazon Web Services directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DeleteConditionalForwarder`
- CLI: `aws ds delete-conditional-forwarder`
- boto3: `delete_conditional_forwarder` (client `ds`)
- IAM actions: `ds:DeleteConditionalForwarder`

Request (`DeleteConditionalForwarderRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The directory ID for which you are deleting the conditional forwarder. |
| `RemoteDomainName` | string | yes | length 0..1024; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The fully qualified domain name (FQDN) of the remote domain with which you are deleting the conditional forwarder. |

Response (`DeleteConditionalForwarderResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `DeleteConditionalForwarder`, lines 2590-2598 of the model file, verbatim): To delete a conditional forwarder

```json
          {
            "title": "To delete a conditional forwarder",
            "documentation": "The following example deletes a conditional forwarder. ",
            "input": {
              "DirectoryId": "d-92654abfed",
              "RemoteDomainName": "sales.example.com"
            },
            "output": {}
          }
```

### `DeleteDirectory`

- Deletes an Directory Service directory.<br>Before you call `DeleteDirectory`, ensure that all of the required permissions have been explicitly granted through a policy. For details about what permissions are required to run the `DeleteDirectory` operation, see [Directory Service API Permissions: Actions, Resources, and Conditions Reference](http://docs.aws.amazon.com/directoryservice/latest/admin-guide/UsingWithDS_IAM_ResourcePermissions.html).
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DeleteDirectory`
- CLI: `aws ds delete-directory`
- boto3: `delete_directory` (client `ds`)
- IAM actions: `ds:DeleteDirectory`

Request (`DeleteDirectoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory to delete. |

Response (`DeleteDirectoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DirectoryId` | string | pattern `^d-[0-9a-f]{10}$` | The directory identifier. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `DeleteDirectory`, lines 2655-2664 of the model file, verbatim): To delete a directory

```json
          {
            "title": "To delete a directory",
            "documentation": "The following example deletes a directory from your AWS account.",
            "input": {
              "DirectoryId": "d-92654abfed"
            },
            "output": {
              "DirectoryId": "d-92654abfed"
            }
          }
```

### `DeleteLogSubscription`

- Deletes the specified log subscription.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DeleteLogSubscription`
- CLI: `aws ds delete-log-subscription`
- boto3: `delete_log_subscription` (client `ds`)
- IAM actions: `ds:DeleteLogSubscription`

Request (`DeleteLogSubscriptionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | Identifier of the directory whose log subscription you want to delete. |

Response (`DeleteLogSubscriptionResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeleteSnapshot`

- Deletes a directory snapshot.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DeleteSnapshot`
- CLI: `aws ds delete-snapshot`
- boto3: `delete_snapshot` (client `ds`)
- IAM actions: `ds:DeleteSnapshot`

Request (`DeleteSnapshotRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SnapshotId` | string | yes | pattern `^s-[0-9a-f]{10}$` | The identifier of the directory snapshot to be deleted. |

Response (`DeleteSnapshotResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SnapshotId` | string | pattern `^s-[0-9a-f]{10}$` | The identifier of the directory snapshot that was deleted. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `DeleteSnapshot`, lines 2772-2781 of the model file, verbatim): To delete a snapshot

```json
          {
            "title": "To delete a snapshot",
            "documentation": "The following example deletes a directory snapshot.",
            "input": {
              "SnapshotId": "s-9267f8d3f0"
            },
            "output": {
              "SnapshotId": "s-9267f8d3f0"
            }
          }
```

### `DeleteTrust`

- Deletes an existing trust relationship between your Managed Microsoft AD directory and an external domain.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DeleteTrust`
- CLI: `aws ds delete-trust`
- boto3: `delete_trust` (client `ds`)
- IAM actions: `ds:DeleteTrust`

Request (`DeleteTrustRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TrustId` | string | yes | pattern `^t-[0-9a-f]{10}$` | The Trust ID of the trust relationship to be deleted. |
| `DeleteAssociatedConditionalForwarder` | boolean | no | model default `false` | Delete a conditional forwarder as part of a DeleteTrustRequest. |

Response (`DeleteTrustResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `TrustId` | string | pattern `^t-[0-9a-f]{10}$` | The Trust ID of the trust relationship that was deleted. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `DeleteTrust`, lines 2844-2854 of the model file, verbatim): To delete a trust

```json
          {
            "title": "To delete a trust",
            "documentation": "The following example deletes an existing trust between your Microsoft AD in the AWS cloud and an external domain.",
            "input": {
              "TrustId": "t-9267353743",
              "DeleteAssociatedConditionalForwarder": true
            },
            "output": {
              "TrustId": "t-9267353743"
            }
          }
```

### `DeregisterCertificate`

- Deletes from the system the certificate that was registered for secure LDAP or client certificate authentication.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DeregisterCertificate`
- CLI: `aws ds deregister-certificate`
- boto3: `deregister_certificate` (client `ds`)
- IAM actions: `ds:DeregisterCertificate`

Request (`DeregisterCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory. |
| `CertificateId` | string | yes | pattern `^c-[0-9a-f]{10}$` | The identifier of the certificate. |

Response (`DeregisterCertificateResult`):

(no members)

Errors: [`CertificateDoesNotExistException`](shapes-1.md#certificatedoesnotexistexception), [`CertificateInUseException`](shapes-1.md#certificateinuseexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DeregisterEventTopic`

- Removes the specified directory as a publisher to the specified Amazon SNS topic.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DeregisterEventTopic`
- CLI: `aws ds deregister-event-topic`
- boto3: `deregister_event_topic` (client `ds`)
- IAM actions: `ds:DeregisterEventTopic`

Request (`DeregisterEventTopicRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The Directory ID to remove as a publisher. This directory will no longer send messages to the specified Amazon SNS topic. |
| `TopicName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9_-]+$` | The name of the Amazon SNS topic from which to remove the directory as a publisher. |

Response (`DeregisterEventTopicResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `DeregisterEventTopic`, lines 2988-2996 of the model file, verbatim): To remove an event topic

```json
          {
            "title": "To remove an event topic",
            "documentation": "The following example removes the specified directory as a publisher to the specified SNS topic.",
            "input": {
              "DirectoryId": "d-92654abfed",
              "TopicName": "snstopicexample"
            },
            "output": {}
          }
```

### `DescribeADAssessment`

- Retrieves detailed information about a directory assessment, including its current status, validation results, and configuration details. Use this operation to monitor assessment progress and review results.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeADAssessment`
- CLI: `aws ds describe-ad-assessment`
- boto3: `describe_ad_assessment` (client `ds`)
- IAM actions: `ds:DescribeADAssessment`

Request (`DescribeADAssessmentRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssessmentId` | string | yes | pattern `^da-[0-9a-f]{18}$` | The identifier of the directory assessment to describe. |

Response (`DescribeADAssessmentResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Assessment` | [Assessment](shapes-1.md#assessment) |  | Detailed information about the self-managed instance settings (IDs and DNS IPs). |
| `AssessmentReports` | list<[AssessmentReport](shapes-1.md#assessmentreport)> |  | A list of assessment reports containing validation results for each domain controller and test category. Each report includes specific validation details and outcomes. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DescribeCAEnrollmentPolicy`

- Retrieves detailed information about the certificate authority (CA) enrollment policy for the specified directory. This policy determines how client certificates are automatically enrolled and managed through Amazon Web Services Private Certificate Authority.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeCAEnrollmentPolicy`
- CLI: `aws ds describe-ca-enrollment-policy`
- boto3: `describe_ca_enrollment_policy` (client `ds`)
- IAM actions: `ds:DescribeCAEnrollmentPolicy`

Request (`DescribeCAEnrollmentPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which to retrieve the CA enrollment policy information. |

Response (`DescribeCAEnrollmentPolicyResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DirectoryId` | string | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory associated with this CA enrollment policy. |
| `PcaConnectorArn` | string | pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the Amazon Web Services Private Certificate Authority (PCA) connector that is configured for automatic certificate enrollment in this directory. |
| `CaEnrollmentPolicyStatus` | [CaEnrollmentPolicyStatus](shapes-1.md#caenrollmentpolicystatus) |  | The current status of the CA enrollment policy. This indicates if automatic certificate enrollment is currently active, inactive, or in a transitional state.<br>Valid values:<br>- `IN_PROGRESS` - The policy is being activated T<br>- `SUCCESS` - The policy is active and automatic certificate enrollment is operational<br>- `FAILED` - The policy activation or deactivation failed<br>- `DISABLING` - The policy is being deactivated<br>- `DISABLED` - The policy is inactive and automatic certificate enrollment is not available<br>- `IMPAIRED` - Network connectivity is impaired. |
| `LastUpdatedDateTime` | timestamp |  | The date and time when the CA enrollment policy was last modified or updated. |
| `CaEnrollmentPolicyStatusReason` | string |  | Additional information explaining the current status of the CA enrollment policy, particularly useful when the policy is in an error or transitional state. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DescribeCertificate`

- Displays information about the certificate registered for secure LDAP or client certificate authentication.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeCertificate`
- CLI: `aws ds describe-certificate`
- boto3: `describe_certificate` (client `ds`)
- IAM actions: `ds:DescribeCertificate`

Request (`DescribeCertificateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory. |
| `CertificateId` | string | yes | pattern `^c-[0-9a-f]{10}$` | The identifier of the certificate. |

Response (`DescribeCertificateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Certificate` | [Certificate](shapes-1.md#certificate) |  | Information about the certificate, including registered date time, certificate state, the reason for the state, expiration date time, and certificate common name. |

Errors: [`CertificateDoesNotExistException`](shapes-1.md#certificatedoesnotexistexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DescribeClientAuthenticationSettings`

- Retrieves information about the type of client authentication for the specified directory, if the type is specified. If no type is specified, information about all client authentication types that are supported for the specified directory is retrieved. Currently, only `SmartCard` is supported.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeClientAuthenticationSettings`
- CLI: `aws ds describe-client-authentication-settings`
- boto3: `describe_client_authentication_settings` (client `ds`)
- IAM actions: `ds:DescribeClientAuthenticationSettings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `ClientAuthenticationSettingsInfo`, pageSize `Limit`

Request (`DescribeClientAuthenticationSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which to retrieve information. |
| `Type` | [ClientAuthenticationType](shapes-1.md#clientauthenticationtype) | no |  | The type of client authentication for which to retrieve information. If no type is specified, a list of all client authentication types that are supported for the specified directory is retrieved. |
| `NextToken` | string | no |  | The DescribeClientAuthenticationSettingsResult.NextToken value from a previous call to DescribeClientAuthenticationSettings. Pass null if this is the first call. |
| `Limit` | integer | no | range 1..50 | The maximum number of items to return. If this value is zero, the maximum number of items is specified by the limitations of the operation. |

Response (`DescribeClientAuthenticationSettingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ClientAuthenticationSettingsInfo` | list<[ClientAuthenticationSettingInfo](shapes-1.md#clientauthenticationsettinginfo)> |  | Information about the type of client authentication for the specified directory. The following information is retrieved: The date and time when the status of the client authentication type was last updated, whether the client authentication type is enabled or disabled, and the type of client authentication. |
| `NextToken` | string |  | The next token used to retrieve the client authentication settings if the number of setting types exceeds page limit and there is another page. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DescribeConditionalForwarders`

- Obtains information about the conditional forwarders for this account.<br>If no input parameters are provided for RemoteDomainNames, this request describes all conditional forwarders for the specified directory ID.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeConditionalForwarders`
- CLI: `aws ds describe-conditional-forwarders`
- boto3: `describe_conditional_forwarders` (client `ds`)
- IAM actions: `ds:DescribeConditionalForwarders`

Request (`DescribeConditionalForwardersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The directory ID for which to get the list of associated conditional forwarders. |
| `RemoteDomainNames` | list<string> | no |  | The fully qualified domain names (FQDN) of the remote domains for which to get the list of associated conditional forwarders. If this member is null, all conditional forwarders are returned. |

Response (`DescribeConditionalForwardersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `ConditionalForwarders` | list<[ConditionalForwarder](shapes-1.md#conditionalforwarder)> |  | The list of conditional forwarders that have been created. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `DescribeConditionalForwarders`, lines 3366-3378 of the model file, verbatim): To describe conditional forwarders

```json
          {
            "title": "To describe conditional forwarders",
            "documentation": "The following example obtains information about the conditional forwarders for a specified directory.",
            "input": {
              "DirectoryId": "d-92654abfed",
              "RemoteDomainNames": [
                "sales.example.com"
              ]
            },
            "output": {
              "ConditionalForwarders": []
            }
          }
```

### `DescribeDirectories`

- Obtains information about the directories that belong to this account.<br>You can retrieve information about specific directories by passing the directory identifiers in the `DirectoryIds` parameter. Otherwise, all directories that belong to the current account are returned.<br>This operation supports pagination with the use of the `NextToken` request and response parameters. If more results are available, the `DescribeDirectoriesResult.NextToken` member contains a token that you pass in the next call to DescribeDirectories to retrieve the next set of items.<br>You can also specify a maximum number of return results with the `Limit` parameter.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeDirectories`
- CLI: `aws ds describe-directories`
- boto3: `describe_directories` (client `ds`)
- IAM actions: `ds:DescribeDirectories`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `DirectoryDescriptions`, pageSize `Limit`

Request (`DescribeDirectoriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryIds` | list<string> | no |  | A list of identifiers of the directories for which to obtain the information. If this member is null, all directories that belong to the current account are returned.<br>An empty list results in an `InvalidParameterException` being thrown. |
| `NextToken` | string | no |  | The `DescribeDirectoriesResult.NextToken` value from a previous call to DescribeDirectories. Pass null if this is the first call. |
| `Limit` | integer | no | range 0.. | The maximum number of items to return. If this value is zero, the maximum number of items is specified by the limitations of the operation. |

Response (`DescribeDirectoriesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DirectoryDescriptions` | list<[DirectoryDescription](shapes-1.md#directorydescription)> |  | The list of available DirectoryDescription objects that were retrieved.<br>It is possible that this list contains less than the number of items specified in the `Limit` member of the request. This occurs if there are less than the requested number of items left to retrieve, or if the limitations of the operation have been exceeded. |
| `NextToken` | string |  | If not null, more results are available. Pass this value for the `NextToken` parameter in a subsequent call to DescribeDirectories to retrieve the next set of items. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `DescribeDirectories`, lines 3447-3487 of the model file, verbatim): To describe one or more directories

```json
          {
            "title": "To describe one or more directories",
            "documentation": "The following example obtains information about a specified directory.",
            "input": {
              "DirectoryIds": [
                "d-92654abfed"
              ],
              "Limit": 0
            },
            "output": {
              "DirectoryDescriptions": [
                {
                  "AccessUrl": "myaccess.awsapps.com",
                  "Alias": "myaccess",
                  "DirectoryId": "d-92654abfed",
                  "DnsIpAddrs": [
                    "172.30.21.228",
                    "172.30.9.82"
                  ],
                  "LaunchTime": 1469737584.772,
                  "Name": "corp.example.com",
                  "ShortName": "example",
                  "SsoEnabled": true,
                  "Stage": "Active",
                  "StageLastUpdatedDateTime": 1469739131.71,
                  "Type": "MicrosoftAD",
                  "VpcSettings": {
                    "AvailabilityZones": [
                      "us-west-2a",
                      "us-west-2b"
                    ],
                    "SubnetIds": [
                      "subnet-ba0146de",
                      "subnet-bef46bc8"
                    ],
                    "VpcId": "vpc-45025421"
                  }
                }
              ]
            }
          }
```

### `DescribeDirectoryDataAccess`

- Obtains status of directory data access enablement through the Directory Service Data API for the specified directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeDirectoryDataAccess`
- CLI: `aws ds describe-directory-data-access`
- boto3: `describe_directory_data_access` (client `ds`)
- IAM actions: `ds:DescribeDirectoryDataAccess`

Request (`DescribeDirectoryDataAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The directory identifier. |

Response (`DescribeDirectoryDataAccessResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DataAccessStatus` | [DataAccessStatus](shapes-1.md#dataaccessstatus) |  | The current status of data access through the Directory Service Data API. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DescribeDomainControllers`

- Provides information about any domain controllers in your directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeDomainControllers`
- CLI: `aws ds describe-domain-controllers`
- boto3: `describe_domain_controllers` (client `ds`)
- IAM actions: `ds:DescribeDomainControllers`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, pageSize `Limit`

Request (`DescribeDomainControllersRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | Identifier of the directory for which to retrieve the domain controller information. |
| `DomainControllerIds` | list<string> | no |  | A list of identifiers for the domain controllers whose information will be provided. |
| `NextToken` | string | no |  | The DescribeDomainControllers.NextToken value from a previous call to DescribeDomainControllers. Pass null if this is the first call. |
| `Limit` | integer | no | range 0.. | The maximum number of items to return. |

Response (`DescribeDomainControllersResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DomainControllers` | list<[DomainController](shapes-1.md#domaincontroller)> |  | List of the DomainController objects that were retrieved. |
| `NextToken` | string |  | If not null, more results are available. Pass this value for the `NextToken` parameter in a subsequent call to DescribeDomainControllers retrieve the next set of items. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DescribeEventTopics`

- Obtains information about which Amazon SNS topics receive status messages from the specified directory.<br>If no input parameters are provided, such as DirectoryId or TopicName, this request describes all of the associations in the account.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeEventTopics`
- CLI: `aws ds describe-event-topics`
- boto3: `describe_event_topics` (client `ds`)
- IAM actions: `ds:DescribeEventTopics`

Request (`DescribeEventTopicsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The Directory ID for which to get the list of associated Amazon SNS topics. If this member is null, associations for all Directory IDs are returned. |
| `TopicNames` | list<string> | no |  | A list of Amazon SNS topic names for which to obtain the information. If this member is null, all associations for the specified Directory ID are returned.<br>An empty list results in an `InvalidParameterException` being thrown. |

Response (`DescribeEventTopicsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `EventTopics` | list<[EventTopic](shapes-1.md#eventtopic)> |  | A list of Amazon SNS topic names that receive status messages from the specified Directory ID. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `DescribeEventTopics`, lines 3731-3750 of the model file, verbatim): To describe event topics

```json
          {
            "title": "To describe event topics",
            "documentation": "The following example obtains information about which SNS topics receive status messages from the specified directory.",
            "input": {
              "DirectoryId": "d-92654abfed",
              "TopicNames": [
                "snstopicexample"
              ]
            },
            "output": {
              "EventTopics": [
                {
                  "DirectoryId": "d-92654abfed",
                  "Status": "Registered",
                  "TopicArn": "arn:aws:sns:us-east-2:123456789012:snstopicexample",
                  "TopicName": "snstopicexample"
                }
              ]
            }
          }
```

### `DescribeHybridADUpdate`

- Retrieves information about update activities for a hybrid directory. This operation provides details about configuration changes, administrator account updates, and self-managed instance settings (IDs and DNS IPs).
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeHybridADUpdate`
- CLI: `aws ds describe-hybrid-ad-update`
- boto3: `describe_hybrid_ad_update` (client `ds`)
- IAM actions: `ds:DescribeHybridADUpdate`

Request (`DescribeHybridADUpdateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the hybrid directory for which to retrieve update information. |
| `UpdateType` | [HybridUpdateType](shapes-1.md#hybridupdatetype) | no |  | The type of update activities to retrieve. Valid values include `SelfManagedInstances` and `HybridAdministratorAccount`. |
| `NextToken` | string | no |  | The pagination token from a previous request to DescribeHybridADUpdate. Pass null if this is the first request. |

Response (`DescribeHybridADUpdateResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateActivities` | [HybridUpdateActivities](shapes-1.md#hybridupdateactivities) |  | Information about update activities for the hybrid directory, organized by update type. |
| `NextToken` | string |  | If not null, more results are available. Pass this value for the `NextToken` parameter in a subsequent request to retrieve the next set of items. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DescribeLDAPSSettings`

- Describes the status of LDAP security for the specified directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeLDAPSSettings`
- CLI: `aws ds describe-ldaps-settings`
- boto3: `describe_ldaps_settings` (client `ds`)
- IAM actions: `ds:DescribeLDAPSSettings`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `LDAPSSettingsInfo`, pageSize `Limit`

Request (`DescribeLDAPSSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory. |
| `Type` | [LDAPSType](shapes-1.md#ldapstype) | no |  | The type of LDAP security to enable. Currently only the value `Client` is supported. |
| `NextToken` | string | no |  | The type of next token used for pagination. |
| `Limit` | integer | no | range 1..50 | Specifies the number of items that should be displayed on one page. |

Response (`DescribeLDAPSSettingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `LDAPSSettingsInfo` | list<[LDAPSSettingInfo](shapes-1.md#ldapssettinginfo)> |  | Information about LDAP security for the specified directory, including status of enablement, state last updated date time, and the reason for the state. |
| `NextToken` | string |  | The next token used to retrieve the LDAPS settings if the number of setting types exceeds page limit and there is another page. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DescribeRegions`

- Provides information about the Regions that are configured for multi-Region replication.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeRegions`
- CLI: `aws ds describe-regions`
- boto3: `describe_regions` (client `ds`)
- IAM actions: `ds:DescribeRegions`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `RegionsDescription`

Request (`DescribeRegionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory. |
| `RegionName` | string | no | length 8..32 | The name of the Region. For example, `us-east-1`. |
| `NextToken` | string | no |  | The `DescribeRegionsResult.NextToken` value from a previous call to DescribeRegions. Pass null if this is the first call. |

Response (`DescribeRegionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `RegionsDescription` | list<[RegionDescription](shapes-1.md#regiondescription)> |  | List of Region information related to the directory for each replicated Region. |
| `NextToken` | string |  | If not null, more results are available. Pass this value for the `NextToken` parameter in a subsequent call to DescribeRegions to retrieve the next set of items. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DescribeSettings`

- Retrieves information about the configurable settings for the specified directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeSettings`
- CLI: `aws ds describe-settings`
- boto3: `describe_settings` (client `ds`)
- IAM actions: `ds:DescribeSettings`

Request (`DescribeSettingsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which to retrieve information. |
| `Status` | [DirectoryConfigurationStatus](shapes-1.md#directoryconfigurationstatus) | no |  | The status of the directory settings for which to retrieve information. |
| `NextToken` | string | no |  | The `DescribeSettingsResult.NextToken` value from a previous call to DescribeSettings. Pass null if this is the first call. |

Response (`DescribeSettingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `DirectoryId` | string | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory. |
| `SettingEntries` | list<[SettingEntry](shapes-1.md#settingentry)> |  | The list of SettingEntry objects that were retrieved.<br>It is possible that this list contains less than the number of items specified in the `Limit` member of the request. This occurs if there are less than the requested number of items left to retrieve, or if the limitations of the operation have been exceeded. |
| `NextToken` | string |  | If not null, token that indicates that more results are available. Pass this value for the `NextToken` parameter in a subsequent call to `DescribeSettings` to retrieve the next set of items. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DescribeSharedDirectories`

- Returns the shared directories in your account.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeSharedDirectories`
- CLI: `aws ds describe-shared-directories`
- boto3: `describe_shared_directories` (client `ds`)
- IAM actions: `ds:DescribeSharedDirectories`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `SharedDirectories`, pageSize `Limit`

Request (`DescribeSharedDirectoriesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerDirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | Returns the identifier of the directory in the directory owner account. |
| `SharedDirectoryIds` | list<string> | no |  | A list of identifiers of all shared directories in your account. |
| `NextToken` | string | no |  | The `DescribeSharedDirectoriesResult.NextToken` value from a previous call to DescribeSharedDirectories. Pass null if this is the first call. |
| `Limit` | integer | no | range 0.. | The number of shared directories to return in the response object. |

Response (`DescribeSharedDirectoriesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `SharedDirectories` | list<[SharedDirectory](shapes-1.md#shareddirectory)> |  | A list of all shared directories in your account. |
| `NextToken` | string |  | If not null, token that indicates that more results are available. Pass this value for the `NextToken` parameter in a subsequent call to DescribeSharedDirectories to retrieve the next set of items. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DescribeSnapshots`

- Obtains information about the directory snapshots that belong to this account.<br>This operation supports pagination with the use of the NextToken request and response parameters. If more results are available, the DescribeSnapshots.NextToken member contains a token that you pass in the next call to DescribeSnapshots to retrieve the next set of items.<br>You can also specify a maximum number of return results with the Limit parameter.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeSnapshots`
- CLI: `aws ds describe-snapshots`
- boto3: `describe_snapshots` (client `ds`)
- IAM actions: `ds:DescribeSnapshots`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Snapshots`, pageSize `Limit`

Request (`DescribeSnapshotsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which to retrieve snapshot information. |
| `SnapshotIds` | list<string> | no |  | A list of identifiers of the snapshots to obtain the information for. If this member is null or empty, all snapshots are returned using the Limit and NextToken members. |
| `NextToken` | string | no |  | The DescribeSnapshotsResult.NextToken value from a previous call to DescribeSnapshots. Pass null if this is the first call. |
| `Limit` | integer | no | range 0.. | The maximum number of objects to return. |

Response (`DescribeSnapshotsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Snapshots` | list<[Snapshot](shapes-1.md#snapshot)> |  | The list of Snapshot objects that were retrieved.<br>It is possible that this list contains less than the number of items specified in the Limit member of the request. This occurs if there are less than the requested number of items left to retrieve, or if the limitations of the operation have been exceeded. |
| `NextToken` | string |  | If not null, more results are available. Pass this value in the NextToken member of a subsequent call to DescribeSnapshots. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `DescribeSnapshots`, lines 4278-4299 of the model file, verbatim): To describe snapshots

```json
          {
            "title": "To describe snapshots",
            "documentation": "The following example obtains information about a specified directory snapshot.",
            "input": {
              "DirectoryId": "d-92654abfed",
              "SnapshotIds": [
                "s-9267f6da4e"
              ],
              "Limit": 0
            },
            "output": {
              "Snapshots": [
                {
                  "DirectoryId": "d-92673c8a8f",
                  "SnapshotId": "s-9267f6da4e",
                  "StartTime": 1481289211.615,
                  "Status": "Completed",
                  "Type": "Auto"
                }
              ]
            }
          }
```

### `DescribeTrusts`

- Obtains information about the trust relationships for this account.<br>If no input parameters are provided, such as DirectoryId or TrustIds, this request describes all the trust relationships belonging to the account.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeTrusts`
- CLI: `aws ds describe-trusts`
- boto3: `describe_trusts` (client `ds`)
- IAM actions: `ds:DescribeTrusts`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `Trusts`, pageSize `Limit`

Request (`DescribeTrustsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The Directory ID of the Amazon Web Services directory that is a part of the requested trust relationship. |
| `TrustIds` | list<string> | no |  | A list of identifiers of the trust relationships for which to obtain the information. If this member is null, all trust relationships that belong to the current account are returned.<br>An empty list results in an `InvalidParameterException` being thrown. |
| `NextToken` | string | no |  | The DescribeTrustsResult.NextToken value from a previous call to DescribeTrusts. Pass null if this is the first call. |
| `Limit` | integer | no | range 0.. | The maximum number of objects to return. |

Response (`DescribeTrustsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Trusts` | list<[Trust](shapes-1.md#trust)> |  | The list of Trust objects that were retrieved.<br>It is possible that this list contains less than the number of items specified in the Limit member of the request. This occurs if there are less than the requested number of items left to retrieve, or if the limitations of the operation have been exceeded. |
| `NextToken` | string |  | If not null, more results are available. Pass this value for the NextToken parameter in a subsequent call to DescribeTrusts to retrieve the next set of items. |

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `DescribeTrusts`, lines 4394-4420 of the model file, verbatim): To describe a trust 

```json
          {
            "title": "To describe a trust ",
            "documentation": "The following example obtains information about the trust relationship for a specified directory.",
            "input": {
              "DirectoryId": "d-92654abfed",
              "TrustIds": [
                "t-9267353df0"
              ],
              "Limit": 0
            },
            "output": {
              "Trusts": [
                {
                  "CreatedDateTime": 1481749250.657,
                  "DirectoryId": "d-92654abfed",
                  "LastUpdatedDateTime": 1481749260.156,
                  "RemoteDomainName": "sales.example.com",
                  "StateLastUpdatedDateTime": 1481749260.156,
                  "TrustDirection": "One-Way: Outgoing",
                  "TrustId": "t-9267353df0",
                  "TrustState": "Failed",
                  "TrustStateReason": "The specified domain either does not exist or could not be contacted. Name: sales.example.com",
                  "TrustType": "Forest"
                }
              ]
            }
          }
```

### `DescribeUpdateDirectory`

- Describes the updates of a directory for a particular update type.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DescribeUpdateDirectory`
- CLI: `aws ds describe-update-directory`
- boto3: `describe_update_directory` (client `ds`)
- IAM actions: `ds:DescribeUpdateDirectory`
- Paginated: inputToken `NextToken`, outputToken `NextToken`, items `UpdateActivities`

Request (`DescribeUpdateDirectoryRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The unique identifier of the directory. |
| `UpdateType` | [UpdateType](shapes-1.md#updatetype) | yes |  | The type of updates you want to describe for the directory. |
| `RegionName` | string | no | length 8..32 | The name of the Region. |
| `NextToken` | string | no |  | The `DescribeUpdateDirectoryResult`. NextToken value from a previous call to DescribeUpdateDirectory. Pass null if this is the first call. |

Response (`DescribeUpdateDirectoryResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `UpdateActivities` | list<[UpdateInfoEntry](shapes-1.md#updateinfoentry)> |  | The list of update activities on a directory for the requested update type. |
| `NextToken` | string |  | If not null, more results are available. Pass this value for the `NextToken` parameter. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`InvalidNextTokenException`](shapes-1.md#invalidnexttokenexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

### `DisableCAEnrollmentPolicy`

- Disables the certificate authority (CA) enrollment policy for the specified directory. This stops automatic certificate enrollment and management for domain-joined clients, but does not affect existing certificates.<br>Important:<br>Disabling the CA enrollment policy prevents new certificates from being automatically enrolled, but existing certificates remain valid and functional until they expire.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DisableCAEnrollmentPolicy`
- CLI: `aws ds disable-ca-enrollment-policy`
- boto3: `disable_ca_enrollment_policy` (client `ds`)
- IAM actions: `ds:DisableCAEnrollmentPolicy`

Request (`DisableCAEnrollmentPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which to disable the CA enrollment policy. |

Response (`DisableCAEnrollmentPolicyResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`DisableAlreadyInProgressException`](shapes-1.md#disablealreadyinprogressexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

### `DisableClientAuthentication`

- Disables alternative client authentication methods for the specified directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DisableClientAuthentication`
- CLI: `aws ds disable-client-authentication`
- boto3: `disable_client_authentication` (client `ds`)
- IAM actions: `ds:DisableClientAuthentication`

Request (`DisableClientAuthenticationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory |
| `Type` | [ClientAuthenticationType](shapes-1.md#clientauthenticationtype) | yes |  | The type of client authentication to disable. Currently the only parameter `"SmartCard"` is supported. |

Response (`DisableClientAuthenticationResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`InvalidClientAuthStatusException`](shapes-1.md#invalidclientauthstatusexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DisableDirectoryDataAccess`

- Deactivates access to directory data via the Directory Service Data API for the specified directory. For more information, see [Directory Service Data API Reference](https://docs.aws.amazon.com/directoryservicedata/latest/DirectoryServiceDataAPIReference/Welcome.html).
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DisableDirectoryDataAccess`
- CLI: `aws ds disable-directory-data-access`
- boto3: `disable_directory_data_access` (client `ds`)
- IAM actions: `ds:DisableDirectoryDataAccess`

Request (`DisableDirectoryDataAccessRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The directory identifier. |

Response (`DisableDirectoryDataAccessResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`DirectoryInDesiredStateException`](shapes-1.md#directoryindesiredstateexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DisableLDAPS`

- Deactivates LDAP secure calls for the specified directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DisableLDAPS`
- CLI: `aws ds disable-ldaps`
- boto3: `disable_ldaps` (client `ds`)
- IAM actions: `ds:DisableLDAPS`

Request (`DisableLDAPSRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory. |
| `Type` | [LDAPSType](shapes-1.md#ldapstype) | yes |  | The type of LDAP security to enable. Currently only the value `Client` is supported. |

Response (`DisableLDAPSResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`InvalidLDAPSStatusException`](shapes-1.md#invalidldapsstatusexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `DisableRadius`

- Disables multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS) server for an AD Connector or Microsoft AD directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DisableRadius`
- CLI: `aws ds disable-radius`
- boto3: `disable_radius` (client `ds`)
- IAM actions: `ds:DisableRadius`

Request (`DisableRadiusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which to disable MFA. |

Response (`DisableRadiusResult`):

(no members)

Errors: [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`ServiceException`](shapes-1.md#serviceexception)

Example from the model (`smithy.api#examples` of `DisableRadius`, lines 7041-7048 of the model file, verbatim): To disable radius

```json
          {
            "title": "To disable radius",
            "documentation": "The following example disables multi-factor authentication (MFA) with the Remote Authentication Dial In User Service (RADIUS) server for an AD Connector directory.",
            "input": {
              "DirectoryId": "d-92654abfed"
            },
            "output": {}
          }
```

### `DisableSso`

- Disables single-sign on for a directory.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.DisableSso`
- CLI: `aws ds disable-sso`
- boto3: `disable_sso` (client `ds`)
- IAM actions: `ds:DisableSso`

Request (`DisableSsoRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which to disable single-sign on. |
| `UserName` | string | no | length 1..; pattern `^[a-zA-Z0-9._-]+$` | The username of an alternate account to use to disable single-sign on. This is only used for AD Connector directories. This account must have privileges to remove a service principal name.<br>If the AD Connector service account does not have privileges to remove a service principal name, you can specify an alternate account with the UserName and Password parameters. These credentials are only used to disable single sign-on and are not stored by the service. The AD Connector service account is not changed. |
| `Password` | string | no | length 1..128; sensitive | The password of an alternate account to use to disable single-sign on. This is only used for AD Connector directories. For more information, see the UserName parameter. |

Response (`DisableSsoResult`):

(no members)

Errors: [`AuthenticationFailedException`](shapes-1.md#authenticationfailedexception), [`ClientException`](shapes-1.md#clientexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InsufficientPermissionsException`](shapes-1.md#insufficientpermissionsexception), [`ServiceException`](shapes-1.md#serviceexception)

### `EnableCAEnrollmentPolicy`

- Enables certificate authority (CA) enrollment policy for the specified directory. This allows domain-joined clients to automatically request and receive certificates from the specified Amazon Web Services Private Certificate Authority.<br>Note:<br>Before enabling CA enrollment, ensure that the PCA connector is properly configured and accessible from the directory. The connector must be in an active state and have the necessary permissions.
- HTTP: `POST /` with `X-Amz-Target: DirectoryService_20150416.EnableCAEnrollmentPolicy`
- CLI: `aws ds enable-ca-enrollment-policy`
- boto3: `enable_ca_enrollment_policy` (client `ds`)
- IAM actions: `ds:EnableCAEnrollmentPolicy`

Request (`EnableCAEnrollmentPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | yes | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory for which to enable the CA enrollment policy. |
| `PcaConnectorArn` | string | yes | pattern `^arn:[\w-]+:pca-connector-ad:[\w-]+:[0-9]+:connector\/[0-9a-f]{8}(-[0-9a-f]{4}){3}-[0-9a-f]{12}$` | The Amazon Resource Name (ARN) of the Private Certificate Authority (PCA) connector to use for automatic certificate enrollment. This connector must be properly configured and accessible from the directory.<br>The ARN format is: `arn:aws:pca-connector-ad:region:account-id:connector/connector-id` |

Response (`EnableCAEnrollmentPolicyResult`):

(no members)

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`ClientException`](shapes-1.md#clientexception), [`DirectoryDoesNotExistException`](shapes-1.md#directorydoesnotexistexception), [`DirectoryUnavailableException`](shapes-1.md#directoryunavailableexception), [`EnableAlreadyInProgressException`](shapes-1.md#enablealreadyinprogressexception), [`EntityAlreadyExistsException`](shapes-1.md#entityalreadyexistsexception), [`EntityDoesNotExistException`](shapes-1.md#entitydoesnotexistexception), [`InvalidParameterException`](shapes-1.md#invalidparameterexception), [`ServiceException`](shapes-1.md#serviceexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/directory-service/service/2015-04-16/directory-service-2015-04-16.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_ds.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/ds/2015-04-16/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 6 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/ds/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
