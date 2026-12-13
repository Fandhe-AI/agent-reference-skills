---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/directory-service/service/2015-04-16/directory-service-2015-04-16.json
---

# AWS Directory Service data types (directory-service)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `directory-service`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/directory-service/service/2015-04-16/directory-service-2015-04-16.json#L8529-L8539 (shape `LDAPSType`, lines 8529-8539 of the model file, verbatim):

```json
    "com.amazonaws.directoryservice#LDAPSType": {
      "type": "enum",
      "members": {
        "CLIENT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "Client"
          }
        }
      }
    },
```

## Options / Props

### ADAssessmentLimitExceededException

- Kind: structure (error, client)
- A directory assessment is automatically created when you create a hybrid directory. There are two types of assessments: `CUSTOMER` and `SYSTEM`. Your Amazon Web Services account has a limit of 100 `CUSTOMER` directory assessments.<br>If you attempt to create a hybrid directory; and you already have 100 `CUSTOMER` directory assessments;, you will encounter an error. Delete assessments to free up capacity before trying again.<br>You can request an increase to your `CUSTOMER` directory assessment quota by contacting customer support or delete existing CUSTOMER directory assessments; to free up capacity.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### AccessDeniedException

- Kind: structure (error, client)
- You do not have sufficient access to perform this action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### Assessment

- Kind: structure
- Contains detailed information about a directory assessment, including configuration parameters, status, and validation results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssessmentId` | string | no | pattern `^da-[0-9a-f]{18}$` | The unique identifier of the directory assessment. |
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory associated with this assessment. |
| `DnsName` | string | no | pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+$` | The fully qualified domain name (FQDN) of the Active Directory domain being assessed. |
| `StartTime` | timestamp | no |  | The date and time when the assessment was initiated. |
| `LastUpdateDateTime` | timestamp | no |  | The date and time when the assessment status was last updated. |
| `Status` | string | no |  | The current status of the assessment. Valid values include `SUCCESS`, `FAILED`, `PENDING`, and `IN_PROGRESS`. |
| `StatusCode` | string | no |  | A detailed status code providing additional information about the assessment state. |
| `StatusReason` | string | no |  | A human-readable description of the current assessment status, including any error details or progress information. |
| `CustomerDnsIps` | list<string> | no | length 2..2 | The IP addresses of the DNS servers or domain controllers in your self-managed AD environment. |
| `VpcId` | string | no | pattern `^(vpc-[0-9a-f]{8}\|vpc-[0-9a-f]{17})$` | Contains Amazon VPC information for the `StartADAssessment` operation. |
| `SubnetIds` | list<string> | no |  | A list of subnet identifiers in the Amazon VPC in which the hybrid directory is created. |
| `SecurityGroupIds` | list<string> | no | length 1..1 | The security groups identifiers attached to the network interfaces. |
| `SelfManagedInstanceIds` | list<string> | no | length 2..2 | The identifiers of the self-managed AD instances used to perform the assessment. |
| `ReportType` | string | no |  | The type of assessment report generated. Valid values are `CUSTOMER` and `SYSTEM`. |
| `Version` | string | no |  | The version of the assessment framework used to evaluate your self-managed AD environment. |

### AssessmentConfiguration

- Kind: structure
- Contains configuration parameters required to perform a directory assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerDnsIps` | list<string> | yes | length 2..2 | A list of IP addresses for the DNS servers or domain controllers in your self-managed AD that are tested during the assessment. |
| `DnsName` | string | yes | pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+$` | The fully qualified domain name (FQDN) of the self-managed AD domain to assess. |
| `VpcSettings` | [DirectoryVpcSettings](shapes-1.md#directoryvpcsettings) | yes |  |  |
| `InstanceIds` | list<string> | yes | length 2..2 | The identifiers of the self-managed instances with SSM that are used to perform connectivity and validation tests. |
| `SecurityGroupIds` | list<string> | no | length 1..1 | By default, the service attaches a security group to allow network access to the self-managed nodes in your Amazon VPC. You can optionally supply your own security group that allows network traffic to and from your self-managed domain controllers outside of your Amazon VPC. |

### AssessmentReport

- Kind: structure
- Contains the results of validation tests performed against a specific domain controller during a directory assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DomainControllerIp` | string | no | pattern `^(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$` | The IP address of the domain controller that was tested during the assessment. |
| `Validations` | list<[AssessmentValidation](shapes-1.md#assessmentvalidation)> | no |  | A list of validation results for different test categories performed against this domain controller. |

### AssessmentSummary

- Kind: structure
- Contains summary information about a directory assessment, providing a high-level overview without detailed validation results.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AssessmentId` | string | no | pattern `^da-[0-9a-f]{18}$` | The unique identifier of the directory assessment. |
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory associated with this assessment. |
| `DnsName` | string | no | pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+$` | The fully qualified domain name (FQDN) of the Active Directory domain being assessed. |
| `StartTime` | timestamp | no |  | The date and time when the assessment was initiated. |
| `LastUpdateDateTime` | timestamp | no |  | The date and time when the assessment status was last updated. |
| `Status` | string | no |  | The current status of the assessment. Valid values include `SUCCESS`, `FAILED`, `PENDING`, and `IN_PROGRESS`. |
| `CustomerDnsIps` | list<string> | no | length 2..2 | The IP addresses of the DNS servers or domain controllers in your self-managed AD environment. |
| `ReportType` | string | no |  | The type of assessment report generated. Valid values include `CUSTOMER` and `SYSTEM`. |

### AssessmentValidation

- Kind: structure
- Contains information about a specific validation test performed during a directory assessment.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Category` | string | no |  | The category of the validation test. |
| `Name` | string | no |  | The name of the specific validation test performed within the category. |
| `Status` | string | no |  | The result status of the validation test. Valid values include `SUCCESS`, `FAILED`, `PENDING`, and `IN_PROGRESS`. |
| `StatusCode` | string | no |  | A detailed status code providing additional information about the validation result. |
| `StatusReason` | string | no |  | A human-readable description of the validation result, including any error details or recommendations. |
| `StartTime` | timestamp | no |  | The date and time when the validation test was started. |
| `LastUpdateDateTime` | timestamp | no |  | The date and time when the validation test was completed or last updated. |

### Attribute

- Kind: structure
- Represents a named directory attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | no | length 1.. | The name of the attribute. |
| `Value` | string | no |  | The value of the attribute. |

### AuthenticationFailedException

- Kind: structure (error, client)
- An authentication error occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  | The textual message for the exception. |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` | The identifier of the request that caused the exception. |

### CaEnrollmentPolicyStatus

- Kind: enum

| Value | Description |
|---|---|
| `InProgress` |  |
| `Success` |  |
| `Failed` |  |
| `Disabling` |  |
| `Disabled` |  |
| `Impaired` |  |

### Certificate

- Kind: structure
- Information about the certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateId` | string | no | pattern `^c-[0-9a-f]{10}$` | The identifier of the certificate. |
| `State` | [CertificateState](shapes-1.md#certificatestate) | no |  | The state of the certificate. |
| `StateReason` | string | no |  | Describes a state change for the certificate. |
| `CommonName` | string | no |  | The common name for the certificate. |
| `RegisteredDateTime` | timestamp | no |  | The date and time that the certificate was registered. |
| `ExpiryDateTime` | timestamp | no |  | The date and time when the certificate will expire. |
| `Type` | [CertificateType](shapes-1.md#certificatetype) | no |  | The function that the registered certificate performs. Valid values include `ClientLDAPS` or `ClientCertAuth`. The default value is `ClientLDAPS`. |
| `ClientCertAuthSettings` | [ClientCertAuthSettings](shapes-1.md#clientcertauthsettings) | no |  | A `ClientCertAuthSettings` object that contains client certificate authentication settings. |

### CertificateAlreadyExistsException

- Kind: structure (error, client)
- The certificate has already been registered into the system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### CertificateDoesNotExistException

- Kind: structure (error, client)
- The certificate is not present in the system for describe or deregister activities.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### CertificateInUseException

- Kind: structure (error, client)
- The certificate is being used for the LDAP security connection and cannot be removed without disabling LDAP security.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### CertificateInfo

- Kind: structure
- Contains general information about a certificate.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CertificateId` | string | no | pattern `^c-[0-9a-f]{10}$` | The identifier of the certificate. |
| `CommonName` | string | no |  | The common name for the certificate. |
| `State` | [CertificateState](shapes-1.md#certificatestate) | no |  | The state of the certificate. |
| `ExpiryDateTime` | timestamp | no |  | The date and time when the certificate will expire. |
| `Type` | [CertificateType](shapes-1.md#certificatetype) | no |  | The function that the registered certificate performs. Valid values include `ClientLDAPS` or `ClientCertAuth`. The default value is `ClientLDAPS`. |

### CertificateLimitExceededException

- Kind: structure (error, client)
- The certificate could not be added because the certificate limit has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### CertificateState

- Kind: enum

| Value | Description |
|---|---|
| `Registering` |  |
| `Registered` |  |
| `RegisterFailed` |  |
| `Deregistering` |  |
| `Deregistered` |  |
| `DeregisterFailed` |  |

### CertificateType

- Kind: enum

| Value | Description |
|---|---|
| `ClientCertAuth` |  |
| `ClientLDAPS` |  |

### ClientAuthenticationSettingInfo

- Kind: structure
- Contains information about a client authentication method for a directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | [ClientAuthenticationType](shapes-1.md#clientauthenticationtype) | no |  | The type of client authentication for the specified directory. If no type is specified, a list of all client authentication types that are supported for the directory is retrieved. |
| `Status` | [ClientAuthenticationStatus](shapes-1.md#clientauthenticationstatus) | no |  | Whether the client authentication type is enabled or disabled for the specified directory. |
| `LastUpdatedDateTime` | timestamp | no |  | The date and time when the status of the client authentication type was last updated. |

### ClientAuthenticationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ClientAuthenticationType

- Kind: enum

| Value | Description |
|---|---|
| `SmartCard` |  |
| `SmartCardOrPassword` |  |

### ClientCertAuthSettings

- Kind: structure
- Contains information about the client certificate authentication settings for the `RegisterCertificate` and `DescribeCertificate` operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OCSPUrl` | string | no | length 1..1024; pattern `^(https?\|ftp\|file\|ldaps?)://[-a-zA-Z0-9+&@#/%?=~_\|!:,.;()]*[-a-zA-Z0-9+&@#/%=~_\|()]$` | Specifies the URL of the default OCSP server used to check for revocation status. A secondary value to any OCSP address found in the AIA extension of the user certificate. |

### ClientException

- Kind: structure (error, client)
- A client exception has occurred.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### Computer

- Kind: structure
- Contains information about a computer account in a directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ComputerId` | string | no | length 1..256; pattern `^[&\w+-.@]+$` | The identifier of the computer. |
| `ComputerName` | string | no | length 1..15 | The computer name. |
| `ComputerAttributes` | list<[Attribute](shapes-1.md#attribute)> | no |  | An array of Attribute objects containing the LDAP attributes that belong to the computer account. |

### ConditionalForwarder

- Kind: structure
- Points to a remote domain with which you are setting up a trust relationship. Conditional forwarders are required in order to set up a trust relationship with another domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RemoteDomainName` | string | no | length 0..1024; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The fully qualified domain name (FQDN) of the remote domains pointed to by the conditional forwarder. |
| `DnsIpAddrs` | list<string> | no |  | The IP addresses of the remote DNS server associated with RemoteDomainName. This is the IP address of the DNS server that your conditional forwarder points to. |
| `DnsIpv6Addrs` | list<string> | no |  | The IPv6 addresses of the remote DNS server associated with RemoteDomainName. This is the IPv6 address of the DNS server that your conditional forwarder points to. |
| `ReplicationScope` | [ReplicationScope](shapes-1.md#replicationscope) | no |  | The replication scope of the conditional forwarder. The only allowed value is `Domain`, which will replicate the conditional forwarder to all of the domain controllers for your Amazon Web Services directory. |

### DataAccessStatus

- Kind: enum

| Value | Description |
|---|---|
| `Disabled` |  |
| `Disabling` |  |
| `Enabled` |  |
| `Enabling` |  |
| `Failed` |  |

### DirectoryAlreadyInRegionException

- Kind: structure (error, client)
- The Region you specified is the same Region where the Managed Microsoft AD directory was created. Specify a different Region and try again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### DirectoryAlreadySharedException

- Kind: structure (error, client)
- The specified directory has already been shared with this Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### DirectoryConfigurationStatus

- Kind: enum

| Value | Description |
|---|---|
| `Requested` |  |
| `Updating` |  |
| `Updated` |  |
| `Failed` |  |
| `Default` |  |

### DirectoryConnectSettings

- Kind: structure
- Contains connection settings for creating an AD Connector with the ConnectDirectory action.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | yes | pattern `^(vpc-[0-9a-f]{8}\|vpc-[0-9a-f]{17})$` | The identifier of the VPC in which the AD Connector is created. |
| `SubnetIds` | list<string> | yes |  | A list of subnet identifiers in the VPC in which the AD Connector is created. |
| `CustomerDnsIps` | list<string> | no | model default `[]` | The IP addresses of DNS servers or domain controllers in your self-managed directory. |
| `CustomerDnsIpsV6` | list<string> | no |  | The IPv6 addresses of DNS servers or domain controllers in your self-managed directory. |
| `CustomerUserName` | string | yes | length 1..; pattern `^[a-zA-Z0-9._-]+$` | The user name of an account in your self-managed directory that is used to connect to the directory. This account must have the following permissions:<br>- Read users and groups<br>- Create computer objects<br>- Join computers to the domain |

### DirectoryConnectSettingsDescription

- Kind: structure
- Contains information about an AD Connector directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | no | pattern `^(vpc-[0-9a-f]{8}\|vpc-[0-9a-f]{17})$` | The identifier of the VPC that the AD Connector is in. |
| `SubnetIds` | list<string> | no |  | A list of subnet identifiers in the VPC that the AD Connector is in. |
| `CustomerUserName` | string | no | length 1..; pattern `^[a-zA-Z0-9._-]+$` | The user name of the service account in your self-managed directory. |
| `SecurityGroupId` | string | no | pattern `^(sg-[0-9a-f]{8}\|sg-[0-9a-f]{17})$` | The security group identifier for the AD Connector directory. |
| `AvailabilityZones` | list<string> | no |  | The Availability Zones that the directory is in. |
| `ConnectIps` | list<string> | no |  | The IP addresses of the AD Connector servers. |
| `ConnectIpsV6` | list<string> | no |  | The IPv6 addresses of the AD Connector servers. |

### DirectoryDescription

- Kind: structure
- Contains information about an Directory Service directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The directory identifier. |
| `Name` | string | no | pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+$` | The fully qualified name of the directory. |
| `ShortName` | string | no | pattern `^[^\\/:*?"<>\|.]+[^\\/:*?"<>\|]*$` | The short name of the directory. |
| `Size` | [DirectorySize](shapes-1.md#directorysize) | no |  | The directory size. |
| `Edition` | [DirectoryEdition](shapes-1.md#directoryedition) | no |  | The edition associated with this directory. |
| `Alias` | string | no | length 1..62; pattern `^(?!D-\|d-)([\da-zA-Z]+)([-]*[\da-zA-Z])*$` | The alias for the directory. If no alias exists, the alias is the directory identifier, such as `d-XXXXXXXXXX`. |
| `AccessUrl` | string | no | length 1..128 | The access URL for the directory, such as `http://<alias>.awsapps.com`. If no alias exists, `<alias>` is the directory identifier, such as `d-XXXXXXXXXX`. |
| `Description` | string | no | length 0..128; pattern `^([a-zA-Z0-9_])[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | The description for the directory. |
| `DnsIpAddrs` | list<string> | no |  | The IP addresses of the DNS servers for the directory. For a Simple AD or Microsoft AD directory, these are the IP addresses of the Simple AD or Microsoft AD directory servers. For an AD Connector directory, these are the IP addresses of self-managed directory to which the AD Connector is connected. |
| `DnsIpv6Addrs` | list<string> | no |  | The IPv6 addresses of the DNS servers for the directory. For a Simple AD or Microsoft AD directory, these are the IPv6 addresses of the Simple AD or Microsoft AD directory servers. For an AD Connector directory, these are the IPv6 addresses of the DNS servers or domain controllers in your self-managed directory to which the AD Connector is connected. |
| `Stage` | [DirectoryStage](shapes-1.md#directorystage) | no |  | The current stage of the directory. |
| `ShareStatus` | [ShareStatus](shapes-1.md#sharestatus) | no |  | Current directory status of the shared Managed Microsoft AD directory. |
| `ShareMethod` | [ShareMethod](shapes-1.md#sharemethod) | no |  | The method used when sharing a directory to determine whether the directory should be shared within your Amazon Web Services organization (`ORGANIZATIONS`) or with any Amazon Web Services account by sending a shared directory request (`HANDSHAKE`). |
| `ShareNotes` | string | no | length 0..1024; sensitive | A directory share request that is sent by the directory owner to the directory consumer. The request includes a typed message to help the directory consumer administrator determine whether to approve or reject the share invitation. |
| `LaunchTime` | timestamp | no |  | The date and time when the directory was created. |
| `StageLastUpdatedDateTime` | timestamp | no |  | The date and time when the stage was last updated. |
| `Type` | [DirectoryType](shapes-1.md#directorytype) | no |  | The directory type. |
| `VpcSettings` | [DirectoryVpcSettingsDescription](shapes-1.md#directoryvpcsettingsdescription) | no |  | A DirectoryVpcSettingsDescription object that contains additional information about a directory. Present only for Simple AD and Managed Microsoft AD directories. |
| `ConnectSettings` | [DirectoryConnectSettingsDescription](shapes-1.md#directoryconnectsettingsdescription) | no |  | DirectoryConnectSettingsDescription object that contains additional information about an AD Connector directory. Present only for AD Connector directories. |
| `RadiusSettings` | [RadiusSettings](shapes-1.md#radiussettings) | no |  | Information about the RadiusSettings object configured for this directory. |
| `RadiusStatus` | [RadiusStatus](shapes-1.md#radiusstatus) | no |  | The status of the RADIUS MFA server connection. |
| `StageReason` | string | no |  | Additional information about the directory stage. |
| `SsoEnabled` | boolean | no | model default `false` | Indicates whether single sign-on is enabled for the directory. For more information, see EnableSso and DisableSso. |
| `DesiredNumberOfDomainControllers` | integer | no | range 2.. | The desired number of domain controllers in the directory if the directory is Microsoft AD. |
| `OwnerDirectoryDescription` | [OwnerDirectoryDescription](shapes-1.md#ownerdirectorydescription) | no |  | Describes the Managed Microsoft AD directory in the directory owner account. |
| `RegionsInfo` | [RegionsInfo](shapes-1.md#regionsinfo) | no |  | Lists the Regions where the directory has replicated. |
| `OsVersion` | [OSVersion](shapes-1.md#osversion) | no |  | The operating system (OS) version of the directory. |
| `HybridSettings` | [HybridSettingsDescription](shapes-1.md#hybridsettingsdescription) | no |  | Contains information about the hybrid directory configuration for the directory, including Amazon Web Services System Manager managed node identifiers and DNS IPs. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The network type of the directory. |

### DirectoryDoesNotExistException

- Kind: structure (error, client)
- The specified directory does not exist in the system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### DirectoryEdition

- Kind: enum

| Value | Description |
|---|---|
| `Enterprise` |  |
| `Standard` |  |
| `Hybrid` |  |

### DirectoryInDesiredStateException

- Kind: structure (error, client)
- The directory is already updated to desired update type settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### DirectoryLimitExceededException

- Kind: structure (error, client)
- The maximum number of directories in the region has been reached. You can use the GetDirectoryLimits operation to determine your directory limits in the region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### DirectoryLimits

- Kind: structure
- Contains directory limit information for a Region.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CloudOnlyDirectoriesLimit` | integer | no | range 0.. | The maximum number of cloud directories allowed in the Region. |
| `CloudOnlyDirectoriesCurrentCount` | integer | no | range 0.. | The current number of cloud directories in the Region. |
| `CloudOnlyDirectoriesLimitReached` | boolean | no | model default `false` | Indicates if the cloud directory limit has been reached. |
| `CloudOnlyMicrosoftADLimit` | integer | no | range 0.. | The maximum number of Managed Microsoft AD directories allowed in the region. |
| `CloudOnlyMicrosoftADCurrentCount` | integer | no | range 0.. | The current number of Managed Microsoft AD directories in the region. |
| `CloudOnlyMicrosoftADLimitReached` | boolean | no | model default `false` | Indicates if the Managed Microsoft AD directory limit has been reached. |
| `ConnectedDirectoriesLimit` | integer | no | range 0.. | The maximum number of connected directories allowed in the Region. |
| `ConnectedDirectoriesCurrentCount` | integer | no | range 0.. | The current number of connected directories in the Region. |
| `ConnectedDirectoriesLimitReached` | boolean | no | model default `false` | Indicates if the connected directory limit has been reached. |

### DirectoryNotSharedException

- Kind: structure (error, client)
- The specified directory has not been shared with this Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### DirectorySize

- Kind: enum

| Value | Description |
|---|---|
| `Small` |  |
| `Large` |  |

### DirectorySizeUpdateSettings

- Kind: structure
- Contains the directory size configuration for update operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectorySize` | [DirectorySize](shapes-1.md#directorysize) | no |  | The target directory size for the update operation. |

### DirectoryStage

- Kind: enum

| Value | Description |
|---|---|
| `Requested` |  |
| `Creating` |  |
| `Created` |  |
| `Active` |  |
| `Inoperable` |  |
| `Impaired` |  |
| `Restoring` |  |
| `RestoreFailed` |  |
| `Deleting` |  |
| `Deleted` |  |
| `Failed` |  |
| `Updating` |  |

### DirectoryType

- Kind: enum

| Value | Description |
|---|---|
| `SimpleAD` |  |
| `ADConnector` |  |
| `MicrosoftAD` |  |
| `SharedMicrosoftAD` |  |

### DirectoryUnavailableException

- Kind: structure (error, client)
- The specified directory is unavailable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### DirectoryVpcSettings

- Kind: structure
- Contains VPC information for the CreateDirectory, CreateMicrosoftAD, or CreateHybridAD operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | yes | pattern `^(vpc-[0-9a-f]{8}\|vpc-[0-9a-f]{17})$` | The identifier of the VPC in which to create the directory. |
| `SubnetIds` | list<string> | yes |  | The identifiers of the subnets for the directory servers. The two subnets must be in different Availability Zones. Directory Service creates a directory server and a DNS server in each of these subnets. |

### DirectoryVpcSettingsDescription

- Kind: structure
- Contains information about the directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `VpcId` | string | no | pattern `^(vpc-[0-9a-f]{8}\|vpc-[0-9a-f]{17})$` | The identifier of the VPC that the directory is in. |
| `SubnetIds` | list<string> | no |  | The identifiers of the subnets for the directory servers. |
| `SecurityGroupId` | string | no | pattern `^(sg-[0-9a-f]{8}\|sg-[0-9a-f]{17})$` | The domain controller security group identifier for the directory. |
| `AvailabilityZones` | list<string> | no |  | The list of Availability Zones that the directory is in. |

### DisableAlreadyInProgressException

- Kind: structure (error, client)
- A disable operation for CA enrollment policy is already in progress for this directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### DomainController

- Kind: structure
- Contains information about the domain controllers for a specified directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | Identifier of the directory where the domain controller resides. |
| `DomainControllerId` | string | no | pattern `^dc-[0-9a-f]{10}$` | Identifies a specific domain controller in the directory. |
| `DnsIpAddr` | string | no | pattern `^(?:(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]\|2[0-4][0-9]\|[01]?[0-9][0-9]?)$` | The IP address of the domain controller. |
| `DnsIpv6Addr` | string | no | pattern `^(([0-9a-fA-F]{1,4}:){7,7}[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,7}:\|([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4}\|([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2}\|([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3}\|([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4}\|([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5}\|[0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6})\|:((:[0-9a-fA-F]{1,4}){1,7}\|:)\|fe80:(:[0-9a-fA-F]{0,4}){0,4}%[0-9a-zA-Z]{1,}\|::(ffff(:0{1,4}){0,1}:){0,1}((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\|([0-9a-fA-F]{1,4}:){1,4}:((25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9])\.){3}(25[0-5]\|(2[0-4]\|1{0,1}[0-9]){0,1}[0-9]))$` | The IPv6 address of the domain controller. |
| `VpcId` | string | no | pattern `^(vpc-[0-9a-f]{8}\|vpc-[0-9a-f]{17})$` | The identifier of the VPC that contains the domain controller. |
| `SubnetId` | string | no | pattern `^(subnet-[0-9a-f]{8}\|subnet-[0-9a-f]{17})$` | Identifier of the subnet in the VPC that contains the domain controller. |
| `AvailabilityZone` | string | no |  | The Availability Zone where the domain controller is located. |
| `Status` | [DomainControllerStatus](shapes-1.md#domaincontrollerstatus) | no |  | The status of the domain controller. |
| `StatusReason` | string | no |  | A description of the domain controller state. |
| `LaunchTime` | timestamp | no |  | Specifies when the domain controller was created. |
| `StatusLastUpdatedDateTime` | timestamp | no |  | The date and time that the status was last updated. |

### DomainControllerLimitExceededException

- Kind: structure (error, client)
- The maximum allowed number of domain controllers per directory was exceeded. The default limit per directory is 20 domain controllers.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### DomainControllerStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Active` |  |
| `Impaired` |  |
| `Restoring` |  |
| `Deleting` |  |
| `Deleted` |  |
| `Failed` |  |
| `Updating` |  |

### EnableAlreadyInProgressException

- Kind: structure (error, client)
- An enable operation for CA enrollment policy is already in progress for this directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### EntityAlreadyExistsException

- Kind: structure (error, client)
- The specified entity already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### EntityDoesNotExistException

- Kind: structure (error, client)
- The specified entity could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### EventTopic

- Kind: structure
- Information about Amazon SNS topic and Directory Service directory associations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The Directory ID of an Directory Service directory that will publish status messages to an Amazon SNS topic. |
| `TopicName` | string | no | length 1..256; pattern `^[a-zA-Z0-9_-]+$` | The name of an Amazon SNS topic the receives status messages from the directory. |
| `TopicArn` | string | no |  | The Amazon SNS topic ARN (Amazon Resource Name). |
| `CreatedDateTime` | timestamp | no |  | The date and time of when you associated your directory with the Amazon SNS topic. |
| `Status` | [TopicStatus](shapes-1.md#topicstatus) | no |  | The topic registration status. |

### HybridAdministratorAccountUpdate

- Kind: structure
- Use to recover to the hybrid directory administrator account credentials.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SecretArn` | string | yes | pattern `^arn:aws:secretsmanager:[a-z0-9-]+:\d{12}:secret:[a-zA-Z0-9/_+=.@-]+-[a-zA-Z0-9]{6}$` | The Amazon Resource Name (ARN) of the Amazon Web Services Secrets Manager secret that contains the credentials for the AD administrator user, and enables hybrid domain controllers to join the managed AD domain. For example:<br>`{"customerAdAdminDomainUsername":"carlos_salazar","customerAdAdminDomainPassword":"ExamplePassword123!"}.` |

### HybridCustomerInstancesSettings

- Kind: structure
- Contains configuration settings for self-managed instances with SSM used in hybrid directory operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomerDnsIps` | list<string> | yes | length 2..2 | The IP addresses of the DNS servers or domain controllers in your self-managed AD environment. |
| `InstanceIds` | list<string> | yes | length 2..2 | The identifiers of the self-managed instances with SSM used in hybrid directory. |

### HybridSettingsDescription

- Kind: structure
- Describes the current hybrid directory configuration settings for a directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelfManagedDnsIpAddrs` | list<string> | no |  | The IP addresses of the DNS servers in your self-managed AD environment. |
| `SelfManagedInstanceIds` | list<string> | no | length 2..2 | The identifiers of the self-managed instances with SSM used for hybrid directory operations. |

### HybridUpdateActivities

- Kind: structure
- Contains information about update activities for different components of a hybrid directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `SelfManagedInstances` | list<[HybridUpdateInfoEntry](shapes-1.md#hybridupdateinfoentry)> | no |  | A list of update activities related to the self-managed instances with SSM in the self-managed instances with SSM hybrid directory configuration. |
| `HybridAdministratorAccount` | list<[HybridUpdateInfoEntry](shapes-1.md#hybridupdateinfoentry)> | no |  | A list of update activities related to hybrid directory administrator account changes. |

### HybridUpdateInfoEntry

- Kind: structure
- Contains detailed information about a specific update activity for a hybrid directory component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Status` | [UpdateStatus](shapes-1.md#updatestatus) | no |  | The current status of the update activity. Valid values include `UPDATED`, `UPDATING`, and `UPDATE_FAILED`. |
| `StatusReason` | string | no |  | A human-readable description of the update status, including any error details or progress information. |
| `InitiatedBy` | string | no |  | Specifies if the update was initiated by the customer or Amazon Web Services. |
| `NewValue` | [HybridUpdateValue](shapes-1.md#hybridupdatevalue) | no |  | The new configuration values being applied in this update. |
| `PreviousValue` | [HybridUpdateValue](shapes-1.md#hybridupdatevalue) | no |  | The previous configuration values before this update was applied. |
| `StartTime` | timestamp | no |  | The date and time when the update activity was initiated. |
| `LastUpdatedDateTime` | timestamp | no |  | The date and time when the update activity status was last updated. |
| `AssessmentId` | string | no | pattern `^da-[0-9a-f]{18}$` | The identifier of the assessment performed to validate this update configuration. |

### HybridUpdateType

- Kind: enum

| Value | Description |
|---|---|
| `SelfManagedInstances` |  |
| `HybridAdministratorAccount` |  |

### HybridUpdateValue

- Kind: structure
- Contains the configuration values for a hybrid directory update, including Amazon Web Services System Manager managed node and DNS information.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `InstanceIds` | list<string> | no | length 2..2 | The identifiers of the self-managed instances with SSM in the hybrid directory configuration. |
| `DnsIps` | list<string> | no | length 2..2 | The IP addresses of the DNS servers or domain controllers in the hybrid directory configuration. |

### IncompatibleSettingsException

- Kind: structure (error, client)
- The specified directory setting is not compatible with other settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### InsufficientPermissionsException

- Kind: structure (error, client)
- The account does not have sufficient permission to perform the operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### InvalidCertificateException

- Kind: structure (error, client)
- The certificate PEM that was provided has incorrect encoding.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### InvalidClientAuthStatusException

- Kind: structure (error, client)
- Client authentication is already enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### InvalidLDAPSStatusException

- Kind: structure (error, client)
- The LDAP activities could not be performed because they are limited by the LDAPS status.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### InvalidNextTokenException

- Kind: structure (error, client)
- The `NextToken` value is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### InvalidParameterException

- Kind: structure (error, client)
- One or more parameters are not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### InvalidPasswordException

- Kind: structure (error, client)
- The new password provided by the user does not meet the password complexity requirements defined in your directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### InvalidTargetException

- Kind: structure (error, client)
- The specified shared target is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### IpRoute

- Kind: structure
- Contains the IP address block. This is often the address block of the DNS server used for your self-managed domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CidrIp` | string | no | pattern `^(([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])\.){3}([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])(\/([1-9]\|[1-2][0-9]\|3[0-2]))$` | IP address block in CIDR format, such as 10.0.0.0/24. This is often the address block of the DNS server used for your self-managed domain. For a single IP address, use a CIDR address block with /32. For example, 10.0.0.0/32. |
| `CidrIpv6` | string | no | pattern `^((([0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4})\|(([0-9a-fA-F]{1,4}:){1,7}:)\|(([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4})\|(([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2})\|(([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3})\|(([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4})\|(([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5})\|([0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6}))\|(:((:[0-9a-fA-F]{1,4}){1,7}\|:)))\/(12[0-8]\|1[01][0-9]\|[1-9]?[0-9])$` | IPv6 address block in CIDR format, such as 2001:db8::/32. This is often the address block of the DNS server used for your self-managed domain. For a single IPv6 address, use a CIDR address block with /128. For example, 2001:db8::1/128. |
| `Description` | string | no | length 0..128; pattern `^([a-zA-Z0-9_])[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | Description of the address block. |

### IpRouteInfo

- Kind: structure
- Information about one or more IP address blocks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | Identifier (ID) of the directory associated with the IP addresses. |
| `CidrIp` | string | no | pattern `^(([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])\.){3}([0-9]\|[1-9][0-9]\|1[0-9]{2}\|2[0-4][0-9]\|25[0-5])(\/([1-9]\|[1-2][0-9]\|3[0-2]))$` | IP address block in the IpRoute. |
| `CidrIpv6` | string | no | pattern `^((([0-9a-fA-F]{1,4}:){7}[0-9a-fA-F]{1,4})\|(([0-9a-fA-F]{1,4}:){1,7}:)\|(([0-9a-fA-F]{1,4}:){1,6}:[0-9a-fA-F]{1,4})\|(([0-9a-fA-F]{1,4}:){1,5}(:[0-9a-fA-F]{1,4}){1,2})\|(([0-9a-fA-F]{1,4}:){1,4}(:[0-9a-fA-F]{1,4}){1,3})\|(([0-9a-fA-F]{1,4}:){1,3}(:[0-9a-fA-F]{1,4}){1,4})\|(([0-9a-fA-F]{1,4}:){1,2}(:[0-9a-fA-F]{1,4}){1,5})\|([0-9a-fA-F]{1,4}:((:[0-9a-fA-F]{1,4}){1,6}))\|(:((:[0-9a-fA-F]{1,4}){1,7}\|:)))\/(12[0-8]\|1[01][0-9]\|[1-9]?[0-9])$` | IPv6 address block in the IpRoute. |
| `IpRouteStatusMsg` | [IpRouteStatusMsg](shapes-1.md#iproutestatusmsg) | no |  | The status of the IP address block. |
| `AddedDateTime` | timestamp | no |  | The date and time the address block was added to the directory. |
| `IpRouteStatusReason` | string | no |  | The reason for the IpRouteStatusMsg. |
| `Description` | string | no | length 0..128; pattern `^([a-zA-Z0-9_])[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | Description of the IpRouteInfo. |

### IpRouteLimitExceededException

- Kind: structure (error, client)
- The maximum allowed number of IP addresses was exceeded. The default limit is 100 IP address blocks.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### IpRouteStatusMsg

- Kind: enum

| Value | Description |
|---|---|
| `Adding` |  |
| `Added` |  |
| `Removing` |  |
| `Removed` |  |
| `AddFailed` |  |
| `RemoveFailed` |  |

### LDAPSSettingInfo

- Kind: structure
- Contains general information about the LDAPS settings.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `LDAPSStatus` | [LDAPSStatus](shapes-1.md#ldapsstatus) | no |  | The state of the LDAPS settings. |
| `LDAPSStatusReason` | string | no |  | Describes a state change for LDAPS. |
| `LastUpdatedDateTime` | timestamp | no |  | The date and time when the LDAPS settings were last updated. |

### LDAPSStatus

- Kind: enum

| Value | Description |
|---|---|
| `Enabling` |  |
| `Enabled` |  |
| `EnableFailed` |  |
| `Disabled` |  |

### LDAPSType

- Kind: enum

| Value | Description |
|---|---|
| `Client` |  |

### LogSubscription

- Kind: structure
- Represents a log subscription, which tracks real-time data from a chosen log group to a specified destination.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | Identifier (ID) of the directory that you want to associate with the log subscription. |
| `LogGroupName` | string | no | length 1..512; pattern `^[-._/#A-Za-z0-9]+$` | The name of the log group. |
| `SubscriptionCreatedDateTime` | timestamp | no |  | The date and time that the log subscription was created. |

### NetworkType

- Kind: enum

| Value | Description |
|---|---|
| `Dual-stack` |  |
| `IPv4` |  |
| `IPv6` |  |

### NetworkUpdateSettings

- Kind: structure
- Contains the network configuration for directory update operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | The target network type for the directory update. |
| `CustomerDnsIpsV6` | list<string> | no |  | IPv6 addresses of DNS servers or domain controllers in the self-managed directory. Required only when updating an AD Connector directory. |

### NoAvailableCertificateException

- Kind: structure (error, client)
- Client authentication setup could not be completed because at least one valid certificate must be registered in the system.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### OSUpdateSettings

- Kind: structure
- OS version that the directory needs to be updated to.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OSVersion` | [OSVersion](shapes-1.md#osversion) | no |  | OS version that the directory needs to be updated to. |

### OSVersion

- Kind: enum

| Value | Description |
|---|---|
| `SERVER_2012` |  |
| `SERVER_2019` |  |

### OrganizationsException

- Kind: structure (error, client)
- Exception encountered while trying to access your Amazon Web Services organization.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### OwnerDirectoryDescription

- Kind: structure
- Contains the directory owner account details shared with the directory consumer account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | Identifier of the Managed Microsoft AD directory in the directory owner account. |
| `AccountId` | string | no | pattern `^(\d{12})$` | Identifier of the directory owner account. |
| `DnsIpAddrs` | list<string> | no |  | IP address of the directory’s domain controllers. |
| `DnsIpv6Addrs` | list<string> | no |  | IPv6 addresses of the directory’s domain controllers. |
| `VpcSettings` | [DirectoryVpcSettingsDescription](shapes-1.md#directoryvpcsettingsdescription) | no |  | Information about the VPC settings for the directory. |
| `RadiusSettings` | [RadiusSettings](shapes-1.md#radiussettings) | no |  | Information about the RadiusSettings object server configuration. |
| `RadiusStatus` | [RadiusStatus](shapes-1.md#radiusstatus) | no |  | The status of the RADIUS server. |
| `NetworkType` | [NetworkType](shapes-1.md#networktype) | no |  | Network type of the directory in the directory owner account. |

### RadiusAuthenticationProtocol

- Kind: enum

| Value | Description |
|---|---|
| `PAP` |  |
| `CHAP` |  |
| `MS-CHAPv1` |  |
| `MS-CHAPv2` |  |

### RadiusSettings

- Kind: structure
- Contains information about a Remote Authentication Dial In User Service (RADIUS) server.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `RadiusServers` | list<string> | no |  | The fully qualified domain name (FQDN) or IP addresses of the RADIUS server endpoints, or the FQDN or IP addresses of your RADIUS server load balancer. |
| `RadiusServersIpv6` | list<string> | no |  | The IPv6 addresses of the RADIUS server endpoints or RADIUS server load balancer. |
| `RadiusPort` | integer | no | range 1025..65535 | The port that your RADIUS server is using for communications. Your self-managed network must allow inbound traffic over this port from the Directory Service servers. |
| `RadiusTimeout` | integer | no | range 1..50 | The amount of time, in seconds, to wait for the RADIUS server to respond. |
| `RadiusRetries` | integer | no | range 0..10; model default `0` | The maximum number of times that communication with the RADIUS server is retried after the initial attempt. |
| `SharedSecret` | string | no | length 8..512; pattern `^(\p{LD}\|\p{Punct}\| )+$`; sensitive | Required for enabling RADIUS on the directory. |
| `AuthenticationProtocol` | [RadiusAuthenticationProtocol](shapes-1.md#radiusauthenticationprotocol) | no |  | The protocol specified for your RADIUS endpoints. |
| `DisplayLabel` | string | no | length 1..64 | Not currently used. |
| `UseSameUsername` | boolean | no | model default `false` | Not currently used. |

### RadiusStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Completed` |  |
| `Failed` |  |

### RegionDescription

- Kind: structure
- The replicated Region information for a directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory. |
| `RegionName` | string | no | length 8..32 | The name of the Region. For example, `us-east-1`. |
| `RegionType` | [RegionType](shapes-1.md#regiontype) | no |  | Specifies whether the Region is the primary Region or an additional Region. |
| `Status` | [DirectoryStage](shapes-1.md#directorystage) | no |  | The status of the replication process for the specified Region. |
| `VpcSettings` | [DirectoryVpcSettings](shapes-1.md#directoryvpcsettings) | no |  |  |
| `DesiredNumberOfDomainControllers` | integer | no | range 2.. | The desired number of domain controllers in the specified Region for the specified directory. |
| `LaunchTime` | timestamp | no |  | Specifies when the Region replication began. |
| `StatusLastUpdatedDateTime` | timestamp | no |  | The date and time that the Region status was last updated. |
| `LastUpdatedDateTime` | timestamp | no |  | The date and time that the Region description was last updated. |

### RegionLimitExceededException

- Kind: structure (error, client)
- You have reached the limit for maximum number of simultaneous Region replications per directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### RegionType

- Kind: enum

| Value | Description |
|---|---|
| `Primary` |  |
| `Additional` |  |

### RegionsInfo

- Kind: structure
- Provides information about the Regions that are configured for multi-Region replication.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `PrimaryRegion` | string | no | length 8..32 | The Region where the Managed Microsoft AD directory was originally created. |
| `AdditionalRegions` | list<string> | no |  | Lists the Regions where the directory has been replicated, excluding the primary Region. |

### ReplicationScope

- Kind: enum

| Value | Description |
|---|---|
| `Domain` |  |

### SchemaExtensionInfo

- Kind: structure
- Information about a schema extension.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The identifier of the directory to which the schema extension is applied. |
| `SchemaExtensionId` | string | no | pattern `^e-[0-9a-f]{10}$` | The identifier of the schema extension. |
| `Description` | string | no | length 0..128; pattern `^([a-zA-Z0-9_])[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | A description of the schema extension. |
| `SchemaExtensionStatus` | [SchemaExtensionStatus](shapes-1.md#schemaextensionstatus) | no |  | The current status of the schema extension. |
| `SchemaExtensionStatusReason` | string | no |  | The reason for the `SchemaExtensionStatus`. |
| `StartDateTime` | timestamp | no |  | The date and time that the schema extension started being applied to the directory. |
| `EndDateTime` | timestamp | no |  | The date and time that the schema extension was completed. |

### SchemaExtensionStatus

- Kind: enum

| Value | Description |
|---|---|
| `Initializing` |  |
| `CreatingSnapshot` |  |
| `UpdatingSchema` |  |
| `Replicating` |  |
| `CancelInProgress` |  |
| `RollbackInProgress` |  |
| `Cancelled` |  |
| `Failed` |  |
| `Completed` |  |

### SelectiveAuth

- Kind: enum

| Value | Description |
|---|---|
| `Enabled` |  |
| `Disabled` |  |

### ServiceException

- Kind: structure (error, server)
- An exception has occurred in Directory Service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### Setting

- Kind: structure
- Contains information about the configurable settings for a directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Name` | string | yes | length 1..255; pattern `^[a-zA-Z0-9-/. _]*$` | The name of the directory setting. For example:<br>`TLS_1_0` |
| `Value` | string | yes | length 1..255; pattern `^[a-zA-Z0-9_]*$` | The value of the directory setting for which to retrieve information. For example, for `TLS_1_0`, the valid values are: `Enable` and `Disable`. |

### SettingEntry

- Kind: structure
- Contains information about the specified configurable setting for a directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Type` | string | no |  | The type, or category, of a directory setting. Similar settings have the same type. For example, `Protocol`, `Cipher`, or `Certificate-Based Authentication`. |
| `Name` | string | no | length 1..255; pattern `^[a-zA-Z0-9-/. _]*$` | The name of the directory setting. For example:<br>`TLS_1_0` |
| `AllowedValues` | string | no |  | The valid range of values for the directory setting. These values depend on the `DataType` of your directory. |
| `AppliedValue` | string | no | length 1..255; pattern `^[a-zA-Z0-9_]*$` | The value of the directory setting that is applied to the directory. |
| `RequestedValue` | string | no | length 1..255; pattern `^[a-zA-Z0-9_]*$` | The value that was last requested for the directory setting. |
| `RequestStatus` | [DirectoryConfigurationStatus](shapes-1.md#directoryconfigurationstatus) | no |  | The overall status of the request to update the directory setting request. If the directory setting is deployed in more than one region, and the request fails in any region, the overall status is `Failed`. |
| `RequestDetailedStatus` | map<string, [DirectoryConfigurationStatus](shapes-1.md#directoryconfigurationstatus)> | no |  | Details about the status of the request to update the directory setting. If the directory setting is deployed in more than one region, status is returned for the request in each region where the setting is deployed. |
| `RequestStatusMessage` | string | no |  | The last status message for the directory status request. |
| `LastUpdatedDateTime` | timestamp | no |  | The date and time when the directory setting was last updated. |
| `LastRequestedDateTime` | timestamp | no |  | The date and time when the request to update a directory setting was last submitted. |
| `DataType` | string | no |  | The data type of a directory setting. This is used to define the `AllowedValues` of a setting. For example a data type can be `Boolean`, `DurationInSeconds`, or `Enum`. |

### ShareLimitExceededException

- Kind: structure (error, client)
- The maximum number of Amazon Web Services accounts that you can share with this directory has been reached.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### ShareMethod

- Kind: enum

| Value | Description |
|---|---|
| `ORGANIZATIONS` |  |
| `HANDSHAKE` |  |

### ShareStatus

- Kind: enum

| Value | Description |
|---|---|
| `Shared` |  |
| `PendingAcceptance` |  |
| `Rejected` |  |
| `Rejecting` |  |
| `RejectFailed` |  |
| `Sharing` |  |
| `ShareFailed` |  |
| `Deleted` |  |
| `Deleting` |  |

### ShareTarget

- Kind: structure
- Identifier that contains details about the directory consumer account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64 | Identifier of the directory consumer account. |
| `Type` | [TargetType](shapes-1.md#targettype) | yes |  | Type of identifier to be used in the `Id` field. |

### SharedDirectory

- Kind: structure
- Details about the shared directory in the directory owner account for which the share request in the directory consumer account has been accepted.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OwnerAccountId` | string | no | pattern `^(\d{12})$` | Identifier of the directory owner account, which contains the directory that has been shared to the consumer account. |
| `OwnerDirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | Identifier of the directory in the directory owner account. |
| `ShareMethod` | [ShareMethod](shapes-1.md#sharemethod) | no |  | The method used when sharing a directory to determine whether the directory should be shared within your Amazon Web Services organization (`ORGANIZATIONS`) or with any Amazon Web Services account by sending a shared directory request (`HANDSHAKE`). |
| `SharedAccountId` | string | no | pattern `^(\d{12})$` | Identifier of the directory consumer account that has access to the shared directory (`OwnerDirectoryId`) in the directory owner account. |
| `SharedDirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | Identifier of the shared directory in the directory consumer account. This identifier is different for each directory owner account. |
| `ShareStatus` | [ShareStatus](shapes-1.md#sharestatus) | no |  | Current directory status of the shared Managed Microsoft AD directory. |
| `ShareNotes` | string | no | length 0..1024; sensitive | A directory share request that is sent by the directory owner to the directory consumer. The request includes a typed message to help the directory consumer administrator determine whether to approve or reject the share invitation. |
| `CreatedDateTime` | timestamp | no |  | The date and time that the shared directory was created. |
| `LastUpdatedDateTime` | timestamp | no |  | The date and time that the shared directory was last updated. |

### Snapshot

- Kind: structure
- Describes a directory snapshot.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The directory identifier. |
| `SnapshotId` | string | no | pattern `^s-[0-9a-f]{10}$` | The snapshot identifier. |
| `Type` | [SnapshotType](shapes-1.md#snapshottype) | no |  | The snapshot type. |
| `Name` | string | no | length 0..128; pattern `^([a-zA-Z0-9_])[\\a-zA-Z0-9_@#%*+=:?./!\s-]*$` | The descriptive name of the snapshot. |
| `Status` | [SnapshotStatus](shapes-1.md#snapshotstatus) | no |  | The snapshot status. |
| `StartTime` | timestamp | no |  | The date and time that the snapshot was taken. |

### SnapshotLimitExceededException

- Kind: structure (error, client)
- The maximum number of manual snapshots for the directory has been reached. You can use the GetSnapshotLimits operation to determine the snapshot limits for a directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### SnapshotLimits

- Kind: structure
- Contains manual snapshot limit information for a directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `ManualSnapshotsLimit` | integer | no | range 0.. | The maximum number of manual snapshots allowed. |
| `ManualSnapshotsCurrentCount` | integer | no | range 0.. | The current number of manual snapshots of the directory. |
| `ManualSnapshotsLimitReached` | boolean | no | model default `false` | Indicates if the manual snapshot limit has been reached. |

### SnapshotStatus

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Completed` |  |
| `Failed` |  |

### SnapshotType

- Kind: enum

| Value | Description |
|---|---|
| `Auto` |  |
| `Manual` |  |

### Tag

- Kind: structure
- Metadata assigned to a directory consisting of a key-value pair.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Key` | string | yes | length 1..128; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | Required name of the tag. The string value can be Unicode characters and cannot be prefixed with "aws:". The string can contain only the set of Unicode letters, digits, white-space, '\_', '.', '/', '=', '+', '-', ':', '@'(Java regex: "^([\\p{L}\\p{Z}\\p{N}\_.:/=+\\-]\*)$"). |
| `Value` | string | yes | length 0..256; pattern `^([\p{L}\p{Z}\p{N}_.:/=+\-@]*)$` | The optional value of the tag. The string value can be Unicode characters. The string can contain only the set of Unicode letters, digits, white-space, '\_', '.', '/', '=', '+', '-', ':', '@' (Java regex: "^([\\p{L}\\p{Z}\\p{N}\_.:/=+\\-]\*)$"). |

### TagLimitExceededException

- Kind: structure (error, client)
- The maximum allowed number of tags was exceeded.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### TargetType

- Kind: enum

| Value | Description |
|---|---|
| `ACCOUNT` |  |

### TopicStatus

- Kind: enum

| Value | Description |
|---|---|
| `Registered` |  |
| `Topic not found` |  |
| `Failed` |  |
| `Deleted` |  |

### Trust

- Kind: structure
- Describes a trust relationship between an Managed Microsoft AD directory and an external domain.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `DirectoryId` | string | no | pattern `^d-[0-9a-f]{10}$` | The Directory ID of the Amazon Web Services directory involved in the trust relationship. |
| `TrustId` | string | no | pattern `^t-[0-9a-f]{10}$` | The unique ID of the trust relationship. |
| `RemoteDomainName` | string | no | length 0..1024; pattern `^([a-zA-Z0-9]+[\\.-])+([a-zA-Z0-9])+[.]?$` | The Fully Qualified Domain Name (FQDN) of the external domain involved in the trust relationship. |
| `TrustType` | [TrustType](shapes-1.md#trusttype) | no |  | The trust relationship type. `Forest` is the default. |
| `TrustDirection` | [TrustDirection](shapes-1.md#trustdirection) | no |  | The trust relationship direction. |
| `TrustState` | [TrustState](shapes-1.md#truststate) | no |  | The trust relationship state. |
| `CreatedDateTime` | timestamp | no |  | The date and time that the trust relationship was created. |
| `LastUpdatedDateTime` | timestamp | no |  | The date and time that the trust relationship was last updated. |
| `StateLastUpdatedDateTime` | timestamp | no |  | The date and time that the TrustState was last updated. |
| `TrustStateReason` | string | no |  | The reason for the TrustState. |
| `SelectiveAuth` | [SelectiveAuth](shapes-1.md#selectiveauth) | no |  | Current state of selective authentication for the trust. |

### TrustDirection

- Kind: enum

| Value | Description |
|---|---|
| `One-Way: Outgoing` |  |
| `One-Way: Incoming` |  |
| `Two-Way` |  |

### TrustState

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Created` |  |
| `Verifying` |  |
| `VerifyFailed` |  |
| `Verified` |  |
| `Updating` |  |
| `UpdateFailed` |  |
| `Updated` |  |
| `Deleting` |  |
| `Deleted` |  |
| `Failed` |  |

### TrustType

- Kind: enum

| Value | Description |
|---|---|
| `Forest` |  |
| `External` |  |

### UnshareTarget

- Kind: structure
- Identifier that contains details about the directory consumer account with whom the directory is being unshared.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | yes | length 1..64 | Identifier of the directory consumer account. |
| `Type` | [TargetType](shapes-1.md#targettype) | yes |  | Type of identifier to be used in the Id field. |

### UnsupportedOperationException

- Kind: structure (error, client)
- The operation is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### UnsupportedSettingsException

- Kind: structure (error, client)
- The specified directory setting is not supported.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

### UpdateInfoEntry

- Kind: structure
- An entry of update information related to a requested update type.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Region` | string | no | length 8..32 | The name of the Region. |
| `Status` | [UpdateStatus](shapes-1.md#updatestatus) | no |  | The status of the update performed on the directory. |
| `StatusReason` | string | no |  | The reason for the current status of the update type activity. |
| `InitiatedBy` | string | no |  | This specifies if the update was initiated by the customer or by the service team. |
| `NewValue` | [UpdateValue](shapes-1.md#updatevalue) | no |  | The new value of the target setting. |
| `PreviousValue` | [UpdateValue](shapes-1.md#updatevalue) | no |  | The old value of the target setting. |
| `StartTime` | timestamp | no |  | The start time of the `UpdateDirectorySetup` for the particular type. |
| `LastUpdatedDateTime` | timestamp | no |  | The last updated date and time of a particular directory setting. |

### UpdateStatus

- Kind: enum

| Value | Description |
|---|---|
| `Updated` |  |
| `Updating` |  |
| `UpdateFailed` |  |

### UpdateType

- Kind: enum

| Value | Description |
|---|---|
| `OS` |  |
| `NETWORK` |  |
| `SIZE` |  |

### UpdateValue

- Kind: structure
- The value for a given type of `UpdateSettings`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `OSUpdateSettings` | [OSUpdateSettings](shapes-1.md#osupdatesettings) | no |  | The OS update related settings. |

### UserDoesNotExistException

- Kind: structure (error, client)
- The user provided a username that does not exist in your directory.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | string | no |  |  |
| `RequestId` | string | no | pattern `^([A-Fa-f0-9]{8}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{4}-[A-Fa-f0-9]{12})$` |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/directory-service/service/2015-04-16/directory-service-2015-04-16.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
