---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kms/service/2014-11-01/kms-2014-11-01.json
---

# AWS Key Management Service data types (kms)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `kms`.

Snippet taken from https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kms/service/2014-11-01/kms-2014-11-01.json#L2704-L2714 (shape `DryRunModifierType`, lines 2704-2714 of the model file, verbatim):

```json
    "com.amazonaws.kms#DryRunModifierType": {
      "type": "enum",
      "members": {
        "IGNORE_CIPHERTEXT": {
          "target": "smithy.api#Unit",
          "traits": {
            "smithy.api#enumValue": "IGNORE_CIPHERTEXT"
          }
        }
      }
    },
```

## Options / Props

### AlgorithmSpec

- Kind: enum

| Value | Description |
|---|---|
| `RSAES_PKCS1_V1_5` |  |
| `RSAES_OAEP_SHA_1` |  |
| `RSAES_OAEP_SHA_256` |  |
| `RSA_AES_KEY_WRAP_SHA_1` |  |
| `RSA_AES_KEY_WRAP_SHA_256` |  |
| `SM2PKE` |  |

### AliasListEntry

- Kind: structure
- Contains information about an alias.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AliasName` | string | no | length 1..256; pattern `^[a-zA-Z0-9:/_-]+$` | String that contains the alias. This value begins with `alias/`. |
| `AliasArn` | string | no | length 20..2048 | String that contains the key ARN. |
| `TargetKeyId` | string | no | length 1..2048 | String that contains the key identifier of the KMS key associated with the alias. |
| `CreationDate` | timestamp | no |  | Date and time that the alias was most recently created in the account and Region. Formatted as Unix time. |
| `LastUpdatedDate` | timestamp | no |  | Date and time that the alias was most recently associated with a KMS key in the account and Region. Formatted as Unix time. |

### AlreadyExistsException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because it attempted to create a resource that already exists.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CloudHsmClusterInUseException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the specified CloudHSM cluster is already associated with an CloudHSM key store in the account, or it shares a backup history with an CloudHSM key store in the account. Each CloudHSM key store in the account must be associated with a different CloudHSM cluster.<br>CloudHSM clusters that share a backup history have the same cluster certificate. To view the cluster certificate of an CloudHSM cluster, use the [DescribeClusters](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/API_DescribeClusters.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CloudHsmClusterInvalidConfigurationException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the associated CloudHSM cluster did not meet the configuration requirements for an CloudHSM key store.<br>- The CloudHSM cluster must be configured with private subnets in at least two different Availability Zones in the Region.<br>- The [security group for the cluster](https://docs.aws.amazon.com/cloudhsm/latest/userguide/configure-sg.html) (cloudhsm-cluster-\<cluster-id>-sg) must include inbound rules and outbound rules that allow TCP traffic on ports 2223-2225. The Source in the inbound rules and the Destination in the outbound rules must match the security group ID. These rules are set by default when you create the CloudHSM cluster. Do not delete or change them. To get information about a particular security group, use the [DescribeSecurityGroups](https://docs.aws.amazon.com/AWSEC2/latest/APIReference/API_DescribeSecurityGroups.html) operation.<br>- The CloudHSM cluster must contain at least as many HSMs as the operation requires. To add HSMs, use the CloudHSM [CreateHsm](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/API_CreateHsm.html) operation.<br>For the CreateCustomKeyStore, UpdateCustomKeyStore, and CreateKey operations, the CloudHSM cluster must have at least two active HSMs, each in a different Availability Zone. For the ConnectCustomKeyStore operation, the CloudHSM must contain at least one active HSM.<br>For information about the requirements for an CloudHSM cluster that is associated with an CloudHSM key store, see [Assemble the Prerequisites](https://docs.aws.amazon.com/kms/latest/developerguide/create-keystore.html#before-keystore) in the Key Management Service Developer Guide. For information about creating a private subnet for an CloudHSM cluster, see [Create a Private Subnet](https://docs.aws.amazon.com/cloudhsm/latest/userguide/create-subnets.html) in the CloudHSM User Guide. For information about cluster security groups, see [Configure a Default Security Group](https://docs.aws.amazon.com/cloudhsm/latest/userguide/configure-sg.html) in the CloudHSM User Guide .

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CloudHsmClusterNotActiveException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the CloudHSM cluster associated with the CloudHSM key store is not active. Initialize and activate the cluster and try the command again. For detailed instructions, see [Getting Started](https://docs.aws.amazon.com/cloudhsm/latest/userguide/getting-started.html) in the CloudHSM User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CloudHsmClusterNotFoundException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because KMS cannot find the CloudHSM cluster with the specified cluster ID. Retry the request with a different cluster ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CloudHsmClusterNotRelatedException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the specified CloudHSM cluster has a different cluster certificate than the original cluster. You cannot use the operation to specify an unrelated cluster for an CloudHSM key store.<br>Specify an CloudHSM cluster that shares a backup history with the original cluster. This includes clusters that were created from a backup of the current cluster, and clusters that were created from the same backup that produced the current cluster.<br>CloudHSM clusters that share a backup history have the same cluster certificate. To view the cluster certificate of an CloudHSM cluster, use the [DescribeClusters](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/API_DescribeClusters.html) operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConflictException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because an automatic rotation of this key is currently in progress or scheduled to begin within the next 20 minutes.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ConnectionErrorCodeType

- Kind: enum

| Value | Description |
|---|---|
| `INVALID_CREDENTIALS` |  |
| `CLUSTER_NOT_FOUND` |  |
| `NETWORK_ERRORS` |  |
| `INTERNAL_ERROR` |  |
| `INSUFFICIENT_CLOUDHSM_HSMS` |  |
| `USER_LOCKED_OUT` |  |
| `USER_NOT_FOUND` |  |
| `USER_LOGGED_IN` |  |
| `SUBNET_NOT_FOUND` |  |
| `INSUFFICIENT_FREE_ADDRESSES_IN_SUBNET` |  |
| `XKS_PROXY_ACCESS_DENIED` |  |
| `XKS_PROXY_NOT_REACHABLE` |  |
| `XKS_VPC_ENDPOINT_SERVICE_NOT_FOUND` |  |
| `XKS_PROXY_INVALID_RESPONSE` |  |
| `XKS_PROXY_INVALID_CONFIGURATION` |  |
| `XKS_VPC_ENDPOINT_SERVICE_INVALID_CONFIGURATION` |  |
| `XKS_PROXY_TIMED_OUT` |  |
| `XKS_PROXY_INVALID_TLS_CONFIGURATION` |  |

### ConnectionStateType

- Kind: enum

| Value | Description |
|---|---|
| `CONNECTED` |  |
| `CONNECTING` |  |
| `FAILED` |  |
| `DISCONNECTED` |  |
| `DISCONNECTING` |  |

### CustomKeyStoreHasCMKsException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the custom key store contains KMS keys. After verifying that you do not need to use the KMS keys, use the ScheduleKeyDeletion operation to delete the KMS keys. After they are deleted, you can delete the custom key store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CustomKeyStoreInvalidStateException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because of the `ConnectionState` of the custom key store. To get the `ConnectionState` of a custom key store, use the DescribeCustomKeyStores operation.<br>This exception is thrown under the following conditions:<br>- You requested the ConnectCustomKeyStore operation on a custom key store with a `ConnectionState` of `DISCONNECTING` or `FAILED`. This operation is valid for all other `ConnectionState` values. To reconnect a custom key store in a `FAILED` state, disconnect it (DisconnectCustomKeyStore), then connect it (`ConnectCustomKeyStore`).<br>- You requested the CreateKey operation in a custom key store that is not connected. This operations is valid only when the custom key store `ConnectionState` is `CONNECTED`.<br>- You requested the DisconnectCustomKeyStore operation on a custom key store with a `ConnectionState` of `DISCONNECTING` or `DISCONNECTED`. This operation is valid for all other `ConnectionState` values.<br>- You requested the UpdateCustomKeyStore or DeleteCustomKeyStore operation on a custom key store that is not disconnected. `UpdateCustomKeyStore` can be called on a custom key store in the `CONNECTED` state only to update `NewCustomKeyStoreName`. For all other properties, the custom key store `ConnectionState` must be `DISCONNECTED`.<br>- You requested the GenerateRandom operation in an CloudHSM key store that is not connected. This operation is valid only when the CloudHSM key store `ConnectionState` is `CONNECTED`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CustomKeyStoreNameInUseException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the specified custom key store name is already assigned to another custom key store in the account. Try again with a custom key store name that is unique in the account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CustomKeyStoreNotFoundException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because KMS cannot find a custom key store with the specified key store name or ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### CustomKeyStoreType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_CLOUDHSM` |  |
| `EXTERNAL_KEY_STORE` |  |

### CustomKeyStoresListEntry

- Kind: structure
- Contains information about each custom key store in the custom key store list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomKeyStoreId` | string | no | length 1..64 | A unique identifier for the custom key store. |
| `CustomKeyStoreName` | string | no | length 1..256 | The user-specified friendly name for the custom key store. |
| `CloudHsmClusterId` | string | no | length 19..24; pattern `^cluster-[2-7a-zA-Z]{11,16}$` | A unique identifier for the CloudHSM cluster that is associated with an CloudHSM key store. This field appears only when the `CustomKeyStoreType` is `AWS_CLOUDHSM`. |
| `TrustAnchorCertificate` | string | no | length 1..5000 | The trust anchor certificate of the CloudHSM cluster associated with an CloudHSM key store. When you [initialize the cluster](https://docs.aws.amazon.com/cloudhsm/latest/userguide/initialize-cluster.html#sign-csr), you create this certificate and save it in the `customerCA.crt` file.<br>This field appears only when the `CustomKeyStoreType` is `AWS_CLOUDHSM`. |
| `ConnectionState` | [ConnectionStateType](shapes-1.md#connectionstatetype) | no |  | Indicates whether the custom key store is connected to its backing key store. For an CloudHSM key store, the `ConnectionState` indicates whether it is connected to its CloudHSM cluster. For an external key store, the `ConnectionState` indicates whether it is connected to the external key store proxy that communicates with your external key manager.<br>You can create and use KMS keys in your custom key stores only when its `ConnectionState` is `CONNECTED`.<br>The `ConnectionState` value is `DISCONNECTED` only if the key store has never been connected or you use the DisconnectCustomKeyStore operation to disconnect it. If the value is `CONNECTED` but you are having trouble using the custom key store, make sure that the backing key store is reachable and active. For an CloudHSM key store, verify that its associated CloudHSM cluster is active and contains at least one active HSM. For an external key store, verify that the external key store proxy and external key manager are connected and enabled.<br>A value of `FAILED` indicates that an attempt to connect was unsuccessful. The `ConnectionErrorCode` field in the response indicates the cause of the failure. For help resolving a connection failure, see [Troubleshooting a custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/fix-keystore.html) in the Key Management Service Developer Guide. |
| `ConnectionErrorCode` | [ConnectionErrorCodeType](shapes-1.md#connectionerrorcodetype) | no |  | Describes the connection error. This field appears in the response only when the `ConnectionState` is `FAILED`.<br>Many failures can be resolved by updating the properties of the custom key store. To update a custom key store, disconnect it (DisconnectCustomKeyStore), correct the errors (UpdateCustomKeyStore), and try to connect again (ConnectCustomKeyStore). For additional help resolving these errors, see [How to Fix a Connection Failure](https://docs.aws.amazon.com/kms/latest/developerguide/fix-keystore.html#fix-keystore-failed) in Key Management Service Developer Guide.<br>All custom key stores:<br>- `INTERNAL_ERROR` — KMS could not complete the request due to an internal error. Retry the request. For `ConnectCustomKeyStore` requests, disconnect the custom key store before trying to connect again.<br>- `NETWORK_ERRORS` — Network errors are preventing KMS from connecting the custom key store to its backing key store.<br>CloudHSM key stores:<br>- `CLUSTER_NOT_FOUND` — KMS cannot find the CloudHSM cluster with the specified cluster ID.<br>- `INSUFFICIENT_CLOUDHSM_HSMS` — The associated CloudHSM cluster does not contain any active HSMs. To connect a custom key store to its CloudHSM cluster, the cluster must contain at least one active HSM.<br>- `INSUFFICIENT_FREE_ADDRESSES_IN_SUBNET` — At least one private subnet associated with the CloudHSM cluster doesn't have any available IP addresses. A CloudHSM key store connection requires one free IP address in each of the associated private subnets, although two are preferable. For details, see [How to Fix a Connection Failure](https://docs.aws.amazon.com/kms/latest/developerguide/fix-keystore.html#fix-keystore-failed) in the Key Management Service Developer Guide.<br>- `INVALID_CREDENTIALS` — The `KeyStorePassword` for the custom key store doesn't match the current password of the `kmsuser` crypto user in the CloudHSM cluster. Before you can connect your custom key store to its CloudHSM cluster, you must change the `kmsuser` account password and update the `KeyStorePassword` value for the custom key store.<br>- `SUBNET_NOT_FOUND` — A subnet in the CloudHSM cluster configuration was deleted. If KMS cannot find all of the subnets in the cluster configuration, attempts to connect the custom key store to the CloudHSM cluster fail. To fix this error, create a cluster from a recent backup and associate it with your custom key store. (This process creates a new cluster configuration with a VPC and private subnets.) For details, see [How to Fix a Connection Failure](https://docs.aws.amazon.com/kms/latest/developerguide/fix-keystore.html#fix-keystore-failed) in the Key Management Service Developer Guide.<br>- `USER_LOCKED_OUT` — The `kmsuser` CU account is locked out of the associated CloudHSM cluster due to too many failed password attempts. Before you can connect your custom key store to its CloudHSM cluster, you must change the `kmsuser` account password and update the key store password value for the custom key store.<br>- `USER_LOGGED_IN` — The `kmsuser` CU account is logged into the associated CloudHSM cluster. This prevents KMS from rotating the `kmsuser` account password and logging into the cluster. Before you can connect your custom key store to its CloudHSM cluster, you must log the `kmsuser` CU out of the cluster. If you changed the `kmsuser` password to log into the cluster, you must also and update the key store password value for the custom key store. For help, see [How to Log Out and Reconnect](https://docs.aws.amazon.com/kms/latest/developerguide/fix-keystore.html#login-kmsuser-2) in the Key Management Service Developer Guide.<br>- `USER_NOT_FOUND` — KMS cannot find a `kmsuser` CU account in the associated CloudHSM cluster. Before you can connect your custom key store to its CloudHSM cluster, you must create a `kmsuser` CU account in the cluster, and then update the key store password value for the custom key store.<br>External key stores:<br>- `INVALID_CREDENTIALS` — One or both of the `XksProxyAuthenticationCredential` values is not valid on the specified external key store proxy.<br>- `XKS_PROXY_ACCESS_DENIED` — KMS requests are denied access to the external key store proxy. If the external key store proxy has authorization rules, verify that they permit KMS to communicate with the proxy on your behalf.<br>- `XKS_PROXY_INVALID_CONFIGURATION` — A configuration error is preventing the external key store from connecting to its proxy. Verify the value of the `XksProxyUriPath`.<br>- `XKS_PROXY_INVALID_RESPONSE` — KMS cannot interpret the response from the external key store proxy. If you see this connection error code repeatedly, notify your external key store proxy vendor.<br>- `XKS_PROXY_INVALID_TLS_CONFIGURATION` — KMS cannot connect to the external key store proxy because the TLS configuration is invalid. Verify that the XKS proxy supports TLS 1.2 or 1.3. Also, verify that the TLS certificate is not expired, and that it matches the hostname in the `XksProxyUriEndpoint` value, and that it is signed by a certificate authority included in the [Trusted Certificate Authorities](https://github.com/aws/aws-kms-xksproxy-api-spec/blob/main/TrustedCertificateAuthorities) list.<br>- `XKS_PROXY_NOT_REACHABLE` — KMS can't communicate with your external key store proxy. Verify that the `XksProxyUriEndpoint` and `XksProxyUriPath` are correct. Use the tools for your external key store proxy to verify that the proxy is active and available on its network. Also, verify that your external key manager instances are operating properly. Connection attempts fail with this connection error code if the proxy reports that all external key manager instances are unavailable.<br>- `XKS_PROXY_TIMED_OUT` — KMS can connect to the external key store proxy, but the proxy does not respond to KMS in the time allotted. If you see this connection error code repeatedly, notify your external key store proxy vendor.<br>- `XKS_VPC_ENDPOINT_SERVICE_INVALID_CONFIGURATION` — The Amazon VPC endpoint service configuration doesn't conform to the requirements for an KMS external key store.<br>- The VPC endpoint service must be an endpoint service for interface endpoints in the caller's Amazon Web Services account.<br>- It must have a network load balancer (NLB) connected to at least two subnets, each in a different Availability Zone.<br>- The `Allow principals` list must include the KMS service principal for the Region, `cks.kms.<region>.amazonaws.com`, such as `cks.kms.us-east-1.amazonaws.com`.<br>- It must not require [acceptance](https://docs.aws.amazon.com/vpc/latest/privatelink/create-endpoint-service.html) of connection requests.<br>- It must have a private DNS name. The private DNS name for an external key store with `VPC_ENDPOINT_SERVICE` connectivity must be unique in its Amazon Web Services Region.<br>- The domain of the private DNS name must have a [verification status](https://docs.aws.amazon.com/vpc/latest/privatelink/verify-domains.html) of `verified`.<br>- The [TLS certificate](https://docs.aws.amazon.com/elasticloadbalancing/latest/network/create-tls-listener.html) specifies the private DNS hostname at which the endpoint is reachable.<br>- `XKS_VPC_ENDPOINT_SERVICE_NOT_FOUND` — KMS can't find the VPC endpoint service that it uses to communicate with the external key store proxy. Verify that the `XksProxyVpcEndpointServiceName` is correct and the KMS service principal has service consumer permissions on the Amazon VPC endpoint service. |
| `CreationDate` | timestamp | no |  | The date and time when the custom key store was created. |
| `CustomKeyStoreType` | [CustomKeyStoreType](shapes-1.md#customkeystoretype) | no |  | Indicates the type of the custom key store. `AWS_CLOUDHSM` indicates a custom key store backed by an CloudHSM cluster. `EXTERNAL_KEY_STORE` indicates a custom key store backed by an external key store proxy and external key manager outside of Amazon Web Services. |
| `XksProxyConfiguration` | [XksProxyConfigurationType](shapes-1.md#xksproxyconfigurationtype) | no |  | Configuration settings for the external key store proxy (XKS proxy). The external key store proxy translates KMS requests into a format that your external key manager can understand. The proxy configuration includes connection information that KMS requires.<br>This field appears only when the `CustomKeyStoreType` is `EXTERNAL_KEY_STORE`. |

### CustomerMasterKeySpec

- Kind: enum
- Deprecated: This enum has been deprecated. Instead, use the KeySpec enum.

| Value | Description |
|---|---|
| `RSA_2048` |  |
| `RSA_3072` |  |
| `RSA_4096` |  |
| `ECC_NIST_P256` |  |
| `ECC_NIST_P384` |  |
| `ECC_NIST_P521` |  |
| `ECC_SECG_P256K1` |  |
| `SYMMETRIC_DEFAULT` |  |
| `HMAC_224` |  |
| `HMAC_256` |  |
| `HMAC_384` |  |
| `HMAC_512` |  |
| `SM2` |  |

### DataKeyPairSpec

- Kind: enum

| Value | Description |
|---|---|
| `RSA_2048` |  |
| `RSA_3072` |  |
| `RSA_4096` |  |
| `ECC_NIST_P256` |  |
| `ECC_NIST_P384` |  |
| `ECC_NIST_P521` |  |
| `ECC_SECG_P256K1` |  |
| `SM2` |  |
| `ECC_NIST_EDWARDS25519` |  |
| `ML_KEM_512` |  |
| `ML_KEM_768` |  |
| `ML_KEM_1024` |  |
| `ML_DSA_44` |  |
| `ML_DSA_65` |  |
| `ML_DSA_87` |  |

### DataKeySpec

- Kind: enum

| Value | Description |
|---|---|
| `AES_256` |  |
| `AES_128` |  |

### DependencyTimeoutException

- Kind: structure (error, server, HTTP 503)
- The system timed out while trying to fulfill the request. You can retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DisabledException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because the specified KMS key is not enabled.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### DryRunModifierType

- Kind: enum

| Value | Description |
|---|---|
| `IGNORE_CIPHERTEXT` |  |

### DryRunOperationException

- Kind: structure (error, client, HTTP 412)
- The request was rejected because the DryRun parameter was specified.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### EncapsulationAlgorithmSpec

- Kind: enum

| Value | Description |
|---|---|
| `ML_KEM` |  |

### EncryptionAlgorithmSpec

- Kind: enum

| Value | Description |
|---|---|
| `SYMMETRIC_DEFAULT` |  |
| `RSAES_OAEP_SHA_1` |  |
| `RSAES_OAEP_SHA_256` |  |
| `SM2PKE` |  |

### ExpirationModelType

- Kind: enum

| Value | Description |
|---|---|
| `KEY_MATERIAL_EXPIRES` |  |
| `KEY_MATERIAL_DOES_NOT_EXPIRE` |  |

### ExpiredImportTokenException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the specified import token is expired. Use GetParametersForImport to get a new import token and public key, use the new public key to encrypt the key material, and then try the request again.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### GrantConstraints

- Kind: structure
- Use this structure to allow [cryptographic operations](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#cryptographic-operations) in the grant only when the operation request meets the specified constraints.<br>KMS supports the following grant constraints:<br>- `EncryptionContextEquals` and `EncryptionContextSubset` — These encryption context constraints apply only to cryptographic operations that support an encryption context, that is, all cryptographic operations with a symmetric KMS key. Encryption context grant constraints are not applied to operations that do not support an encryption context, such as cryptographic operations with asymmetric KMS keys and management operations, such as DescribeKey or RetireGrant.<br>Important:<br>In a cryptographic operation, the encryption context in the decryption operation must be an exact, case-sensitive match for the keys and values in the encryption context of the encryption operation. Only the order of the pairs can vary.<br>However, in a grant constraint, the key in each key-value pair is not case sensitive, but the value is case sensitive.<br>To avoid confusion, do not use multiple encryption context pairs that differ only by case. To require a fully case-sensitive encryption context, use the `kms:EncryptionContext:` and `kms:EncryptionContextKeys` conditions in an IAM or key policy. For details, see [kms:EncryptionContext:context-key](https://docs.aws.amazon.com/kms/latest/developerguide/conditions-kms.html#conditions-kms-encryption-context) in the Key Management Service Developer Guide .<br>- `SourceArn` — This grant constraint allows the permissions in the grant only when the request is made on behalf of a specific Amazon Web Services resource, identified by its [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). This is effectively the same as having the [aws:SourceArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-sourcearn) global condition key in the grant. The SourceArn constraint is supported on grants for all types of KMS keys and can also be applied to the DescribeKey operation when specified in the request. However, it does not apply to RetireGrant operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionContextSubset` | map<string, string> | no |  | A list of key-value pairs that must be included in the encryption context of the [cryptographic operation](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#cryptographic-operations) request. The grant allows the cryptographic operation only when the encryption context in the request includes the key-value pairs specified in this constraint, although it can include additional key-value pairs. |
| `EncryptionContextEquals` | map<string, string> | no |  | A list of key-value pairs that must match the encryption context in the [cryptographic operation](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#cryptographic-operations) request. The grant allows the operation only when the encryption context in the request is the same as the encryption context specified in this constraint. |
| `SourceArn` | string | no | length 20..512; pattern `^arn:aws[a-z0-9-]*:[a-z0-9-]+:[a-z0-9-]*:[0-9]{12}:.+$` | The [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of an Amazon Web Services resource on behalf of which the request is made. This is effectively the same as having the [aws:SourceArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-sourcearn) global condition key in the grant. The SourceArn constraint ensures that the principal can use the KMS key only when the request is made on behalf of the specified resource. |

### GrantListEntry

- Kind: structure
- Contains information about a grant.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | no | length 1..2048 | The unique identifier for the KMS key to which the grant applies. |
| `GrantId` | string | no | length 1..128 | The unique identifier for the grant. |
| `Name` | string | no | length 1..256; pattern `^[a-zA-Z0-9:/_-]+$` | The friendly name that identifies the grant. If a name was provided in the CreateGrant request, that name is returned. Otherwise this value is null. |
| `CreationDate` | timestamp | no |  | The date and time when the grant was created. |
| `GranteePrincipal` | string | no | length 1..256; pattern `^[\w+=,.@:/-]+$` | The identity that gets the permissions in the grant.<br>When a grant is created with the `GranteePrincipal` field, the `ListGrants` response usually contains the user or role designated as the grantee principal in the grant. However, if the grantee principal is an Amazon Web Services service, the `GranteePrincipal` field contains an Amazon Web Services [service principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-services), which might correspond to several different grantee principals, such as an IAM user, IAM role, or Amazon Web Services account. |
| `RetiringPrincipal` | string | no | length 1..256; pattern `^[\w+=,.@:/-]+$` | The principal that can retire the grant. |
| `IssuingAccount` | string | no | length 1..256; pattern `^[\w+=,.@:/-]+$` | The Amazon Web Services account under which the grant was issued. |
| `Operations` | list<[GrantOperation](shapes-1.md#grantoperation)> | no |  | The list of operations permitted by the grant. |
| `Constraints` | [GrantConstraints](shapes-1.md#grantconstraints) | no |  | The constraints on the grant, such as encryption context pairs or a SourceArn, that restrict the subsequent operations the grant allows. |
| `GranteeServicePrincipal` | string | no | length 1..128; pattern `^([A-Za-z0-9\-]+)\.([A-Za-z0-9\-]+)(\.[A-Za-z0-9\-]+)+$` | The Amazon Web Services [service principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-services) that gets the permissions in the grant. |
| `RetiringServicePrincipal` | string | no | length 1..128; pattern `^([A-Za-z0-9\-]+)\.([A-Za-z0-9\-]+)(\.[A-Za-z0-9\-]+)+$` | The Amazon Web Services [service principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-services) that can retire the grant. |

### GrantOperation

- Kind: enum

| Value | Description |
|---|---|
| `Decrypt` |  |
| `Encrypt` |  |
| `GenerateDataKey` |  |
| `GenerateDataKeyWithoutPlaintext` |  |
| `ReEncryptFrom` |  |
| `ReEncryptTo` |  |
| `Sign` |  |
| `Verify` |  |
| `GetPublicKey` |  |
| `CreateGrant` |  |
| `RetireGrant` |  |
| `DescribeKey` |  |
| `GenerateDataKeyPair` |  |
| `GenerateDataKeyPairWithoutPlaintext` |  |
| `GenerateMac` |  |
| `VerifyMac` |  |
| `DeriveSharedSecret` |  |
| `Encapsulate` |  |
| `Decapsulate` |  |

### ImportState

- Kind: enum

| Value | Description |
|---|---|
| `IMPORTED` |  |
| `PENDING_IMPORT` |  |

### ImportType

- Kind: enum

| Value | Description |
|---|---|
| `NEW_KEY_MATERIAL` |  |
| `EXISTING_KEY_MATERIAL` |  |

### IncludeKeyMaterial

- Kind: enum

| Value | Description |
|---|---|
| `ALL_KEY_MATERIAL` |  |
| `ROTATIONS_ONLY` |  |

### IncorrectKeyException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the specified KMS key cannot decrypt the data. The `KeyId` in a Decrypt request and the `SourceKeyId` in a ReEncrypt request must identify the same KMS key that was used to encrypt the ciphertext.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IncorrectKeyMaterialException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the key material in the request is, expired, invalid, or does not meet expectations. For example, it is not the same key material that was previously imported or KMS expected new key material but the key material being imported is already associated with the KMS key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### IncorrectTrustAnchorException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the trust anchor certificate in the request to create an CloudHSM key store is not the trust anchor certificate for the specified CloudHSM cluster.<br>When you [initialize the CloudHSM cluster](https://docs.aws.amazon.com/cloudhsm/latest/userguide/initialize-cluster.html#sign-csr), you create the trust anchor certificate and save it in the `customerCA.crt` file.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidAliasNameException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the specified alias name is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidArnException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because a specified ARN, or an ARN in a key policy, is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidCiphertextException

- Kind: structure (error, client, HTTP 400)
- From the Decrypt or ReEncrypt operation, the request was rejected because the specified ciphertext, or additional authenticated data incorporated into the ciphertext, such as the encryption context, is corrupted, missing, or otherwise invalid.<br>From the ImportKeyMaterial operation, the request was rejected because KMS could not decrypt the encrypted (wrapped) key material.<br>From the Decapsulate operation, the request was rejected because the length of the `SharedSecretCiphertextBlob` is inconsistent with the specified ML-KEM key spec.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidGrantIdException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the specified `GrantId` is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidGrantTokenException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the specified grant token is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidImportTokenException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the provided import token is invalid or is associated with a different KMS key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidKeyUsageException

- Kind: structure (error, client, HTTP 400)
- The request was rejected for one of the following reasons:<br>- The `KeyUsage` value of the KMS key is incompatible with the API operation.<br>- The encryption algorithm or signing algorithm specified for the operation is incompatible with the type of key material in the KMS key `(KeySpec`).<br>For encrypting, decrypting, re-encrypting, and generating data keys, the `KeyUsage` must be `ENCRYPT_DECRYPT`. For signing and verifying messages, the `KeyUsage` must be `SIGN_VERIFY`. For generating and verifying message authentication codes (MACs), the `KeyUsage` must be `GENERATE_VERIFY_MAC`. For deriving key agreement secrets, the `KeyUsage` must be `KEY_AGREEMENT`. For encapsulating and decapsulating shared secrets, the `KeyUsage` must be `ENCAPSULATE_DECAPSULATE`. To find the `KeyUsage` of a KMS key, use the DescribeKey operation.<br>To find the encryption or signing algorithms supported for a particular KMS key, use the DescribeKey operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidMarkerException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the marker that specifies where pagination should next begin is not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSInternalException

- Kind: structure (error, server, HTTP 500)
- The request was rejected because an internal exception occurred. The request can be retried.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSInvalidMacException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the HMAC verification failed. HMAC verification fails when the HMAC computed by using the specified message, HMAC KMS key, and MAC algorithm does not match the HMAC specified in the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSInvalidSignatureException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the signature verification failed. Signature verification fails when it cannot confirm that signature was produced by signing the specified message with the specified KMS key and signing algorithm.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KMSInvalidStateException

- Kind: structure (error, client, HTTP 409)
- The request was rejected because the state of the specified resource is not valid for this request.<br>This exceptions means one of the following:<br>- The key state of the KMS key is not compatible with the operation.<br>To find the key state, use the DescribeKey operation. For more information about which key states are compatible with each KMS operation, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide .<br>- For cryptographic operations on KMS keys in custom key stores, this exception represents a general failure with many possible causes. To identify the cause, see the error message that accompanies the exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KeyAgreementAlgorithmSpec

- Kind: enum

| Value | Description |
|---|---|
| `ECDH` |  |

### KeyEncryptionMechanism

- Kind: enum

| Value | Description |
|---|---|
| `RSAES_OAEP_SHA_256` |  |

### KeyLastUsageData

- Kind: structure
- Contains usage information about the last time the KMS key was used for a successful cryptographic operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Operation` | [KeyLastUsageTrackingOperation](shapes-1.md#keylastusagetrackingoperation) | no |  | The last successful cryptographic operation the KMS key was used for. Absent if the key has not been used since KMS began tracking. |
| `Timestamp` | timestamp | no |  | The date and time when the KMS key was most recently used for a successful cryptographic operation. Absent if the key has not been used since KMS began tracking. |
| `CloudTrailEventId` | string | no |  | The CloudTrail `eventId` associated with the last successful cryptographic operation. Absent if the key has not been used since KMS began tracking. |
| `KmsRequestId` | string | no |  | The KMS request ID associated with the last successful cryptographic operation. Absent if the key has not been used since KMS began tracking. |

### KeyLastUsageTrackingOperation

- Kind: enum

| Value | Description |
|---|---|
| `Decrypt` |  |
| `DeriveSharedSecret` |  |
| `Encrypt` |  |
| `GenerateDataKey` |  |
| `GenerateDataKeyPair` |  |
| `GenerateDataKeyPairWithoutPlaintext` |  |
| `GenerateDataKeyWithoutPlaintext` |  |
| `GenerateMac` |  |
| `ReEncrypt` |  |
| `Sign` |  |
| `Verify` |  |
| `VerifyMac` |  |
| `Encapsulate` |  |
| `Decapsulate` |  |

### KeyListEntry

- Kind: structure
- Contains information about each entry in the key list.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | no | length 1..2048 | Unique identifier of the key. |
| `KeyArn` | string | no | length 20..2048 | ARN of the key. |

### KeyManagerType

- Kind: enum

| Value | Description |
|---|---|
| `AWS` |  |
| `CUSTOMER` |  |

### KeyMaterialState

- Kind: enum

| Value | Description |
|---|---|
| `NON_CURRENT` |  |
| `CURRENT` |  |
| `PENDING_ROTATION` |  |
| `PENDING_MULTI_REGION_IMPORT_AND_ROTATION` |  |

### KeyMetadata

- Kind: structure
- Contains metadata about a KMS key.<br>This data type is used as a response element for the CreateKey, DescribeKey, and ReplicateKey operations.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AWSAccountId` | string | no |  | The twelve-digit account ID of the Amazon Web Services account that owns the KMS key. |
| `KeyId` | string | yes | length 1..2048 | The globally unique identifier for the KMS key. |
| `Arn` | string | no | length 20..2048 | The Amazon Resource Name (ARN) of the KMS key. For examples, see [Key Management Service (KMS)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html#arn-syntax-kms) in the Example ARNs section of the Amazon Web Services General Reference. |
| `CreationDate` | timestamp | no |  | The date and time when the KMS key was created. |
| `Enabled` | boolean | no | model default `false` | Specifies whether the KMS key is enabled. When `KeyState` is `Enabled` this value is true, otherwise it is false. |
| `Description` | string | no | length 0..8192 | The description of the KMS key. |
| `KeyUsage` | [KeyUsageType](shapes-1.md#keyusagetype) | no |  | The [cryptographic operations](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#cryptographic-operations) for which you can use the KMS key. |
| `KeyState` | [KeyState](shapes-1.md#keystate) | no |  | The current status of the KMS key.<br>For more information about how key state affects the use of a KMS key, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide. |
| `DeletionDate` | timestamp | no |  | The date and time after which KMS deletes this KMS key. This value is present only when the KMS key is scheduled for deletion, that is, when its `KeyState` is `PendingDeletion`.<br>When the primary key in a multi-Region key is scheduled for deletion but still has replica keys, its key state is `PendingReplicaDeletion` and the length of its waiting period is displayed in the `PendingDeletionWindowInDays` field. |
| `ValidTo` | timestamp | no |  | The earliest time at which any imported key material permanently associated with this KMS key expires. When a key material expires, KMS deletes the key material and the KMS key becomes unusable. This value is present only for KMS keys whose `Origin` is `EXTERNAL` and the `ExpirationModel` is `KEY_MATERIAL_EXPIRES`, otherwise this value is omitted. |
| `Origin` | [OriginType](shapes-1.md#origintype) | no |  | The source of the key material for the KMS key. When this value is `AWS_KMS`, KMS created the key material. When this value is `EXTERNAL`, the key material was imported or the KMS key doesn't have any key material. When this value is `AWS_CLOUDHSM`, the key material was created in the CloudHSM cluster associated with a custom key store. |
| `CustomKeyStoreId` | string | no | length 1..64 | A unique identifier for the [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html) that contains the KMS key. This field is present only when the KMS key is created in a custom key store. |
| `CloudHsmClusterId` | string | no | length 19..24; pattern `^cluster-[2-7a-zA-Z]{11,16}$` | The cluster ID of the CloudHSM cluster that contains the key material for the KMS key. When you create a KMS key in an CloudHSM [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html), KMS creates the key material for the KMS key in the associated CloudHSM cluster. This field is present only when the KMS key is created in an CloudHSM key store. |
| `ExpirationModel` | [ExpirationModelType](shapes-1.md#expirationmodeltype) | no |  | Specifies whether the KMS key's key material expires. This value is present only when `Origin` is `EXTERNAL`, otherwise this value is omitted. |
| `KeyManager` | [KeyManagerType](shapes-1.md#keymanagertype) | no |  | The manager of the KMS key. KMS keys in your Amazon Web Services account are either customer managed or Amazon Web Services managed. For more information about the difference, see [KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#kms_keys) in the Key Management Service Developer Guide. |
| `CustomerMasterKeySpec` | [CustomerMasterKeySpec](shapes-1.md#customermasterkeyspec) | no | deprecated: This field has been deprecated. Instead, use the KeySpec field. | Instead, use the `KeySpec` field.<br>The `KeySpec` and `CustomerMasterKeySpec` fields have the same value. We recommend that you use the `KeySpec` field in your code. However, to avoid breaking changes, KMS supports both fields. |
| `KeySpec` | [KeySpec](shapes-1.md#keyspec) | no |  | Describes the type of key material in the KMS key. |
| `EncryptionAlgorithms` | list<[EncryptionAlgorithmSpec](shapes-1.md#encryptionalgorithmspec)> | no |  | The encryption algorithms that the KMS key supports. You cannot use the KMS key with other encryption algorithms within KMS.<br>This value is present only when the `KeyUsage` of the KMS key is `ENCRYPT_DECRYPT`. |
| `SigningAlgorithms` | list<[SigningAlgorithmSpec](shapes-1.md#signingalgorithmspec)> | no |  | The signing algorithms that the KMS key supports. You cannot use the KMS key with other signing algorithms within KMS.<br>This field appears only when the `KeyUsage` of the KMS key is `SIGN_VERIFY`. |
| `KeyAgreementAlgorithms` | list<[KeyAgreementAlgorithmSpec](shapes-1.md#keyagreementalgorithmspec)> | no |  | The key agreement algorithm used to derive a shared secret. |
| `EncapsulationAlgorithms` | list<[EncapsulationAlgorithmSpec](shapes-1.md#encapsulationalgorithmspec)> | no |  | The key encapsulation algorithm that the KMS key supports. This field appears only for KMS keys with a `KeyUsage` value of `ENCAPSULATE_DECAPSULATE`. |
| `MultiRegion` | boolean | no |  | Indicates whether the KMS key is a multi-Region (`True`) or regional (`False`) key. This value is `True` for multi-Region primary and replica keys and `False` for regional KMS keys.<br>For more information about multi-Region keys, see [Multi-Region keys in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html) in the Key Management Service Developer Guide. |
| `MultiRegionConfiguration` | [MultiRegionConfiguration](shapes-1.md#multiregionconfiguration) | no |  | Lists the primary and replica keys in same multi-Region key. This field is present only when the value of the `MultiRegion` field is `True`.<br>For more information about any listed KMS key, use the DescribeKey operation.<br>- `MultiRegionKeyType` indicates whether the KMS key is a `PRIMARY` or `REPLICA` key.<br>- `PrimaryKey` displays the key ARN and Region of the primary key. This field displays the current KMS key if it is the primary key.<br>- `ReplicaKeys` displays the key ARNs and Regions of all replica keys. This field includes the current KMS key if it is a replica key. |
| `PendingDeletionWindowInDays` | integer | no | range 1..365 | The waiting period before the primary key in a multi-Region key is deleted. This waiting period begins when the last of its replica keys is deleted. This value is present only when the `KeyState` of the KMS key is `PendingReplicaDeletion`. That indicates that the KMS key is the primary key in a multi-Region key, it is scheduled for deletion, and it still has existing replica keys.<br>When a single-Region KMS key or a multi-Region replica key is scheduled for deletion, its deletion date is displayed in the `DeletionDate` field. However, when the primary key in a multi-Region key is scheduled for deletion, its waiting period doesn't begin until all of its replica keys are deleted. This value displays that waiting period. When the last replica key in the multi-Region key is deleted, the `KeyState` of the scheduled primary key changes from `PendingReplicaDeletion` to `PendingDeletion` and the deletion date appears in the `DeletionDate` field. |
| `MacAlgorithms` | list<[MacAlgorithmSpec](shapes-1.md#macalgorithmspec)> | no |  | The message authentication code (MAC) algorithm that the HMAC KMS key supports.<br>This value is present only when the `KeyUsage` of the KMS key is `GENERATE_VERIFY_MAC`. |
| `XksKeyConfiguration` | [XksKeyConfigurationType](shapes-1.md#xkskeyconfigurationtype) | no |  | Information about the external key that is associated with a KMS key in an external key store.<br>For more information, see [External key](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-external.html#concept-external-key) in the Key Management Service Developer Guide. |
| `CurrentKeyMaterialId` | string | no | length 64..64; pattern `^[a-f0-9]+$` | Identifies the current key material. This value is present for symmetric encryption keys with `AWS_KMS` or `EXTERNAL` origin. These KMS keys support automatic or on-demand key rotation and can have multiple key materials associated with them. KMS uses the current key material for both encryption and decryption, and the non-current key material for decryption operations only. |

### KeySpec

- Kind: enum

| Value | Description |
|---|---|
| `RSA_2048` |  |
| `RSA_3072` |  |
| `RSA_4096` |  |
| `ECC_NIST_P256` |  |
| `ECC_NIST_P384` |  |
| `ECC_NIST_P521` |  |
| `ECC_SECG_P256K1` |  |
| `SYMMETRIC_DEFAULT` |  |
| `HMAC_224` |  |
| `HMAC_256` |  |
| `HMAC_384` |  |
| `HMAC_512` |  |
| `SM2` |  |
| `ML_DSA_44` |  |
| `ML_DSA_65` |  |
| `ML_DSA_87` |  |
| `ECC_NIST_EDWARDS25519` |  |
| `ML_KEM_512` |  |
| `ML_KEM_768` |  |
| `ML_KEM_1024` |  |

### KeyState

- Kind: enum

| Value | Description |
|---|---|
| `Creating` |  |
| `Enabled` |  |
| `Disabled` |  |
| `PendingDeletion` |  |
| `PendingImport` |  |
| `PendingReplicaDeletion` |  |
| `Unavailable` |  |
| `Updating` |  |

### KeyUnavailableException

- Kind: structure (error, server, HTTP 500)
- The request was rejected because the specified KMS key was not available. You can retry the request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### KeyUsageType

- Kind: enum

| Value | Description |
|---|---|
| `SIGN_VERIFY` |  |
| `ENCRYPT_DECRYPT` |  |
| `GENERATE_VERIFY_MAC` |  |
| `KEY_AGREEMENT` |  |
| `ENCAPSULATE_DECAPSULATE` |  |

### LimitExceededException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because a length constraint or quota was exceeded. For more information, see [Quotas](https://docs.aws.amazon.com/kms/latest/developerguide/limits.html) in the Key Management Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MacAlgorithmSpec

- Kind: enum

| Value | Description |
|---|---|
| `HMAC_SHA_224` |  |
| `HMAC_SHA_256` |  |
| `HMAC_SHA_384` |  |
| `HMAC_SHA_512` |  |

### MalformedPolicyDocumentException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the specified policy is not syntactically or semantically correct.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### MessageType

- Kind: enum

| Value | Description |
|---|---|
| `RAW` |  |
| `DIGEST` |  |
| `EXTERNAL_MU` |  |
| `PRE_HASH` |  |

### MultiRegionConfiguration

- Kind: structure
- Describes the configuration of this multi-Region key. This field appears only when the KMS key is a primary or replica of a multi-Region key.<br>For more information about any listed KMS key, use the DescribeKey operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `MultiRegionKeyType` | [MultiRegionKeyType](shapes-1.md#multiregionkeytype) | no |  | Indicates whether the KMS key is a `PRIMARY` or `REPLICA` key. |
| `PrimaryKey` | [MultiRegionKey](shapes-1.md#multiregionkey) | no |  | Displays the key ARN and Region of the primary key. This field includes the current KMS key if it is the primary key. |
| `ReplicaKeys` | list<[MultiRegionKey](shapes-1.md#multiregionkey)> | no |  | displays the key ARNs and Regions of all replica keys. This field includes the current KMS key if it is a replica key. |

### MultiRegionKey

- Kind: structure
- Describes the primary or replica key in a multi-Region key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Arn` | string | no | length 20..2048 | Displays the key ARN of a primary or replica key of a multi-Region key. |
| `Region` | string | no | length 1..32; pattern `^([a-z]+-){2,3}\d+$` | Displays the Amazon Web Services Region of a primary or replica key in a multi-Region key. |

### MultiRegionKeyType

- Kind: enum

| Value | Description |
|---|---|
| `PRIMARY` |  |
| `REPLICA` |  |

### NotFoundException

- Kind: structure (error, client, HTTP 404)
- The request was rejected because the specified entity or resource could not be found.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### OriginType

- Kind: enum

| Value | Description |
|---|---|
| `AWS_KMS` |  |
| `EXTERNAL` |  |
| `AWS_CLOUDHSM` |  |
| `EXTERNAL_KEY_STORE` |  |

### RecipientInfo

- Kind: structure
- Contains information about the party that receives the response from the API operation.<br>This data type is designed to support Amazon Web Services Nitro Enclaves and Amazon Web Services NitroTPM, which lets you create an attested environment in Amazon EC2. For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see [Cryptographic attestation support in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) in the Key Management Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyEncryptionAlgorithm` | [KeyEncryptionMechanism](shapes-1.md#keyencryptionmechanism) | no |  | The encryption algorithm that KMS should use with the public key for an Amazon Web Services Nitro Enclave or NitroTPM to encrypt plaintext values for the response. The only valid value is `RSAES_OAEP_SHA_256`. |
| `AttestationDocument` | blob | no | length 1..262144 | The attestation document for an Amazon Web Services Nitro Enclave or a NitroTPM. This document includes the enclave's public key. |

### ResourceOwnerType

- Kind: enum
- Identifies whose KMS keys ListKeys lists. `SELF` identifies the KMS keys in your Amazon Web Services account. `OTHER_ACCOUNTS_VIA_RAM` identifies the KMS keys that other Amazon Web Services accounts shared with your Amazon Web Services account through Resource Access Manager (RAM).

| Value | Description |
|---|---|
| `SELF` |  |
| `OTHER_ACCOUNTS_VIA_RAM` |  |

### RotationType

- Kind: enum

| Value | Description |
|---|---|
| `AUTOMATIC` |  |
| `ON_DEMAND` |  |

### RotationsListEntry

- Kind: structure
- Each entry contains information about one of the key materials associated with a KMS key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | no | length 1..2048 | Unique identifier of the key. |
| `KeyMaterialId` | string | no | length 64..64; pattern `^[a-f0-9]+$` | Unique identifier of the key material. |
| `KeyMaterialDescription` | string | no | length 0..256; pattern `^[a-zA-Z0-9:/_\s.-]+$` | User-specified description of the key material. This field is only present for symmetric encryption KMS keys with `EXTERNAL` origin. |
| `ImportState` | [ImportState](shapes-1.md#importstate) | no |  | Indicates if the key material is currently imported into KMS. It has two possible values: `IMPORTED` or `PENDING_IMPORT`. This field is only present for symmetric encryption KMS keys with `EXTERNAL` origin. |
| `KeyMaterialState` | [KeyMaterialState](shapes-1.md#keymaterialstate) | no |  | There are four possible values for this field: `CURRENT`, `NON_CURRENT`, `PENDING_MULTI_REGION_IMPORT_AND_ROTATION` and `PENDING_ROTATION`. KMS uses `CURRENT` key material for both encryption and decryption and `NON_CURRENT` key material only for decryption. `PENDING_ROTATION` identifies key material that has been imported for on-demand key rotation but the rotation hasn't completed. The key material state `PENDING_MULTI_REGION_IMPORT_AND_ROTATION` is unique to multi-region, symmetric encryption keys with imported key material. It indicates key material that has been imported into the primary Region key but not all of the replica Region keys. When this key material is imported in to all of the replica Region keys, the key material state will change to `PENDING_ROTATION`. Key material in `PENDING_MULTI_REGION_IMPORT_AND_ROTATION` or `PENDING_ROTATION` state is not permanently associated with the KMS key. You can delete this key material and import different key material in its place. The `PENDING_MULTI_REGION_IMPORT_AND_ROTATION` and `PENDING_ROTATION` values are only used in symmetric encryption keys with imported key material. The other values, `CURRENT` and `NON_CURRENT`, are used for all KMS keys that support automatic or on-demand key rotation. |
| `ExpirationModel` | [ExpirationModelType](shapes-1.md#expirationmodeltype) | no |  | Indicates if the key material is configured to automatically expire. There are two possible values for this field: `KEY_MATERIAL_EXPIRES` and `KEY_MATERIAL_DOES_NOT_EXPIRE`. For any key material that expires, the expiration date and time is indicated in `ValidTo`. This field is only present for symmetric encryption KMS keys with `EXTERNAL` origin. |
| `ValidTo` | timestamp | no |  | Date and time at which the key material expires. This field is only present for symmetric encryption KMS keys with `EXTERNAL` origin in rotation list entries with an `ExpirationModel` value of `KEY_MATERIAL_EXPIRES`. |
| `RotationDate` | timestamp | no |  | Date and time that the key material rotation completed. Formatted as Unix time. This field is not present for the first key material or an imported key material in `PENDING_ROTATION` state. |
| `RotationType` | [RotationType](shapes-1.md#rotationtype) | no |  | Identifies whether the key material rotation was a scheduled [automatic rotation](https://docs.aws.amazon.com/kms/latest/developerguide/rotating-keys-enable-disable.html) or an [on-demand rotation](https://docs.aws.amazon.com/kms/latest/developerguide/rotating-keys-on-demand.html). This field is not present for the first key material or an imported key material in `PENDING_ROTATION` state. |

### SigningAlgorithmSpec

- Kind: enum

| Value | Description |
|---|---|
| `RSASSA_PSS_SHA_256` |  |
| `RSASSA_PSS_SHA_384` |  |
| `RSASSA_PSS_SHA_512` |  |
| `RSASSA_PKCS1_V1_5_SHA_256` |  |
| `RSASSA_PKCS1_V1_5_SHA_384` |  |
| `RSASSA_PKCS1_V1_5_SHA_512` |  |
| `ECDSA_SHA_256` |  |
| `ECDSA_SHA_384` |  |
| `ECDSA_SHA_512` |  |
| `SM2DSA` |  |
| `ML_DSA_SHAKE_256` |  |
| `ED25519_SHA_512` |  |
| `ED25519_PH_SHA_512` |  |

### Tag

- Kind: structure
- A key-value pair. A tag consists of a tag key and a tag value. Tag keys and tag values are both required, but tag values can be empty (null) strings.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>For information about the rules that apply to tag keys and tag values, see [User-Defined Tag Restrictions](https://docs.aws.amazon.com/awsaccountbilling/latest/aboutv2/allocation-tag-restrictions.html) in the Amazon Web Services Billing and Cost Management User Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `TagKey` | string | yes | length 1..128 | The key of the tag. |
| `TagValue` | string | yes | length 0..256 | The value of the tag. |

### TagException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because one or more tags are not valid.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnsupportedOperationException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because a specified parameter is not supported or a specified resource is not valid for this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### WrappingKeySpec

- Kind: enum

| Value | Description |
|---|---|
| `RSA_2048` |  |
| `RSA_3072` |  |
| `RSA_4096` |  |
| `SM2` |  |

### XksKeyAlreadyInUseException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the (`XksKeyId`) is already associated with another KMS key in this external key store. Each KMS key in an external key store must be associated with a different external key.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### XksKeyConfigurationType

- Kind: structure
- Information about the [external key](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-external.html#concept-external-key)that is associated with a KMS key in an external key store.<br>This element appears in a CreateKey or DescribeKey response only for a KMS key in an external key store.<br>The external key is a symmetric encryption key that is hosted by an external key manager outside of Amazon Web Services. When you use the KMS key in an external key store in a cryptographic operation, the cryptographic operation is performed in the external key manager using the specified external key. For more information, see [External key](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-external.html#concept-external-key) in the Key Management Service Developer Guide.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Id` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_.]+$` | The ID of the external key in its external key manager. This is the ID that the external key store proxy uses to identify the external key. |

### XksKeyInvalidConfigurationException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the external key specified by the `XksKeyId` parameter did not meet the configuration requirements for an external key store.<br>The external key must be an AES-256 symmetric key that is enabled and performs encryption and decryption.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### XksKeyNotFoundException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the external key store proxy could not find the external key. This exception is thrown when the value of the `XksKeyId` parameter doesn't identify a key in the external key manager associated with the external key proxy.<br>Verify that the `XksKeyId` represents an existing key in the external key manager. Use the key identifier that the external key store proxy uses to identify the key. For details, see the documentation provided with your external key store proxy or key manager.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### XksProxyAuthenticationCredentialType

- Kind: structure
- KMS uses the authentication credential to sign requests that it sends to the external key store proxy (XKS proxy) on your behalf. You establish these credentials on your external key store proxy and report them to KMS.<br>The `XksProxyAuthenticationCredential` includes two required elements.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AccessKeyId` | string | yes | length 20..30; pattern `^[A-Z2-7]+$`; sensitive | A unique identifier for the raw secret access key. |
| `RawSecretAccessKey` | string | yes | length 43..64; pattern `^[a-zA-Z0-9\/+=]+$`; sensitive | A secret string of 43-64 characters. Valid characters are a-z, A-Z, 0-9, /, +, and =. |

### XksProxyConfigurationType

- Kind: structure
- Detailed information about the external key store proxy (XKS proxy). Your external key store proxy translates KMS requests into a format that your external key manager can understand. These fields appear in a DescribeCustomKeyStores response only when the `CustomKeyStoreType` is `EXTERNAL_KEY_STORE`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Connectivity` | [XksProxyConnectivityType](shapes-1.md#xksproxyconnectivitytype) | no |  | Indicates whether the external key store proxy uses a public endpoint or an Amazon VPC endpoint service to communicate with KMS. |
| `AccessKeyId` | string | no | length 20..30; pattern `^[A-Z2-7]+$`; sensitive | The part of the external key store [proxy authentication credential](https://docs.aws.amazon.com/kms/latest/APIReference/API_CreateCustomKeyStore.html#KMS-CreateCustomKeyStore-request-XksProxyAuthenticationCredential) that uniquely identifies the secret access key. |
| `UriEndpoint` | string | no | length 10..128; pattern `^https://[a-zA-Z0-9.-]+$` | The URI endpoint for the external key store proxy.<br>If the external key store proxy has a public endpoint, it is displayed here.<br>If the external key store proxy uses an Amazon VPC endpoint service name, this field displays the private DNS name associated with the VPC endpoint service. |
| `UriPath` | string | no | length 10..128; pattern `^(/[a-zA-Z0-9\/_-]+/kms/xks/v\d{1,2})$\|^(/kms/xks/v\d{1,2})$` | The path to the external key store proxy APIs. |
| `VpcEndpointServiceName` | string | no | length 20..64; pattern `^(com\|eu)\.amazonaws\.vpce\.([a-z]+-){2,3}\d+\.vpce-svc-[0-9a-z]+$` | The Amazon VPC endpoint service used to communicate with the external key store proxy. This field appears only when the external key store proxy uses an Amazon VPC endpoint service to communicate with KMS. |
| `VpcEndpointServiceOwner` | string | no | length 12..12; pattern `^[0-9]{12}$` | The Amazon Web Services account ID that owns the Amazon VPC endpoint service used to communicate with the external key store proxy (XKS). This field appears only when the XKS uses an VPC endpoint service to communicate with KMS. |

### XksProxyConnectivityType

- Kind: enum

| Value | Description |
|---|---|
| `PUBLIC_ENDPOINT` |  |
| `VPC_ENDPOINT_SERVICE` |  |

### XksProxyIncorrectAuthenticationCredentialException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the proxy credentials failed to authenticate to the specified external key store proxy. The specified external key store proxy rejected a status request from KMS due to invalid credentials. This can indicate an error in the credentials or in the identification of the external key store proxy.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### XksProxyInvalidConfigurationException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the external key store proxy is not configured correctly. To identify the cause, see the error message that accompanies the exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### XksProxyInvalidResponseException

- Kind: structure (error, client, HTTP 400)
- KMS cannot interpret the response it received from the external key store proxy. The problem might be a poorly constructed response, but it could also be a transient network issue. If you see this error repeatedly, report it to the proxy vendor.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### XksProxyUriEndpointInUseException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the `XksProxyUriEndpoint` is already associated with another external key store in this Amazon Web Services Region. To identify the cause, see the error message that accompanies the exception.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### XksProxyUriInUseException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the concatenation of the `XksProxyUriEndpoint` and `XksProxyUriPath` is already associated with another external key store in this Amazon Web Services Region. Each external key store in a Region must use a unique external key store proxy API address.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### XksProxyUriUnreachableException

- Kind: structure (error, client, HTTP 400)
- KMS was unable to reach the specified `XksProxyUriPath`. The path must be reachable before you create the external key store or update its settings.<br>This exception is also thrown when the external key store proxy response to a `GetHealthStatus` request indicates that all external key manager instances are unavailable.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### XksProxyVpcEndpointServiceInUseException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the specified Amazon VPC endpoint service is already associated with another external key store in this Amazon Web Services Region. Each external key store in a Region must use a different Amazon VPC endpoint service.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### XksProxyVpcEndpointServiceInvalidConfigurationException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because the Amazon VPC endpoint service configuration does not fulfill the requirements for an external key store. To identify the cause, see the error message that accompanies the exception and [review the requirements](https://docs.aws.amazon.com/kms/latest/developerguide/vpc-connectivity.html#xks-vpc-requirements) for Amazon VPC endpoint service connectivity for an external key store.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### XksProxyVpcEndpointServiceNotFoundException

- Kind: structure (error, client, HTTP 400)
- The request was rejected because KMS could not find the specified VPC endpoint service. Use DescribeCustomKeyStores to verify the VPC endpoint service name for the external key store. Also, confirm that the `Allow principals` list for the VPC endpoint service includes the KMS service principal for the Region, such as `cks.kms.us-east-1.amazonaws.com`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kms/service/2014-11-01/kms-2014-11-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22).
- Deprecated: the data type `CustomerMasterKeySpec` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This enum has been deprecated. Instead, use the KeySpec enum.").
- Deprecated: members of the data type `KeyMetadata`: `CustomerMasterKeySpec` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field has been deprecated. Instead, use the KeySpec field.").

## Related

- [README](README.md)
