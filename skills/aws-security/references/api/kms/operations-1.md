---
source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kms/service/2014-11-01/kms-2014-11-01.json
---

# AWS Key Management Service operations (kms) (part 1/2)

## Signature / Usage

Operations of `kms` (sdkId `KMS`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CancelKeyDeletion`

- Cancels the deletion of a KMS key. When this operation succeeds, the key state of the KMS key is `Disabled`. To enable the KMS key, use EnableKey.<br>For more information about scheduling and canceling deletion of a KMS key, see [Deleting KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/deleting-keys.html) in the Key Management Service Developer Guide.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:CancelKeyDeletion](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations: ScheduleKeyDeletion<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.CancelKeyDeletion`
- CLI: `aws kms cancel-key-deletion`
- boto3: `cancel_key_deletion` (client `kms`)
- IAM actions: `kms:CancelKeyDeletion`

Request (`CancelKeyDeletionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies the KMS key whose deletion is being canceled.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |

Response (`CancelKeyDeletionResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string | length 1..2048 | The Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) of the KMS key whose deletion is canceled. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `CancelKeyDeletion`, lines 229-238 of the model file, verbatim): To cancel deletion of a KMS key

```json
          {
            "title": "To cancel deletion of a KMS key",
            "documentation": "The following example cancels deletion of the specified KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab"
            },
            "output": {
              "KeyId": "arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"
            }
          }
```

### `ConnectCustomKeyStore`

- Connects or reconnects a [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html) to its backing key store. For an CloudHSM key store, `ConnectCustomKeyStore` connects the key store to its associated CloudHSM cluster. For an external key store, `ConnectCustomKeyStore` connects the key store to the external key store proxy that communicates with your external key manager.<br>The custom key store must be connected before you can create KMS keys in the key store or use the KMS keys it contains. You can disconnect and reconnect a custom key store at any time.<br>The connection process for a custom key store can take an extended amount of time to complete. This operation starts the connection process, but it does not wait for it to complete. When it succeeds, this operation quickly returns an HTTP 200 response and a JSON object with no properties. However, this response does not indicate that the custom key store is connected. To get the connection state of the custom key store, use the DescribeCustomKeyStores operation.<br>This operation is part of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and control of a key store that you own and manage.<br>The `ConnectCustomKeyStore` operation might fail for various reasons. To find the reason, use the DescribeCustomKeyStores operation and see the `ConnectionErrorCode` in the response. For help interpreting the `ConnectionErrorCode`, see CustomKeyStoresListEntry.<br>To fix the failure, use the DisconnectCustomKeyStore operation to disconnect the custom key store, correct the error, use the UpdateCustomKeyStore operation if necessary, and then use `ConnectCustomKeyStore` again.<br>CloudHSM key store<br>During the connection process for an CloudHSM key store, KMS finds the CloudHSM cluster that is associated with the custom key store, creates the connection infrastructure, connects to the cluster, logs into the CloudHSM client as the `kmsuser` CU, and rotates its password.<br>To connect an CloudHSM key store, its associated CloudHSM cluster must have at least one active HSM. To get the number of active HSMs in a cluster, use the [DescribeClusters](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/API_DescribeClusters.html) operation. To add HSMs to the cluster, use the [CreateHsm](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/API_CreateHsm.html) operation. Also, the [`kmsuser` crypto user](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-cloudhsm.html#concept-kmsuser) (CU) must not be logged into the cluster. This prevents KMS from using this account to log in.<br>If you are having trouble connecting or disconnecting a CloudHSM key store, see [Troubleshooting an CloudHSM key store](https://docs.aws.amazon.com/kms/latest/developerguide/fix-keystore.html) in the Key Management Service Developer Guide.<br>External key store<br>When you connect an external key store that uses public endpoint connectivity, KMS tests its ability to communicate with your external key manager by sending a request via the external key store proxy.<br>When you connect to an external key store that uses VPC endpoint service connectivity, KMS establishes the networking elements that it needs to communicate with your external key manager via the external key store proxy. This includes creating an interface endpoint to the VPC endpoint service and a private hosted zone for traffic between KMS and the VPC endpoint service.<br>To connect an external key store, KMS must be able to connect to the external key store proxy, the external key store proxy must be able to communicate with your external key manager, and the external key manager must be available for cryptographic operations.<br>If you are having trouble connecting or disconnecting an external key store, see [Troubleshooting an external key store](https://docs.aws.amazon.com/kms/latest/developerguide/xks-troubleshooting.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a custom key store in a different Amazon Web Services account.<br>Required permissions: [kms:ConnectCustomKeyStore](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (IAM policy)<br>Related operations<br>- CreateCustomKeyStore<br>- DeleteCustomKeyStore<br>- DescribeCustomKeyStores<br>- DisconnectCustomKeyStore<br>- UpdateCustomKeyStore<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.ConnectCustomKeyStore`
- CLI: `aws kms connect-custom-key-store`
- boto3: `connect_custom_key_store` (client `kms`)
- IAM actions: `kms:ConnectCustomKeyStore`

Request (`ConnectCustomKeyStoreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomKeyStoreId` | string | yes | length 1..64 | Enter the key store ID of the custom key store that you want to connect. To find the ID of a custom key store, use the DescribeCustomKeyStores operation. |

Response (`ConnectCustomKeyStoreResponse`):

(no members)

Errors: [`CloudHsmClusterInvalidConfigurationException`](shapes-1.md#cloudhsmclusterinvalidconfigurationexception), [`CloudHsmClusterNotActiveException`](shapes-1.md#cloudhsmclusternotactiveexception), [`CustomKeyStoreInvalidStateException`](shapes-1.md#customkeystoreinvalidstateexception), [`CustomKeyStoreNotFoundException`](shapes-1.md#customkeystorenotfoundexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception)

Example from the model (`smithy.api#examples` of `ConnectCustomKeyStore`, lines 423-430 of the model file, verbatim): To connect a custom key store

```json
          {
            "title": "To connect a custom key store",
            "documentation": "This example connects an AWS KMS custom key store to its backing key store. For an AWS CloudHSM key store, it connects the key store to its AWS CloudHSM cluster. For an external key store, it connects the key store to the external key store proxy that communicates with your external key manager. This operation does not return any data. To verify that the custom key store is connected, use the <code>DescribeCustomKeyStores</code> operation.",
            "input": {
              "CustomKeyStoreId": "cks-1234567890abcdef0"
            },
            "output": {}
          }
```

### `CreateAlias`

- Creates a friendly name for a KMS key.<br>Note:<br>Adding, deleting, or updating an alias can allow or deny permission to the KMS key. For details, see [ABAC for KMS](https://docs.aws.amazon.com/kms/latest/developerguide/abac.html) in the Key Management Service Developer Guide.<br>You can use an alias to identify a KMS key in the KMS console, in the DescribeKey operation and in [cryptographic operations](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#cryptographic-operations), such as Encrypt and GenerateDataKey. You can also change the KMS key that's associated with the alias (UpdateAlias) or delete the alias (DeleteAlias) at any time. These operations don't affect the underlying KMS key.<br>You can associate the alias with any customer managed key in the same Amazon Web Services Region. Each alias is associated with only one KMS key at a time, but a KMS key can have multiple aliases. A valid KMS key is required. You can't create an alias without a KMS key.<br>The alias must be unique in the account and Region, but you can have aliases with the same name in different Regions. For detailed information about aliases, see [Aliases in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/kms-alias.html) in the Key Management Service Developer Guide.<br>This operation does not return a response. To get the alias that you created, use the ListAliases operation.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on an alias in a different Amazon Web Services account.<br>Required permissions<br>- [kms:CreateAlias](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) on the alias (IAM policy).<br>- [kms:CreateAlias](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) on the KMS key (key policy).<br>For details, see [Controlling access to aliases](https://docs.aws.amazon.com/kms/latest/developerguide/alias-access.html) in the Key Management Service Developer Guide.<br>Related operations:<br>- DeleteAlias<br>- ListAliases<br>- UpdateAlias<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.CreateAlias`
- CLI: `aws kms create-alias`
- boto3: `create_alias` (client `kms`)
- IAM actions: `kms:CreateAlias`

Request (`CreateAliasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AliasName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9:/_-]+$` | Specifies the alias name. This value must begin with `alias/` followed by a name, such as `alias/ExampleAlias`.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>The `AliasName` value must be string of 1-256 characters. It can contain only alphanumeric characters, forward slashes (/), underscores (\_), and dashes (-). The alias name cannot begin with `alias/aws/`. The `alias/aws/` prefix is reserved for [Amazon Web Services managed keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-key). |
| `TargetKeyId` | string | yes | length 1..2048 | Associates the alias with the specified [customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-mgn-key). The KMS key must be in the same Amazon Web Services Region.<br>A valid key ID is required. If you supply a null or empty string value, this operation returns an error.<br>For help finding the key ID and ARN, see [Find the key ID and key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/find-cmk-id-arn.html) in the Key Management Service Developer Guide .<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |

Response: none

Errors: [`AlreadyExistsException`](shapes-1.md#alreadyexistsexception), [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidAliasNameException`](shapes-1.md#invalidaliasnameexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `CreateAlias`, lines 638-645 of the model file, verbatim): To create an alias

```json
          {
            "title": "To create an alias",
            "documentation": "The following example creates an alias for the specified KMS key.",
            "input": {
              "AliasName": "alias/ExampleAlias",
              "TargetKeyId": "1234abcd-12ab-34cd-56ef-1234567890ab"
            }
          }
```

### `CreateCustomKeyStore`

- Creates a [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html) backed by a key store that you own and manage. When you use a KMS key in a custom key store for a cryptographic operation, the cryptographic operation is actually performed in your key store using your keys. KMS supports [CloudHSM key stores](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-cloudhsm.html) backed by an [CloudHSM cluster](https://docs.aws.amazon.com/cloudhsm/latest/userguide/clusters.html) and [external key stores](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-external.html) backed by an external key store proxy and external key manager outside of Amazon Web Services.<br>This operation is part of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and control of a key store that you own and manage.<br>Before you create the custom key store, the required elements must be in place and operational. We recommend that you use the test tools that KMS provides to verify the configuration your external key store proxy. For details about the required elements and verification tests, see [Assemble the prerequisites (for CloudHSM key stores)](https://docs.aws.amazon.com/kms/latest/developerguide/create-keystore.html#before-keystore) or [Assemble the prerequisites (for external key stores)](https://docs.aws.amazon.com/kms/latest/developerguide/create-xks-keystore.html#xks-requirements) in the Key Management Service Developer Guide.<br>To create a custom key store, use the following parameters.<br>- To create an CloudHSM key store, specify the `CustomKeyStoreName`, `CloudHsmClusterId`, `KeyStorePassword`, and `TrustAnchorCertificate`. The `CustomKeyStoreType` parameter is optional for CloudHSM key stores. If you include it, set it to the default value, `AWS_CLOUDHSM`. For help with failures, see [Troubleshooting an CloudHSM key store](https://docs.aws.amazon.com/kms/latest/developerguide/fix-keystore.html) in the Key Management Service Developer Guide.<br>- To create an external key store, specify the `CustomKeyStoreName` and a `CustomKeyStoreType` of `EXTERNAL_KEY_STORE`. Also, specify values for `XksProxyConnectivity`, `XksProxyAuthenticationCredential`, `XksProxyUriEndpoint`, and `XksProxyUriPath`. If your `XksProxyConnectivity` value is `VPC_ENDPOINT_SERVICE`, specify the `XksProxyVpcEndpointServiceName` parameter. For help with failures, see [Troubleshooting an external key store](https://docs.aws.amazon.com/kms/latest/developerguide/xks-troubleshooting.html) in the Key Management Service Developer Guide.<br>Note:<br>For external key stores:<br>Some external key managers provide a simpler method for creating an external key store. For details, see your external key manager documentation.<br>When creating an external key store in the KMS console, you can upload a JSON-based proxy configuration file with the desired values. You cannot use a proxy configuration with the `CreateCustomKeyStore` operation. However, you can use the values in the file to help you determine the correct values for the `CreateCustomKeyStore` parameters.<br>When the operation completes successfully, it returns the ID of the new custom key store. Before you can use your new custom key store, you need to use the ConnectCustomKeyStore operation to connect a new CloudHSM key store to its CloudHSM cluster, or to connect a new external key store to the external key store proxy for your external key manager. Even if you are not going to use your custom key store immediately, you might want to connect it to verify that all settings are correct and then disconnect it until you are ready to use it.<br>Cross-account use: No. You cannot perform this operation on a custom key store in a different Amazon Web Services account.<br>Required permissions: [kms:CreateCustomKeyStore](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (IAM policy).<br>Related operations:<br>- ConnectCustomKeyStore<br>- DeleteCustomKeyStore<br>- DescribeCustomKeyStores<br>- DisconnectCustomKeyStore<br>- UpdateCustomKeyStore<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.CreateCustomKeyStore`
- CLI: `aws kms create-custom-key-store`
- boto3: `create_custom_key_store` (client `kms`)
- IAM actions: `kms:CreateCustomKeyStore`

Request (`CreateCustomKeyStoreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomKeyStoreName` | string | yes | length 1..256 | Specifies a friendly name for the custom key store. The name must be unique in your Amazon Web Services account and Region. This parameter is required for all custom key stores.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output. |
| `CloudHsmClusterId` | string | no | length 19..24; pattern `^cluster-[2-7a-zA-Z]{11,16}$` | Identifies the CloudHSM cluster for an CloudHSM key store. This parameter is required for custom key stores with `CustomKeyStoreType` of `AWS_CLOUDHSM`.<br>Enter the cluster ID of any active CloudHSM cluster that is not already associated with a custom key store. To find the cluster ID, use the [DescribeClusters](https://docs.aws.amazon.com/cloudhsm/latest/APIReference/API_DescribeClusters.html) operation. |
| `TrustAnchorCertificate` | string | no | length 1..5000 | Specifies the certificate for an CloudHSM key store. This parameter is required for custom key stores with a `CustomKeyStoreType` of `AWS_CLOUDHSM`.<br>Enter the content of the trust anchor certificate for the CloudHSM cluster. This is the content of the `customerCA.crt` file that you created when you [initialized the cluster](https://docs.aws.amazon.com/cloudhsm/latest/userguide/initialize-cluster.html). |
| `KeyStorePassword` | string | no | length 7..32; sensitive | Specifies the `kmsuser` password for an CloudHSM key store. This parameter is required for custom key stores with a `CustomKeyStoreType` of `AWS_CLOUDHSM`.<br>Enter the password of the [`kmsuser` crypto user (CU) account](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-cloudhsm.html#concept-kmsuser) in the specified CloudHSM cluster. KMS logs into the cluster as this user to manage key material on your behalf.<br>The password must be a string of 7 to 32 characters. Its value is case sensitive.<br>This parameter tells KMS the `kmsuser` account password; it does not change the password in the CloudHSM cluster. |
| `CustomKeyStoreType` | [CustomKeyStoreType](shapes-1.md#customkeystoretype) | no |  | Specifies the type of custom key store. The default value is `AWS_CLOUDHSM`.<br>For a custom key store backed by an CloudHSM cluster, omit the parameter or enter `AWS_CLOUDHSM`. For a custom key store backed by an external key manager outside of Amazon Web Services, enter `EXTERNAL_KEY_STORE`. You cannot change this property after the key store is created. |
| `XksProxyUriEndpoint` | string | no | length 10..128; pattern `^https://[a-zA-Z0-9.-]+$` | Specifies the endpoint that KMS uses to send requests to the external key store proxy (XKS proxy). This parameter is required for custom key stores with a `CustomKeyStoreType` of `EXTERNAL_KEY_STORE`.<br>The protocol must be HTTPS. KMS communicates on port 443. Do not specify the port in the `XksProxyUriEndpoint` value.<br>For external key stores with `XksProxyConnectivity` value of `VPC_ENDPOINT_SERVICE`, specify `https://` followed by the private DNS name of the VPC endpoint service.<br>For external key stores with `PUBLIC_ENDPOINT` connectivity, this endpoint must be reachable before you create the custom key store. KMS connects to the external key store proxy while creating the custom key store. For external key stores with `VPC_ENDPOINT_SERVICE` connectivity, KMS connects when you call the ConnectCustomKeyStore operation.<br>The value of this parameter must begin with `https://`. The remainder can contain upper and lower case letters (A-Z and a-z), numbers (0-9), dots (`.`), and hyphens (`-`). Additional slashes (`/` and `\`) are not permitted.<br>Uniqueness requirements:<br>- The combined `XksProxyUriEndpoint` and `XksProxyUriPath` values must be unique in the Amazon Web Services account and Region.<br>- An external key store with `PUBLIC_ENDPOINT` connectivity cannot use the same `XksProxyUriEndpoint` value as an external key store with `VPC_ENDPOINT_SERVICE` connectivity in this Amazon Web Services Region.<br>- Each external key store with `VPC_ENDPOINT_SERVICE` connectivity must have its own private DNS name. The `XksProxyUriEndpoint` value for external key stores with `VPC_ENDPOINT_SERVICE` connectivity (private DNS name) must be unique in the Amazon Web Services account and Region. |
| `XksProxyUriPath` | string | no | length 10..128; pattern `^(/[a-zA-Z0-9\/_-]+/kms/xks/v\d{1,2})$\|^(/kms/xks/v\d{1,2})$` | Specifies the base path to the proxy APIs for this external key store. To find this value, see the documentation for your external key store proxy. This parameter is required for all custom key stores with a `CustomKeyStoreType` of `EXTERNAL_KEY_STORE`.<br>The value must start with `/` and must end with `/kms/xks/v1` where `v1` represents the version of the KMS external key store proxy API. This path can include an optional prefix between the required elements such as `/prefix/kms/xks/v1`.<br>Uniqueness requirements:<br>- The combined `XksProxyUriEndpoint` and `XksProxyUriPath` values must be unique in the Amazon Web Services account and Region. |
| `XksProxyVpcEndpointServiceName` | string | no | length 20..64; pattern `^(com\|eu)\.amazonaws\.vpce\.([a-z]+-){2,3}\d+\.vpce-svc-[0-9a-z]+$` | Specifies the name of the Amazon VPC endpoint service for interface endpoints that is used to communicate with your external key store proxy (XKS proxy). This parameter is required when the value of `CustomKeyStoreType` is `EXTERNAL_KEY_STORE` and the value of `XksProxyConnectivity` is `VPC_ENDPOINT_SERVICE`.<br>The Amazon VPC endpoint service must [fulfill all requirements](https://docs.aws.amazon.com/kms/latest/developerguide/create-xks-keystore.html#xks-requirements) for use with an external key store.<br>Uniqueness requirements:<br>- External key stores with `VPC_ENDPOINT_SERVICE` connectivity can share an Amazon VPC, but each external key store must have its own VPC endpoint service and private DNS name. |
| `XksProxyVpcEndpointServiceOwner` | string | no | length 12..12; pattern `^[0-9]{12}$` | Specifies the Amazon Web Services account ID that owns the Amazon VPC service endpoint for the interface that is used to communicate with your external key store proxy (XKS proxy). This parameter is optional. If not provided, the Amazon Web Services account ID calling the action will be used. |
| `XksProxyAuthenticationCredential` | [XksProxyAuthenticationCredentialType](shapes-1.md#xksproxyauthenticationcredentialtype) | no |  | Specifies an authentication credential for the external key store proxy (XKS proxy). This parameter is required for all custom key stores with a `CustomKeyStoreType` of `EXTERNAL_KEY_STORE`.<br>The `XksProxyAuthenticationCredential` has two required elements: `RawSecretAccessKey`, a secret key, and `AccessKeyId`, a unique identifier for the `RawSecretAccessKey`. For character requirements, see XksProxyAuthenticationCredentialType.<br>KMS uses this authentication credential to sign requests to the external key store proxy on your behalf. This credential is unrelated to Identity and Access Management (IAM) and Amazon Web Services credentials.<br>This parameter doesn't set or change the authentication credentials on the XKS proxy. It just tells KMS the credential that you established on your external key store proxy. If you rotate your proxy authentication credential, use the UpdateCustomKeyStore operation to provide the new credential to KMS. |
| `XksProxyConnectivity` | [XksProxyConnectivityType](shapes-1.md#xksproxyconnectivitytype) | no |  | Indicates how KMS communicates with the external key store proxy. This parameter is required for custom key stores with a `CustomKeyStoreType` of `EXTERNAL_KEY_STORE`.<br>If the external key store proxy uses a public endpoint, specify `PUBLIC_ENDPOINT`. If the external key store proxy uses a Amazon VPC endpoint service for communication with KMS, specify `VPC_ENDPOINT_SERVICE`. For help making this choice, see [Choosing a connectivity option](https://docs.aws.amazon.com/kms/latest/developerguide/choose-xks-connectivity.html) in the Key Management Service Developer Guide.<br>An Amazon VPC endpoint service keeps your communication with KMS in a private address space entirely within Amazon Web Services, but it requires more configuration, including establishing a Amazon VPC with multiple subnets, a VPC endpoint service, a network load balancer, and a verified private DNS name. A public endpoint is simpler to set up, but it might be slower and might not fulfill your security requirements. You might consider testing with a public endpoint, and then establishing a VPC endpoint service for production tasks. Note that this choice does not determine the location of the external key store proxy. Even if you choose a VPC endpoint service, the proxy can be hosted within the VPC or outside of Amazon Web Services such as in your corporate data center. |

Response (`CreateCustomKeyStoreResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CustomKeyStoreId` | string | length 1..64 | A unique identifier for the new custom key store. |

Errors: [`CloudHsmClusterInUseException`](shapes-1.md#cloudhsmclusterinuseexception), [`CloudHsmClusterInvalidConfigurationException`](shapes-1.md#cloudhsmclusterinvalidconfigurationexception), [`CloudHsmClusterNotActiveException`](shapes-1.md#cloudhsmclusternotactiveexception), [`CloudHsmClusterNotFoundException`](shapes-1.md#cloudhsmclusternotfoundexception), [`CustomKeyStoreNameInUseException`](shapes-1.md#customkeystorenameinuseexception), [`IncorrectTrustAnchorException`](shapes-1.md#incorrecttrustanchorexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`XksProxyIncorrectAuthenticationCredentialException`](shapes-1.md#xksproxyincorrectauthenticationcredentialexception), [`XksProxyInvalidConfigurationException`](shapes-1.md#xksproxyinvalidconfigurationexception), [`XksProxyInvalidResponseException`](shapes-1.md#xksproxyinvalidresponseexception), [`XksProxyUriEndpointInUseException`](shapes-1.md#xksproxyuriendpointinuseexception), [`XksProxyUriInUseException`](shapes-1.md#xksproxyuriinuseexception), [`XksProxyUriUnreachableException`](shapes-1.md#xksproxyuriunreachableexception), [`XksProxyVpcEndpointServiceInUseException`](shapes-1.md#xksproxyvpcendpointserviceinuseexception), [`XksProxyVpcEndpointServiceInvalidConfigurationException`](shapes-1.md#xksproxyvpcendpointserviceinvalidconfigurationexception), [`XksProxyVpcEndpointServiceNotFoundException`](shapes-1.md#xksproxyvpcendpointservicenotfoundexception)

Example from the model (`smithy.api#examples` of `CreateCustomKeyStore`, lines 735-747 of the model file, verbatim): To create an AWS CloudHSM key store

```json
          {
            "title": "To create an AWS CloudHSM key store",
            "documentation": "This example creates a custom key store that is associated with an AWS CloudHSM cluster.",
            "input": {
              "CustomKeyStoreName": "ExampleKeyStore",
              "CloudHsmClusterId": "cluster-234abcdefABC",
              "TrustAnchorCertificate": "<certificate-goes-here>",
              "KeyStorePassword": "kmsPswd"
            },
            "output": {
              "CustomKeyStoreId": "cks-1234567890abcdef0"
            }
          }
```

### `CreateGrant`

- Adds a grant to a KMS key.<br>A grant is a policy instrument that allows Amazon Web Services principals to use KMS keys in cryptographic operations. It also can allow them to view a KMS key (DescribeKey) and create and manage grants. When authorizing access to a KMS key, grants are considered along with key policies and IAM policies. Grants are often used for temporary permissions because you can create one, use its permissions, and delete it without changing your key policies or IAM policies.<br>You can create a grant for an Amazon Web Services principal (IAM user, IAM role, or Amazon Web Services account) by specifying the `GranteePrincipal` parameter. You can also create a grant for an Amazon Web Services service principal by specifying the `GranteeServicePrincipal` parameter.<br>For detailed information about grants, including grant terminology, see [Grants in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html) in the Key Management Service Developer Guide . For examples of creating grants in several programming languages, see [Use CreateGrant with an Amazon Web Services SDK or CLI](https://docs.aws.amazon.com/kms/latest/developerguide/example_kms_CreateGrant_section.html).<br>The `CreateGrant` operation returns a `GrantToken` and a `GrantId`.<br>- When you create, retire, or revoke a grant, there might be a brief delay, usually less than five minutes, until the grant is available throughout KMS. This state is known as eventual consistency. Once the grant has achieved eventual consistency, the grantee principal can use the permissions in the grant without identifying the grant.<br>However, to use the permissions in the grant immediately, use the `GrantToken` that `CreateGrant` returns. For details, see [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide .<br>- The `CreateGrant` operation also returns a `GrantId`. You can use the `GrantId` and a key identifier to identify the grant in the RetireGrant and RevokeGrant operations. To find the grant ID, use the ListGrants or ListRetirableGrants operations.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: Yes. To perform this operation on a KMS key in a different Amazon Web Services account, specify the key ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:CreateGrant](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- ListGrants<br>- ListRetirableGrants<br>- RetireGrant<br>- RevokeGrant<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.CreateGrant`
- CLI: `aws kms create-grant`
- boto3: `create_grant` (client `kms`)
- IAM actions: `kms:CreateGrant`

Request (`CreateGrantRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies the KMS key for the grant. The grant gives principals permission to use this KMS key.<br>Specify the key ID or key ARN of the KMS key. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `GranteePrincipal` | string | no | length 1..256; pattern `^[\w+=,.@:/-]+$` | The identity that gets the permissions specified in the grant.<br>To specify the grantee principal, use the Amazon Resource Name (ARN) of an Amazon Web Services principal. Valid principals include Amazon Web Services accounts, IAM users, IAM roles, federated users, and assumed role users. For help with the ARN syntax for a principal, see [IAM ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns) in the Identity and Access Management User Guide .<br>You must specify either `GranteePrincipal` or `GranteeServicePrincipal`, but not both. |
| `RetiringPrincipal` | string | no | length 1..256; pattern `^[\w+=,.@:/-]+$` | The principal that has permission to use the RetireGrant operation to retire the grant.<br>To specify the principal, use the [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html) of an Amazon Web Services principal. Valid principals include Amazon Web Services accounts, IAM users, IAM roles, federated users, and assumed role users. For help with the ARN syntax for a principal, see [IAM ARNs](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_identifiers.html#identifiers-arns) in the Identity and Access Management User Guide .<br>The grant determines the retiring principal. Other principals might have permission to retire the grant or revoke the grant. For details, see RevokeGrant and [Retiring and revoking grants](https://docs.aws.amazon.com/kms/latest/developerguide/grant-delete.html) in the Key Management Service Developer Guide.<br>You can specify either `RetiringPrincipal` or `RetiringServicePrincipal`, but not both. |
| `Operations` | list<[GrantOperation](shapes-1.md#grantoperation)> | yes |  | A list of operations that the grant permits.<br>This list must include only operations that are permitted in a grant. Also, the operation must be supported on the KMS key. For example, you cannot create a grant for a symmetric encryption KMS key that allows the Sign operation, or a grant for an asymmetric KMS key that allows the GenerateDataKey operation. If you try, KMS returns a `ValidationError` exception. For details, see [Grant operations](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#terms-grant-operations) in the Key Management Service Developer Guide. |
| `Constraints` | [GrantConstraints](shapes-1.md#grantconstraints) | no |  | Specifies a grant constraint.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>KMS supports the following grant constraints.<br>- `EncryptionContextEquals` and `EncryptionContextSubset` — These encryption context grant constraints allow the permissions in the grant only when the encryption context in the request matches (`EncryptionContextEquals`) or includes (`EncryptionContextSubset`) the encryption context specified in the constraint.<br>Encryption context grant constraints are supported only on [grant operations](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#terms-grant-operations) that include an `EncryptionContext` parameter, such as cryptographic operations on symmetric encryption KMS keys. You cannot use an encryption context grant constraint for cryptographic operations with asymmetric KMS keys or HMAC KMS keys. Operations with these keys don't support an encryption context. Grants with encryption context grant constraints can include the DescribeKey and RetireGrant operations, but the constraint doesn't apply to these operations. If a grant with an encryption context grant constraint includes the `CreateGrant` operation, the constraint requires that any grants created with the `CreateGrant` permission have an equally strict or stricter encryption context constraint.<br>Each constraint value can include up to 8 encryption context pairs. The encryption context value in each constraint cannot exceed 384 characters. For more information about encryption context, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#encrypt_context) in the Key Management Service Developer Guide .<br>- `SourceArn` — This grant constraint allows the permissions in the grant only when the request is made on behalf of a specific Amazon Web Services resource, identified by its [Amazon Resource Name (ARN)](https://docs.aws.amazon.com/general/latest/gr/aws-arns-and-namespaces.html). This is effectively the same as having the [aws:SourceArn](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_condition-keys.html#condition-keys-sourcearn) global condition key in the grant. The SourceArn constraint is supported on grants for all types of KMS keys and can also be applied to the DescribeKey operation when specified in the request. However, it does not apply to RetireGrant operation.<br>For information about grant constraints, see [Using grant constraints](https://docs.aws.amazon.com/kms/latest/developerguide/create-grant-overview.html#grant-constraints) in the Key Management Service Developer Guide. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `Name` | string | no | length 1..256; pattern `^[a-zA-Z0-9:/_-]+$` | A friendly name for the grant. Use this value to prevent the unintended creation of duplicate grants when retrying this request.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>When this value is absent, all `CreateGrant` requests result in a new grant with a unique `GrantId` even if all the supplied parameters are identical. This can result in unintended duplicates when you retry the `CreateGrant` request.<br>When this value is present, you can retry a `CreateGrant` request with identical parameters; if the grant already exists, the original `GrantId` is returned without creating a new grant. Note that the returned grant token is unique with every `CreateGrant` request, even when a duplicate `GrantId` is returned. All grant tokens for the same grant ID can be used interchangeably. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |
| `GranteeServicePrincipal` | string | no | length 1..128; pattern `^([A-Za-z0-9\-]+)\.([A-Za-z0-9\-]+)(\.[A-Za-z0-9\-]+)+$` | The Amazon Web Services [service principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-services) that gets the permissions specified in the grant.<br>When you specify a `GranteeServicePrincipal`, you must also specify a `SourceArn` grant constraint. In addition, you must specify either a `RetiringPrincipal` or a `RetiringServicePrincipal`.<br>You must specify either `GranteePrincipal` or `GranteeServicePrincipal`, but not both. |
| `RetiringServicePrincipal` | string | no | length 1..128; pattern `^([A-Za-z0-9\-]+)\.([A-Za-z0-9\-]+)(\.[A-Za-z0-9\-]+)+$` | The Amazon Web Services [service principal](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies_elements_principal.html#principal-services) that has permission to use the RetireGrant operation to retire the grant.<br>You can specify either `RetiringPrincipal` or `RetiringServicePrincipal`, but not both. |

Response (`CreateGrantResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `GrantToken` | string | length 1..8192 | The grant token.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `GrantId` | string | length 1..128 | The unique identifier for the grant.<br>You can use the `GrantId` in a ListGrants, RetireGrant, or RevokeGrant operation. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `CreateKey`

- Creates a unique customer managed [KMS key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#kms-keys) in your Amazon Web Services account and Region. You can use a KMS key in cryptographic operations, such as encryption and signing. Some Amazon Web Services services let you use KMS keys that you create and manage to protect your service resources.<br>A KMS key is a logical representation of a cryptographic key. In addition to the key material used in cryptographic operations, a KMS key includes metadata, such as the key ID, key policy, creation date, description, and key state.<br>Use the parameters of `CreateKey` to specify the type of KMS key, the source of its key material, its key policy, description, tags, and other properties.<br>Note:<br>KMS has replaced the term customer master key (CMK) with Key Management Service key and KMS key. The concept has not changed. To prevent breaking changes, KMS is keeping some variations of this term.<br>To create different types of KMS keys, use the following guidance:<br>Symmetric encryption KMS key<br>By default, `CreateKey` creates a symmetric encryption KMS key with key material that KMS generates. This is the basic and most widely used type of KMS key, and provides the best performance.<br>To create a symmetric encryption KMS key, you don't need to specify any parameters. The default value for `KeySpec`, `SYMMETRIC_DEFAULT`, the default value for `KeyUsage`, `ENCRYPT_DECRYPT`, and the default value for `Origin`, `AWS_KMS`, create a symmetric encryption KMS key with KMS key material.<br>If you need a key for basic encryption and decryption or you are creating a KMS key to protect your resources in an Amazon Web Services service, create a symmetric encryption KMS key. The key material in a symmetric encryption key never leaves KMS unencrypted. You can use a symmetric encryption KMS key to encrypt and decrypt data up to 4,096 bytes, but they are typically used to generate data keys and data keys pairs. For details, see GenerateDataKey and GenerateDataKeyPair.<br>Asymmetric KMS keys<br>To create an asymmetric KMS key, use the `KeySpec` parameter to specify the type of key material in the KMS key. Then, use the `KeyUsage` parameter to determine whether the KMS key will be used to encrypt and decrypt or sign and verify. You can't change these properties after the KMS key is created.<br>Asymmetric KMS keys contain an RSA key pair, Elliptic Curve (ECC) key pair, ML-DSA key pair or an SM2 key pair (China Regions only). The private key in an asymmetric KMS key never leaves KMS unencrypted. However, you can use the GetPublicKey operation to download the public key so it can be used outside of KMS. Each KMS key can have only one key usage. KMS keys with RSA key pairs can be used to encrypt and decrypt data or sign and verify messages (but not both). KMS keys with NIST-standard ECC key pairs can be used to sign and verify messages or derive shared secrets (but not both). KMS keys with `ECC_SECG_P256K1` can be used only to sign and verify messages. KMS keys with ML-DSA key pairs can be used to sign and verify messages. KMS keys with SM2 key pairs (China Regions only) can be used to either encrypt and decrypt data, sign and verify messages, or derive shared secrets (you must choose one key usage type). For information about asymmetric KMS keys, see [Asymmetric KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html) in the Key Management Service Developer Guide.<br>HMAC KMS key<br>To create an HMAC KMS key, set the `KeySpec` parameter to a key spec value for HMAC KMS keys. Then set the `KeyUsage` parameter to `GENERATE_VERIFY_MAC`. You must set the key usage even though `GENERATE_VERIFY_MAC` is the only valid key usage value for HMAC KMS keys. You can't change these properties after the KMS key is created.<br>HMAC KMS keys are symmetric keys that never leave KMS unencrypted. You can use HMAC keys to generate (GenerateMac) and verify (VerifyMac) HMAC codes for messages up to 4096 bytes.<br>Multi-Region primary keys<br>To create a multi-Region primary key in the local Amazon Web Services Region, use the `MultiRegion` parameter with a value of `True`. To create a multi-Region replica key, that is, a KMS key with the same key ID and key material as a primary key, but in a different Amazon Web Services Region, use the ReplicateKey operation. To change a replica key to a primary key, and its primary key to a replica key, use the UpdatePrimaryRegion operation.<br>You can create multi-Region KMS keys for all supported KMS key types: symmetric encryption KMS keys, HMAC KMS keys, asymmetric encryption KMS keys, and asymmetric signing KMS keys. You can also create multi-Region keys with imported key material. However, you can't create multi-Region keys in a custom key store.<br>This operation supports multi-Region keys, an KMS feature that lets you create multiple interoperable KMS keys in different Amazon Web Services Regions. Because these KMS keys have the same key ID, key material, and other metadata, you can use them interchangeably to encrypt data in one Amazon Web Services Region and decrypt it in a different Amazon Web Services Region without re-encrypting the data or making a cross-Region call. For more information about multi-Region keys, see [Multi-Region keys in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html) in the Key Management Service Developer Guide.<br>Imported key material<br>To import your own key material into a KMS key, begin by creating a KMS key with no key material. To do this, use the `Origin` parameter of `CreateKey` with a value of `EXTERNAL`. Next, use GetParametersForImport operation to get a public key and import token. Use the wrapping public key to encrypt your key material. Then, use ImportKeyMaterial with your import token to import the key material. For step-by-step instructions, see [Importing Key Material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys.html) in the Key Management Service Developer Guide .<br>You can import key material into KMS keys of all supported KMS key types: symmetric encryption KMS keys, HMAC KMS keys, asymmetric encryption KMS keys, and asymmetric signing KMS keys. You can also create multi-Region keys with imported key material. However, you can't import key material into a KMS key in a custom key store.<br>To create a multi-Region primary key with imported key material, use the `Origin` parameter of `CreateKey` with a value of `EXTERNAL` and the `MultiRegion` parameter with a value of `True`. To create replicas of the multi-Region primary key, use the ReplicateKey operation. For instructions, see [Importing key material step 1](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys-create-cmk.html ). For more information about multi-Region keys, see [Multi-Region keys in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html) in the Key Management Service Developer Guide.<br>Custom key store<br>A [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html) lets you protect your Amazon Web Services resources using keys in a backing key store that you own and manage. When you request a cryptographic operation with a KMS key in a custom key store, the operation is performed in the backing key store using its cryptographic keys.<br>KMS supports [CloudHSM key stores](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-cloudhsm.html) backed by an CloudHSM cluster and [external key stores](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-external.html) backed by an external key manager outside of Amazon Web Services. When you create a KMS key in an CloudHSM key store, KMS generates an encryption key in the CloudHSM cluster and associates it with the KMS key. When you create a KMS key in an external key store, you specify an existing encryption key in the external key manager.<br>Note:<br>Some external key managers provide a simpler method for creating a KMS key in an external key store. For details, see your external key manager documentation.<br>Before you create a KMS key in a custom key store, the `ConnectionState` of the key store must be `CONNECTED`. To connect the custom key store, use the ConnectCustomKeyStore operation. To find the `ConnectionState`, use the DescribeCustomKeyStores operation.<br>To create a KMS key in a custom key store, use the `CustomKeyStoreId`. Use the default `KeySpec` value, `SYMMETRIC_DEFAULT`, and the default `KeyUsage` value, `ENCRYPT_DECRYPT` to create a symmetric encryption key. No other key type is supported in a custom key store.<br>To create a KMS key in an [CloudHSM key store](https://docs.aws.amazon.com/kms/latest/developerguide/create-cmk-keystore.html), use the `Origin` parameter with a value of `AWS_CLOUDHSM`. The CloudHSM cluster that is associated with the custom key store must have at least two active HSMs in different Availability Zones in the Amazon Web Services Region.<br>To create a KMS key in an [external key store](https://docs.aws.amazon.com/kms/latest/developerguide/create-xks-keys.html), use the `Origin` parameter with a value of `EXTERNAL_KEY_STORE` and an `XksKeyId` parameter that identifies an existing external key.<br>Note:<br>Some external key managers provide a simpler method for creating a KMS key in an external key store. For details, see your external key manager documentation.<br>Cross-account use: No. You cannot use this operation to create a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:CreateKey](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (IAM policy). To use the `Tags` parameter, [kms:TagResource](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (IAM policy). For examples and information about related permissions, see [Allow a user to create KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/customer-managed-policies.html#iam-policy-example-create-key) in the Key Management Service Developer Guide.<br>Related operations:<br>- DescribeKey<br>- ListKeys<br>- ScheduleKeyDeletion<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.CreateKey`
- CLI: `aws kms create-key`
- boto3: `create_key` (client `kms`)
- IAM actions: `kms:CreateKey`, `kms:PutKeyPolicy`, `kms:TagResource`

Request (`CreateKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Policy` | string | no | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | The key policy to attach to the KMS key.<br>If you provide a key policy, it must meet the following criteria:<br>- The key policy must allow the calling principal to make a subsequent `PutKeyPolicy` request on the KMS key. This reduces the risk that the KMS key becomes unmanageable. For more information, see [Default key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-default.html#prevent-unmanageable-key) in the Key Management Service Developer Guide. (To omit this condition, set `BypassPolicyLockoutSafetyCheck` to true.)<br>- Each statement in the key policy must contain one or more principals. The principals in the key policy must exist and be visible to KMS. When you create a new Amazon Web Services principal, you might need to enforce a delay before including the new principal in a key policy because the new principal might not be immediately visible to KMS. For more information, see [Changes that I make are not always immediately visible](https://docs.aws.amazon.com/IAM/latest/UserGuide/troubleshoot_general.html#troubleshoot_general_eventual-consistency) in the Amazon Web Services Identity and Access Management User Guide.<br>Note:<br>If either of the required `Resource` or `Action` elements are missing from a key policy statement, the policy statement has no effect. When a key policy statement is missing one of these elements, the KMS console correctly reports an error, but the `CreateKey` and `PutKeyPolicy` API requests succeed, even though the policy statement is ineffective.<br>For more information on required key policy elements, see [Elements in a key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-overview.html#key-policy-elements) in the Key Management Service Developer Guide.<br>If you do not provide a key policy, KMS attaches a default key policy to the KMS key. For more information, see [Default key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-default.html) in the Key Management Service Developer Guide.<br>Note:<br>If the key policy exceeds the length constraint, KMS returns a `LimitExceededException`.<br>For help writing and formatting a JSON policy document, see the [IAM JSON Policy Reference](https://docs.aws.amazon.com/IAM/latest/UserGuide/reference_policies.html) in the Identity and Access Management User Guide . |
| `Description` | string | no | length 0..8192 | A description of the KMS key. Use a description that helps you decide whether the KMS key is appropriate for a task. The default value is an empty string (no description).<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>To set or change the description after the key is created, use UpdateKeyDescription. |
| `KeyUsage` | [KeyUsageType](shapes-1.md#keyusagetype) | no |  | Determines the [cryptographic operations](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#cryptographic-operations) for which you can use the KMS key. The default value is `ENCRYPT_DECRYPT`. This parameter is optional when you are creating a symmetric encryption KMS key; otherwise, it is required. You can't change the [`KeyUsage`](https://docs.aws.amazon.com/kms/latest/developerguide/create-keys.html#key-usage) value after the KMS key is created. Each KMS key can have only one key usage. This follows key usage best practices according to [NIST SP 800-57 Recommendations for Key Management](https://csrc.nist.gov/pubs/sp/800/57/pt1/r5/final), section 5.2, Key usage.<br>Select only one valid value.<br>- For symmetric encryption KMS keys, omit the parameter or specify `ENCRYPT_DECRYPT`.<br>- For HMAC KMS keys (symmetric), specify `GENERATE_VERIFY_MAC`.<br>- For asymmetric KMS keys with RSA key pairs, specify `ENCRYPT_DECRYPT` or `SIGN_VERIFY`.<br>- For asymmetric KMS keys with NIST-standard elliptic curve key pairs, specify `SIGN_VERIFY` or `KEY_AGREEMENT`.<br>- For asymmetric KMS keys with `ECC_SECG_P256K1` key pairs, specify `SIGN_VERIFY`.<br>- For asymmetric KMS keys with ML-DSA key pairs, specify `SIGN_VERIFY`.<br>- For asymmetric KMS keys with ML-KEM key pairs, specify `ENCAPSULATE_DECAPSULATE`.<br>- For asymmetric KMS keys with SM2 key pairs (China Regions only), specify `ENCRYPT_DECRYPT`, `SIGN_VERIFY`, or `KEY_AGREEMENT`. |
| `CustomerMasterKeySpec` | [CustomerMasterKeySpec](shapes-1.md#customermasterkeyspec) | no | deprecated: This parameter has been deprecated. Instead, use the KeySpec parameter. | Instead, use the `KeySpec` parameter.<br>The `KeySpec` and `CustomerMasterKeySpec` parameters work the same way. Only the names differ. We recommend that you use `KeySpec` parameter in your code. However, to avoid breaking changes, KMS supports both parameters. |
| `KeySpec` | [KeySpec](shapes-1.md#keyspec) | no |  | Specifies the type of KMS key to create. The default value, `SYMMETRIC_DEFAULT`, creates a KMS key with a 256-bit AES-GCM key that is used for encryption and decryption, except in China Regions, where it creates a 128-bit symmetric key that uses SM4 encryption. For a detailed description of all supported key specs, see [Key spec reference](https://docs.aws.amazon.com/kms/latest/developerguide/symm-asymm-choose-key-spec.html) in the Key Management Service Developer Guide .<br>The `KeySpec` determines whether the KMS key contains a symmetric key or an asymmetric key pair. It also determines the algorithms that the KMS key supports. You can't change the `KeySpec` after the KMS key is created. To further restrict the algorithms that can be used with the KMS key, use a condition key in its key policy or IAM policy. For more information, see [kms:EncryptionAlgorithm](https://docs.aws.amazon.com/kms/latest/developerguide/conditions-kms.html#conditions-kms-encryption-algorithm), [kms:MacAlgorithm](https://docs.aws.amazon.com/kms/latest/developerguide/conditions-kms.html#conditions-kms-mac-algorithm), [kms:KeyAgreementAlgorithm](https://docs.aws.amazon.com/kms/latest/developerguide/conditions-kms.html#conditions-kms-key-agreement-algorithm), or [kms:SigningAlgorithm](https://docs.aws.amazon.com/kms/latest/developerguide/conditions-kms.html#conditions-kms-signing-algorithm) in the Key Management Service Developer Guide .<br>Important:<br>[Amazon Web Services services that are integrated with KMS](http://aws.amazon.com/kms/features/#AWS_Service_Integration) use symmetric encryption KMS keys to protect your data. These services do not support asymmetric KMS keys or HMAC KMS keys.<br>KMS supports the following key specs for KMS keys:<br>- Symmetric encryption key (default)<br>- `SYMMETRIC_DEFAULT`<br>- HMAC keys (symmetric)<br>- `HMAC_224`<br>- `HMAC_256`<br>- `HMAC_384`<br>- `HMAC_512`<br>- Asymmetric RSA key pairs (encryption and decryption -or- signing and verification)<br>- `RSA_2048`<br>- `RSA_3072`<br>- `RSA_4096`<br>- Asymmetric NIST-standard elliptic curve key pairs (signing and verification -or- deriving shared secrets)<br>- `ECC_NIST_P256` (secp256r1)<br>- `ECC_NIST_P384` (secp384r1)<br>- `ECC_NIST_P521` (secp521r1)<br>- `ECC_NIST_EDWARDS25519` (ed25519) - signing and verification only<br>- Note: For ECC_NIST_EDWARDS25519 KMS keys, the ED25519_SHA_512 signing algorithm requires `MessageType:RAW`. The ED25519_PH_SHA_512 signing algorithm accepts `MessageType:RAW` for a full message. It also accepts `MessageType:PRE_HASH` for the SHA-512 digest of a message. With `MessageType:DIGEST`, ED25519_PH_SHA_512 hashes the input again. In the China Regions, ED25519_PH_SHA_512 supports only `MessageType:DIGEST`. `RAW` and `PRE_HASH` are not available.<br>- Other asymmetric elliptic curve key pairs (signing and verification)<br>- `ECC_SECG_P256K1` (secp256k1), commonly used for cryptocurrencies.<br>- Asymmetric ML-DSA key pairs (signing and verification)<br>- `ML_DSA_44`<br>- `ML_DSA_65`<br>- `ML_DSA_87`<br>- Asymmetric ML-KEM key pairs (establishing shared secrets)<br>- `ML_KEM_512`<br>- `ML_KEM_768`<br>- `ML_KEM_1024`<br>The ML-KEM key specs are not available in China Regions.<br>- SM2 key pairs (encryption and decryption -or- signing and verification -or- deriving shared secrets)<br>- `SM2` (China Regions only) |
| `Origin` | [OriginType](shapes-1.md#origintype) | no |  | The source of the key material for the KMS key. You cannot change the origin after you create the KMS key. The default is `AWS_KMS`, which means that KMS creates the key material.<br>To [create a KMS key with no key material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys-create-cmk.html) (for imported key material), set this value to `EXTERNAL`. For more information about importing key material into KMS, see [Importing Key Material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys.html) in the Key Management Service Developer Guide. The `EXTERNAL` origin value is valid only for symmetric KMS keys.<br>To [create a KMS key in an CloudHSM key store](https://docs.aws.amazon.com/kms/latest/developerguide/create-cmk-keystore.html) and create its key material in the associated CloudHSM cluster, set this value to `AWS_CLOUDHSM`. You must also use the `CustomKeyStoreId` parameter to identify the CloudHSM key store. The `KeySpec` value must be `SYMMETRIC_DEFAULT`.<br>To [create a KMS key in an external key store](https://docs.aws.amazon.com/kms/latest/developerguide/create-xks-keys.html), set this value to `EXTERNAL_KEY_STORE`. You must also use the `CustomKeyStoreId` parameter to identify the external key store and the `XksKeyId` parameter to identify the associated external key. The `KeySpec` value must be `SYMMETRIC_DEFAULT`. |
| `CustomKeyStoreId` | string | no | length 1..64 | Creates the KMS key in the specified [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html). The `ConnectionState` of the custom key store must be `CONNECTED`. To find the CustomKeyStoreID and ConnectionState use the DescribeCustomKeyStores operation.<br>This parameter is valid only for symmetric encryption KMS keys in a single Region. You cannot create any other type of KMS key in a custom key store.<br>When you create a KMS key in an CloudHSM key store, KMS generates a non-exportable 256-bit symmetric key in its associated CloudHSM cluster and associates it with the KMS key. When you create a KMS key in an external key store, you must use the `XksKeyId` parameter to specify an external key that serves as key material for the KMS key. |
| `BypassPolicyLockoutSafetyCheck` | boolean | no | model default `false` | Skips ("bypasses") the key policy lockout safety check. The default value is false.<br>Important:<br>Setting this value to true increases the risk that the KMS key becomes unmanageable. Do not set this value to true indiscriminately.<br>For more information, see [Default key policy](https://docs.aws.amazon.com/kms/latest/developerguide/key-policy-default.html#prevent-unmanageable-key) in the Key Management Service Developer Guide.<br>Use this parameter only when you intend to prevent the principal that is making the request from making a subsequent [PutKeyPolicy](https://docs.aws.amazon.com/kms/latest/APIReference/API_PutKeyPolicy.html) request on the KMS key. |
| `Tags` | list<[Tag](shapes-1.md#tag)> | no |  | Assigns one or more tags to the KMS key. Use this parameter to tag the KMS key when it is created. To tag an existing KMS key, use the TagResource operation.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>Note:<br>Tagging or untagging a KMS key can allow or deny permission to the KMS key. For details, see [ABAC for KMS](https://docs.aws.amazon.com/kms/latest/developerguide/abac.html) in the Key Management Service Developer Guide.<br>To use this parameter, you must have [kms:TagResource](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) permission in an IAM policy.<br>Each tag consists of a tag key and a tag value. Both the tag key and the tag value are required, but the tag value can be an empty (null) string. You cannot have more than one tag on a KMS key with the same tag key. If you specify an existing tag key with a different tag value, KMS replaces the current tag value with the specified one.<br>When you add tags to an Amazon Web Services resource, Amazon Web Services generates a cost allocation report with usage and costs aggregated by tags. Tags can also be used to control access to a KMS key. For details, see [Tags in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/tagging-keys.html). |
| `MultiRegion` | boolean | no |  | Creates a multi-Region primary key that you can replicate into other Amazon Web Services Regions. You cannot change this value after you create the KMS key.<br>For a multi-Region key, set this parameter to `True`. For a single-Region KMS key, omit this parameter or set it to `False`. The default value is `False`.<br>This operation supports multi-Region keys, an KMS feature that lets you create multiple interoperable KMS keys in different Amazon Web Services Regions. Because these KMS keys have the same key ID, key material, and other metadata, you can use them interchangeably to encrypt data in one Amazon Web Services Region and decrypt it in a different Amazon Web Services Region without re-encrypting the data or making a cross-Region call. For more information about multi-Region keys, see [Multi-Region keys in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html) in the Key Management Service Developer Guide.<br>This value creates a primary key, not a replica. To create a replica key, use the ReplicateKey operation.<br>You can create a symmetric or asymmetric multi-Region key, and you can create a multi-Region key with imported key material. However, you cannot create a multi-Region key in a custom key store. |
| `XksKeyId` | string | no | length 1..128; pattern `^[a-zA-Z0-9-_.]+$` | Identifies the [external key](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-external.html#concept-external-key) that serves as key material for the KMS key in an [external key store](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-external.html). Specify the ID that the [external key store proxy](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-external.html#concept-xks-proxy) uses to refer to the external key. For help, see the documentation for your external key store proxy.<br>This parameter is required for a KMS key with an `Origin` value of `EXTERNAL_KEY_STORE`. It is not valid for KMS keys with any other `Origin` value.<br>The external key must be an existing 256-bit AES symmetric encryption key hosted outside of Amazon Web Services in an external key manager associated with the external key store specified by the `CustomKeyStoreId` parameter. This key must be enabled and configured to perform encryption and decryption. Each KMS key in an external key store must use a different external key. For details, see [Requirements for a KMS key in an external key store](https://docs.aws.amazon.com/kms/latest/developerguide/create-xks-keys.html#xks-key-requirements) in the Key Management Service Developer Guide.<br>Each KMS key in an external key store is associated two backing keys. One is key material that KMS generates. The other is the external key specified by this parameter. When you use the KMS key in an external key store to encrypt data, the encryption operation is performed first by KMS using the KMS key material, and then by the external key manager using the specified external key, a process known as double encryption. For details, see [Double encryption](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-external.html#concept-double-encryption) in the Key Management Service Developer Guide. |

Response (`CreateKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyMetadata` | [KeyMetadata](shapes-1.md#keymetadata) |  | Metadata associated with the KMS key. |

Errors: [`CloudHsmClusterInvalidConfigurationException`](shapes-1.md#cloudhsmclusterinvalidconfigurationexception), [`CustomKeyStoreInvalidStateException`](shapes-1.md#customkeystoreinvalidstateexception), [`CustomKeyStoreNotFoundException`](shapes-1.md#customkeystorenotfoundexception), [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`MalformedPolicyDocumentException`](shapes-1.md#malformedpolicydocumentexception), [`TagException`](shapes-1.md#tagexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception), [`XksKeyAlreadyInUseException`](shapes-1.md#xkskeyalreadyinuseexception), [`XksKeyInvalidConfigurationException`](shapes-1.md#xkskeyinvalidconfigurationexception), [`XksKeyNotFoundException`](shapes-1.md#xkskeynotfoundexception)

### `Decapsulate`

- Recovers the shared secret that was encapsulated with the public key of an ML-KEM KMS key. Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM), specified in [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) on the NIST website, is a post-quantum algorithm for establishing a shared secret between two parties. For an example of how two parties establish a shared secret over an insecure channel using ML-KEM, see [ML-KEM keys in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/pqkeys.html#mlkem) in the Key Management Service Developer Guide.<br>The Decapsulate operation is not available in China Regions.<br>`Decapsulate` returns the shared secret as a 32-byte value. You can use it directly as key material, or run it through a key derivation function to derive multiple keys and nonces.<br>Important:<br>`Decapsulate` returns an `InvalidCiphertextException` when the length of the `SharedSecretCiphertextBlob` is inconsistent with the ML-KEM key spec. In all other cases, `Decapsulate` returns a 32-byte pseudo-random value. This is true even when the `SharedSecretCiphertextBlob` was created using a different ML-KEM key or altered from its original value. This behavior is a security feature called implicit rejection that helps protect against chosen-ciphertext attacks.<br>Because a response does not indicate that the ciphertext and key are valid, confirm the two parties derived the same shared secret before using it.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:Decapsulate](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- Encapsulate<br>- CreateKey<br>- GetPublicKey<br>- DescribeKey<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.Decapsulate`
- CLI: `aws kms decapsulate`
- boto3: `decapsulate` (client `kms`)
- IAM actions: `kms:Decapsulate`

Request (`DecapsulateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies the asymmetric ML-KEM KMS key whose public key was used to produce the encapsulated shared secret. KMS uses the private key in the specified key pair to decapsulate the shared secret.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. To get the alias name and alias ARN, use ListAliases. |
| `SharedSecretCiphertextBlob` | blob | yes | length 1..6144 | The encapsulated (ciphertext) form of the shared secret to recover. This is the `SharedSecretCiphertextBlob` value that the Encapsulate operation returns. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded. |
| `EncapsulationAlgorithm` | [EncapsulationAlgorithmSpec](shapes-1.md#encapsulationalgorithmspec) | yes |  | Specifies the key encapsulation algorithm used to recover the shared secret. The only valid value is `ML_KEM`. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |

Response (`DecapsulateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string | length 1..2048 | The identifier of the ML-KEM KMS key used to decapsulate the shared secret. |
| `SharedSecret` | blob | length 1..4096; sensitive | The plaintext shared secret recovered from the encapsulated form. It is a 32-byte value that matches the shared secret held by the encapsulating party. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded. |
| `EncapsulationAlgorithm` | [EncapsulationAlgorithmSpec](shapes-1.md#encapsulationalgorithmspec) |  | The key encapsulation algorithm used to recover the shared secret. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidCiphertextException`](shapes-1.md#invalidciphertextexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`InvalidKeyUsageException`](shapes-1.md#invalidkeyusageexception), [`KeyUnavailableException`](shapes-1.md#keyunavailableexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `Decrypt`

- Decrypts ciphertext that was encrypted by a KMS key using any of the following operations:<br>- Encrypt<br>- GenerateDataKey<br>- GenerateDataKeyPair<br>- GenerateDataKeyWithoutPlaintext<br>- GenerateDataKeyPairWithoutPlaintext<br>You can use this operation to decrypt ciphertext that was encrypted under a symmetric encryption KMS key or an asymmetric encryption KMS key. When the KMS key is asymmetric, you must specify the KMS key and the encryption algorithm that was used to encrypt the ciphertext. For information about asymmetric KMS keys, see [Asymmetric KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html) in the Key Management Service Developer Guide.<br>The `Decrypt` operation also decrypts ciphertext that was encrypted outside of KMS by the public key in an KMS asymmetric KMS key. However, it cannot decrypt symmetric ciphertext produced by other libraries, such as the [Amazon Web Services Encryption SDK](https://docs.aws.amazon.com/encryption-sdk/latest/developer-guide/) or [Amazon S3 client-side encryption](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingClientSideEncryption.html). These libraries return a ciphertext format that is incompatible with KMS.<br>If the ciphertext was encrypted under a symmetric encryption KMS key, the `KeyId` parameter is optional. KMS can get this information from metadata that it adds to the symmetric ciphertext blob. This feature adds durability to your implementation by ensuring that authorized users can decrypt ciphertext decades after it was encrypted, even if they've lost track of the key ID. However, specifying the KMS key is always recommended as a best practice. When you use the `KeyId` parameter to specify a KMS key, KMS only uses the KMS key you specify. If the ciphertext was encrypted under a different KMS key, the `Decrypt` operation fails. This practice ensures that you use the KMS key that you intend.<br>Whenever possible, use key policies to give users permission to call the `Decrypt` operation on a particular KMS key, instead of using IAM policies. Otherwise, you might create an IAM policy that gives the user `Decrypt` permission on all KMS keys. This user could decrypt ciphertext that was encrypted by KMS keys in other accounts if the key policy for the cross-account KMS key permits it. If you must use an IAM policy for `Decrypt` permissions, limit the user to particular KMS keys or particular trusted accounts. For details, see [Best practices for IAM policies](https://docs.aws.amazon.com/kms/latest/developerguide/iam-policies.html#iam-policies-best-practices) in the Key Management Service Developer Guide.<br>`Decrypt` also supports [Amazon Web Services Nitro Enclaves](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/nitro-enclave.html) and NitroTPM, which provide attested environments in Amazon EC2. To call `Decrypt` for a Nitro enclave or NitroTPM, use the [Amazon Web Services Nitro Enclaves SDK](https://docs.aws.amazon.com/enclaves/latest/user/developing-applications.html#sdk) or any Amazon Web Services SDK. Use the `Recipient` parameter to provide the attestation document for the attested environment. Instead of the plaintext data, the response includes the plaintext data encrypted with the public key from the attestation document (`CiphertextForRecipient`). For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see [Cryptographic attestation support in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) in the Key Management Service Developer Guide.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: Yes. To specify a KMS key in a different Amazon Web Services account, use the [key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN) or [alias ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-alias-ARN). A short [key ID](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-id) is also acceptable when decrypting symmetric ciphertexts, though using a full key ARN is recommended to be more explicit about the intended KMS key.<br>Required permissions: [kms:Decrypt](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- Encrypt<br>- GenerateDataKey<br>- GenerateDataKeyPair<br>- ReEncrypt<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.Decrypt`
- CLI: `aws kms decrypt`
- boto3: `decrypt` (client `kms`)
- IAM actions: `kms:Decrypt`

Request (`DecryptRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CiphertextBlob` | blob | no | length 1..6144 | Ciphertext to be decrypted. The blob includes metadata.<br>This parameter is required in all cases except when `DryRun` is `true` and `DryRunModifiers` is set to `IGNORE_CIPHERTEXT`. |
| `EncryptionContext` | map<string, string> | no |  | Specifies the encryption context to use when decrypting the data. An encryption context is valid only for [cryptographic operations](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#cryptographic-operations) with a symmetric encryption KMS key. The standard asymmetric encryption algorithms and HMAC algorithms that KMS uses do not support an encryption context.<br>An encryption context is a collection of non-secret key-value pairs that represent additional authenticated data. When you use an encryption context to encrypt data, you must specify the same (an exact case-sensitive match) encryption context to decrypt the data. An encryption context is supported only on operations with symmetric encryption KMS keys. On operations with symmetric encryption KMS keys, an encryption context is optional, but it is strongly recommended.<br>For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/encrypt_context.html) in the Key Management Service Developer Guide. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `KeyId` | string | no | length 1..2048 | Specifies the KMS key that KMS uses to decrypt the ciphertext.<br>Enter a key ID of the KMS key that was used to encrypt the ciphertext. If you identify a different KMS key, the `Decrypt` operation throws an `IncorrectKeyException`.<br>This parameter is required only when the ciphertext was encrypted under an asymmetric KMS key or when `DryRun` is `true` and `DryRunModifiers` is set to `IGNORE_CIPHERTEXT`. If you used a symmetric encryption KMS key, KMS can get the KMS key from metadata that it adds to the symmetric ciphertext blob. However, it is always recommended as a best practice. This practice ensures that you use the KMS key that you intend.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you should use the key ARN or alias ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. To get the alias name and alias ARN, use ListAliases. |
| `EncryptionAlgorithm` | [EncryptionAlgorithmSpec](shapes-1.md#encryptionalgorithmspec) | no |  | Specifies the encryption algorithm that will be used to decrypt the ciphertext. Specify the same algorithm that was used to encrypt the data. If you specify a different algorithm, the `Decrypt` operation fails.<br>This parameter is required only when the ciphertext was encrypted under an asymmetric KMS key. The default value, `SYMMETRIC_DEFAULT`, represents the only supported algorithm that is valid for symmetric encryption KMS keys. |
| `Recipient` | [RecipientInfo](shapes-1.md#recipientinfo) | no |  | A signed [attestation document](https://docs.aws.amazon.com/enclaves/latest/user/nitro-enclave-concepts.html#term-attestdoc) from an Amazon Web Services Nitro enclave or NitroTPM, and the encryption algorithm to use with the public key in the attestation document. The only valid encryption algorithm is `RSAES_OAEP_SHA_256`.<br>This parameter supports the [Amazon Web Services Nitro Enclaves SDK](https://docs.aws.amazon.com/enclaves/latest/user/developing-applications.html#sdk) or any Amazon Web Services SDK for Amazon Web Services Nitro Enclaves. It supports any Amazon Web Services SDK for Amazon Web Services NitroTPM.<br>When you use this parameter, instead of returning the plaintext data, KMS encrypts the plaintext data with the public key in the attestation document, and returns the resulting ciphertext in the `CiphertextForRecipient` field in the response. This ciphertext can be decrypted only with the private key in the attested environment. The `Plaintext` field in the response is null or empty.<br>For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see [Cryptographic attestation support in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) in the Key Management Service Developer Guide. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |
| `DryRunModifiers` | list<[DryRunModifierType](shapes-1.md#dryrunmodifiertype)> | no |  | Specifies the modifiers to apply to the dry run operation. `DryRunModifiers` is an optional parameter that only applies when `DryRun` is set to `true`.<br>When set to `IGNORE_CIPHERTEXT`, KMS performs only authorization validation without ciphertext validation. This allows you to test permissions without requiring a valid ciphertext blob.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |

Response (`DecryptResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string | length 1..2048 | The Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) of the KMS key that was used to decrypt the ciphertext. |
| `Plaintext` | blob | length 1..4096; sensitive | Decrypted plaintext data. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded.<br>If the response includes the `CiphertextForRecipient` field, the `Plaintext` field is null or empty. |
| `EncryptionAlgorithm` | [EncryptionAlgorithmSpec](shapes-1.md#encryptionalgorithmspec) |  | The encryption algorithm that was used to decrypt the ciphertext. |
| `CiphertextForRecipient` | blob | length 1..6144 | The plaintext data encrypted with the public key from the attestation document. This ciphertext can be decrypted only by using a private key from the attested environment.<br>This field is included in the response only when the `Recipient` parameter in the request includes a valid attestation document from an Amazon Web Services Nitro enclave or NitroTPM. For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see [Cryptographic attestation support in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) in the Key Management Service Developer Guide. |
| `KeyMaterialId` | string | length 64..64; pattern `^[a-f0-9]+$` | The identifier of the key material used to decrypt the ciphertext. This field is present only when the operation uses a symmetric encryption KMS key. This field is omitted if the request includes the `Recipient` parameter. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`IncorrectKeyException`](shapes-1.md#incorrectkeyexception), [`InvalidCiphertextException`](shapes-1.md#invalidciphertextexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`InvalidKeyUsageException`](shapes-1.md#invalidkeyusageexception), [`KeyUnavailableException`](shapes-1.md#keyunavailableexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `Decrypt`, lines 1703-1716 of the model file, verbatim): To decrypt data with an asymmetric encryption KMS key

```json
          {
            "title": "To decrypt data with an asymmetric encryption KMS key",
            "documentation": "The following example decrypts data that was encrypted with an asymmetric encryption KMS key. When the KMS encryption key is asymmetric, you must specify the KMS key ID and the encryption algorithm that was used to encrypt the data.",
            "input": {
              "CiphertextBlob": "<binary data>",
              "KeyId": "0987dcba-09fe-87dc-65ba-ab0987654321",
              "EncryptionAlgorithm": "RSAES_OAEP_SHA_256"
            },
            "output": {
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/0987dcba-09fe-87dc-65ba-ab0987654321",
              "Plaintext": "<binary data>",
              "EncryptionAlgorithm": "RSAES_OAEP_SHA_256"
            }
          },
```

Example from the model (`smithy.api#examples` of `Decrypt`, lines 1717-1730 of the model file, verbatim): To decrypt data with a symmetric encryption KMS key

```json
          {
            "title": "To decrypt data with a symmetric encryption KMS key",
            "documentation": "The following example decrypts data that was encrypted with a symmetric encryption KMS key. The KeyId is not required when decrypting with a symmetric encryption key, but it is a best practice.",
            "input": {
              "CiphertextBlob": "<binary data>",
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"
            },
            "output": {
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
              "Plaintext": "<binary data>",
              "EncryptionAlgorithm": "SYMMETRIC_DEFAULT",
              "KeyMaterialId": "0b7fd7ddbac6eef27907413567cad8c810e2883dc8a7534067a82ee1142fc1e6"
            }
          }
```

### `DeleteAlias`

- Deletes the specified alias.<br>Note:<br>Adding, deleting, or updating an alias can allow or deny permission to the KMS key. For details, see [ABAC for KMS](https://docs.aws.amazon.com/kms/latest/developerguide/abac.html) in the Key Management Service Developer Guide.<br>Because an alias is not a property of a KMS key, you can delete and change the aliases of a KMS key without affecting the KMS key. Also, aliases do not appear in the response from the DescribeKey operation. To get the aliases of all KMS keys, use the ListAliases operation.<br>Each KMS key can have multiple aliases. To change the alias of a KMS key, use DeleteAlias to delete the current alias and CreateAlias to create a new alias. To associate an existing alias with a different KMS key, call UpdateAlias.<br>Cross-account use: No. You cannot perform this operation on an alias in a different Amazon Web Services account.<br>Required permissions<br>- [kms:DeleteAlias](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) on the alias (IAM policy).<br>- [kms:DeleteAlias](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) on the KMS key (key policy).<br>For details, see [Controlling access to aliases](https://docs.aws.amazon.com/kms/latest/developerguide/kms-alias.html#alias-access) in the Key Management Service Developer Guide.<br>Related operations:<br>- CreateAlias<br>- ListAliases<br>- UpdateAlias<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.DeleteAlias`
- CLI: `aws kms delete-alias`
- boto3: `delete_alias` (client `kms`)
- IAM actions: `kms:DeleteAlias`

Request (`DeleteAliasRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `AliasName` | string | yes | length 1..256; pattern `^[a-zA-Z0-9:/_-]+$` | The alias to be deleted. The alias name must begin with `alias/` followed by the alias name, such as `alias/ExampleAlias`. |

Response: none

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `DeleteAlias`, lines 1853-1859 of the model file, verbatim): To delete an alias

```json
          {
            "title": "To delete an alias",
            "documentation": "The following example deletes the specified alias.",
            "input": {
              "AliasName": "alias/ExampleAlias"
            }
          }
```

### `DeleteCustomKeyStore`

- Deletes a [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html). This operation does not affect any backing elements of the custom key store. It does not delete the CloudHSM cluster that is associated with an CloudHSM key store, or affect any users or keys in the cluster. For an external key store, it does not affect the external key store proxy, external key manager, or any external keys.<br>This operation is part of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and control of a key store that you own and manage.<br>The custom key store that you delete cannot contain any [KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#kms_keys). Before deleting the key store, verify that you will never need to use any of the KMS keys in the key store for any [cryptographic operations](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#cryptographic-operations). Then, use ScheduleKeyDeletion to delete the KMS keys from the key store. After the required waiting period expires and all KMS keys are deleted from the custom key store, use DisconnectCustomKeyStore to disconnect the key store from KMS. Then, you can delete the custom key store.<br>For keys in an CloudHSM key store, the `ScheduleKeyDeletion` operation makes a best effort to delete the key material from the associated cluster. However, you might need to manually [delete the orphaned key material](https://docs.aws.amazon.com/kms/latest/developerguide/fix-keystore.html#fix-keystore-orphaned-key) from the cluster and its backups. KMS never creates, manages, or deletes cryptographic keys in the external key manager associated with an external key store. You must manage them using your external key manager tools.<br>Instead of deleting the custom key store, consider using the DisconnectCustomKeyStore operation to disconnect the custom key store from its backing key store. While the key store is disconnected, you cannot create or use the KMS keys in the key store. But, you do not need to delete KMS keys and you can reconnect a disconnected custom key store at any time.<br>If the operation succeeds, it returns a JSON object with no properties.<br>Cross-account use: No. You cannot perform this operation on a custom key store in a different Amazon Web Services account.<br>Required permissions: [kms:DeleteCustomKeyStore](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (IAM policy)<br>Related operations:<br>- ConnectCustomKeyStore<br>- CreateCustomKeyStore<br>- DescribeCustomKeyStores<br>- DisconnectCustomKeyStore<br>- UpdateCustomKeyStore<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.DeleteCustomKeyStore`
- CLI: `aws kms delete-custom-key-store`
- boto3: `delete_custom_key_store` (client `kms`)
- IAM actions: `kms:DeleteCustomKeyStore`

Request (`DeleteCustomKeyStoreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomKeyStoreId` | string | yes | length 1..64 | Enter the ID of the custom key store you want to delete. To find the ID of a custom key store, use the DescribeCustomKeyStores operation. |

Response (`DeleteCustomKeyStoreResponse`):

(no members)

Errors: [`CustomKeyStoreHasCMKsException`](shapes-1.md#customkeystorehascmksexception), [`CustomKeyStoreInvalidStateException`](shapes-1.md#customkeystoreinvalidstateexception), [`CustomKeyStoreNotFoundException`](shapes-1.md#customkeystorenotfoundexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception)

Example from the model (`smithy.api#examples` of `DeleteCustomKeyStore`, lines 1903-1910 of the model file, verbatim): To delete a custom key store from AWS KMS

```json
          {
            "title": "To delete a custom key store from AWS KMS",
            "documentation": "This example deletes a custom key store from AWS KMS. This operation does not affect the backing key store, such as a CloudHSM cluster, external key store proxy, or your external key manager. This operation doesn't return any data. To verify that the operation was successful, use the DescribeCustomKeyStores operation.",
            "input": {
              "CustomKeyStoreId": "cks-1234567890abcdef0"
            },
            "output": {}
          }
```

### `DeleteImportedKeyMaterial`

- Deletes key material that was previously imported. This operation makes the specified KMS key temporarily unusable. To restore the usability of the KMS key, reimport the same key material. For more information about importing key material into KMS, see [Importing Key Material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys.html) in the Key Management Service Developer Guide.<br>When the specified KMS key is in the `PendingDeletion` state, this operation does not change the KMS key's state. Otherwise, it changes the KMS key's state to `PendingImport`.<br>Considerations for multi-Region symmetric encryption keys<br>- When you delete the key material of a primary Region key that is in `PENDING_ROTATION` or `PENDING_MULTI_REGION_IMPORT_AND_ROTATION`state, you'll also be deleting the key materials for the replica Region keys.<br>- If you delete any key material of a replica Region key, the primary Region key and other replica Region keys remain unchanged.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:DeleteImportedKeyMaterial](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- GetParametersForImport<br>- ListKeyRotations<br>- ImportKeyMaterial<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.DeleteImportedKeyMaterial`
- CLI: `aws kms delete-imported-key-material`
- boto3: `delete_imported_key_material` (client `kms`)
- IAM actions: `kms:DeleteImportedKeyMaterial`

Request (`DeleteImportedKeyMaterialRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies the KMS key from which you are deleting imported key material. The `Origin` of the KMS key must be `EXTERNAL`.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `KeyMaterialId` | string | no | length 64..64; pattern `^[a-f0-9]+$` | Identifies the imported key material you are deleting.<br>Important:<br>If no KeyMaterialId is specified, KMS deletes the current key material.<br>To get the list of key material IDs associated with a KMS key, use ListKeyRotations. |

Response (`DeleteImportedKeyMaterialResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string | length 1..2048 | The Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) of the KMS key from which the key material was deleted. |
| `KeyMaterialId` | string | length 0..64; pattern `^[a-f0-9]+$` | Identifies the deleted key material. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `DeleteImportedKeyMaterial`, lines 1967-1974 of the model file, verbatim): To delete imported key material

```json
          {
            "title": "To delete imported key material",
            "documentation": "The following example deletes the imported key material from the specified KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
              "KeyMaterialId": "0b7fd7ddbac6eef27907413567cad8c810e2883dc8a7534067a82ee1142fc1e6"
            }
          }
```

### `DeriveSharedSecret`

- Derives a shared secret using a key agreement algorithm.<br>Note:<br>You must use an asymmetric NIST-standard elliptic curve (ECC) or SM2 (China Regions only) KMS key pair with a `KeyUsage` value of `KEY_AGREEMENT` to call DeriveSharedSecret.<br>DeriveSharedSecret uses the [Elliptic Curve Cryptography Cofactor Diffie-Hellman Primitive](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-56Ar3.pdf#page=60) (ECDH) to establish a key agreement between two peers by deriving a shared secret from their elliptic curve public-private key pairs. You can use the raw shared secret that DeriveSharedSecret returns to derive a symmetric key that can encrypt and decrypt data that is sent between the two peers, or that can generate and verify HMACs. KMS recommends that you follow [NIST recommendations for key derivation](https://nvlpubs.nist.gov/nistpubs/SpecialPublications/NIST.SP.800-56Cr2.pdf) when using the raw shared secret to derive a symmetric key.<br>The following workflow demonstrates how to establish key agreement over an insecure communication channel using DeriveSharedSecret.<br>- Alice calls CreateKey to create an asymmetric KMS key pair with a `KeyUsage` value of `KEY_AGREEMENT`.<br>The asymmetric KMS key must use a NIST-standard elliptic curve (ECC) or SM2 (China Regions only) key spec.<br>- Bob creates an elliptic curve key pair.<br>Bob can call CreateKey to create an asymmetric KMS key pair or generate a key pair outside of KMS. Bob's key pair must use the same NIST-standard elliptic curve (ECC) or SM2 (China Regions ony) curve as Alice.<br>- Alice and Bob exchange their public keys through an insecure communication channel (like the internet).<br>Use GetPublicKey to download the public key of your asymmetric KMS key pair.<br>Note:<br>KMS strongly recommends verifying that the public key you receive came from the expected party before using it to derive a shared secret.<br>- Alice calls DeriveSharedSecret.<br>KMS uses the private key from the KMS key pair generated in Step 1, Bob's public key, and the Elliptic Curve Cryptography Cofactor Diffie-Hellman Primitive to derive the shared secret. The private key in your KMS key pair never leaves KMS unencrypted. DeriveSharedSecret returns the raw shared secret.<br>- Bob uses the Elliptic Curve Cryptography Cofactor Diffie-Hellman Primitive to calculate the same raw secret using his private key and Alice's public key.<br>To derive a shared secret you must provide a key agreement algorithm, the private key of the caller's asymmetric NIST-standard elliptic curve or SM2 (China Regions only) KMS key pair, and the public key from your peer's NIST-standard elliptic curve or SM2 (China Regions only) key pair. The public key can be from another asymmetric KMS key pair or from a key pair generated outside of KMS, but both key pairs must be on the same elliptic curve.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:DeriveSharedSecret](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- CreateKey<br>- GetPublicKey<br>- DescribeKey<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.DeriveSharedSecret`
- CLI: `aws kms derive-shared-secret`
- boto3: `derive_shared_secret` (client `kms`)
- IAM actions: `kms:DeriveSharedSecret`

Request (`DeriveSharedSecretRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies an asymmetric NIST-standard ECC or SM2 (China Regions only) KMS key. KMS uses the private key in the specified key pair to derive the shared secret. The key usage of the KMS key must be `KEY_AGREEMENT`. To find the `KeyUsage` of a KMS key, use the DescribeKey operation.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. To get the alias name and alias ARN, use ListAliases. |
| `KeyAgreementAlgorithm` | [KeyAgreementAlgorithmSpec](shapes-1.md#keyagreementalgorithmspec) | yes |  | Specifies the key agreement algorithm used to derive the shared secret. The only valid value is `ECDH`. |
| `PublicKey` | blob | yes | length 1..8192 | Specifies the public key in your peer's NIST-standard elliptic curve (ECC) or SM2 (China Regions only) key pair.<br>The public key must be a DER-encoded X.509 public key, also known as `SubjectPublicKeyInfo` (SPKI), as defined in [RFC 5280](https://tools.ietf.org/html/rfc5280).<br>GetPublicKey returns the public key of an asymmetric KMS key pair in the required DER-encoded format.<br>Note:<br>If you use [Amazon Web Services CLI version 1](https://docs.aws.amazon.com/cli/v1/userguide/cli-chap-welcome.html), you must provide the DER-encoded X.509 public key in a file. Otherwise, the Amazon Web Services CLI Base64-encodes the public key a second time, resulting in a `ValidationException`.<br>You can specify the public key as binary data in a file using fileb (`fileb://<path-to-file>`) or in-line using a Base64 encoded string. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |
| `Recipient` | [RecipientInfo](shapes-1.md#recipientinfo) | no |  | A signed [attestation document](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/nitro-enclave-how.html#term-attestdoc) from an Amazon Web Services Nitro enclave or NitroTPM, and the encryption algorithm to use with the public key in the attestation document. The only valid encryption algorithm is `RSAES_OAEP_SHA_256`.<br>This parameter only supports attestation documents for Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM. To call DeriveSharedSecret generate an attestation document use either [Amazon Web Services Nitro Enclaves SDK](https://docs.aws.amazon.com/enclaves/latest/user/developing-applications.html#sdk) for an Amazon Web Services Nitro Enclaves or [Amazon Web Services NitroTPM tools](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/attestation-get-doc.html) for Amazon Web Services NitroTPM. Then use the Recipient parameter from any Amazon Web Services SDK to provide the attestation document for the attested environment.<br>When you use this parameter, instead of returning a plaintext copy of the shared secret, KMS encrypts the plaintext shared secret under the public key in the attestation document, and returns the resulting ciphertext in the `CiphertextForRecipient` field in the response. This ciphertext can be decrypted only with the private key in the attested environment. The `CiphertextBlob` field in the response contains the encrypted shared secret derived from the KMS key specified by the `KeyId` parameter and public key specified by the `PublicKey` parameter. The `SharedSecret` field in the response is null or empty.<br>For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see [Cryptographic attestation support in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) in the Key Management Service Developer Guide. |

Response (`DeriveSharedSecretResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string | length 1..2048 | Identifies the KMS key used to derive the shared secret. |
| `SharedSecret` | blob | length 1..4096; sensitive | The raw secret derived from the specified key agreement algorithm, private key in the asymmetric KMS key, and your peer's public key.<br>If the response includes the `CiphertextForRecipient` field, the `SharedSecret` field is null or empty. |
| `CiphertextForRecipient` | blob | length 1..6144 | The plaintext shared secret encrypted with the public key from the attestation document. This ciphertext can be decrypted only by using a private key from the attested environment.<br>This field is included in the response only when the `Recipient` parameter in the request includes a valid attestation document from an Amazon Web Services Nitro enclave or NitroTPM. For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see [Cryptographic attestation support in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) in the Key Management Service Developer Guide. |
| `KeyAgreementAlgorithm` | [KeyAgreementAlgorithmSpec](shapes-1.md#keyagreementalgorithmspec) |  | Identifies the key agreement algorithm used to derive the shared secret. |
| `KeyOrigin` | [OriginType](shapes-1.md#origintype) |  | The source of the key material for the specified KMS key.<br>When this value is `AWS_KMS`, KMS created the key material. When this value is `EXTERNAL`, the key material was imported or the KMS key doesn't have any key material.<br>The only valid values for DeriveSharedSecret are `AWS_KMS` and `EXTERNAL`. DeriveSharedSecret does not support KMS keys with a `KeyOrigin` value of `AWS_CLOUDHSM` or `EXTERNAL_KEY_STORE`. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`InvalidKeyUsageException`](shapes-1.md#invalidkeyusageexception), [`KeyUnavailableException`](shapes-1.md#keyunavailableexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DescribeCustomKeyStores`

- Gets information about [custom key stores](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html) in the account and Region.<br>This operation is part of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and control of a key store that you own and manage.<br>By default, this operation returns information about all custom key stores in the account and Region. To get only information about a particular custom key store, use either the `CustomKeyStoreName` or `CustomKeyStoreId` parameter (but not both).<br>To determine whether the custom key store is connected to its CloudHSM cluster or external key store proxy, use the `ConnectionState` element in the response. If an attempt to connect the custom key store failed, the `ConnectionState` value is `FAILED` and the `ConnectionErrorCode` element in the response indicates the cause of the failure. For help interpreting the `ConnectionErrorCode`, see CustomKeyStoresListEntry.<br>Custom key stores have a `DISCONNECTED` connection state if the key store has never been connected or you used the DisconnectCustomKeyStore operation to disconnect it. Otherwise, the connection state is CONNECTED. If your custom key store connection state is `CONNECTED` but you are having trouble using it, verify that the backing store is active and available. For an CloudHSM key store, verify that the associated CloudHSM cluster is active and contains the minimum number of HSMs required for the operation, if any. For an external key store, verify that the external key store proxy and its associated external key manager are reachable and enabled.<br>For help repairing your CloudHSM key store, see the [Troubleshooting CloudHSM key stores](https://docs.aws.amazon.com/kms/latest/developerguide/fix-keystore.html). For help repairing your external key store, see the [Troubleshooting external key stores](https://docs.aws.amazon.com/kms/latest/developerguide/xks-troubleshooting.html). Both topics are in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a custom key store in a different Amazon Web Services account.<br>Required permissions: [kms:DescribeCustomKeyStores](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (IAM policy)<br>Related operations:<br>- ConnectCustomKeyStore<br>- CreateCustomKeyStore<br>- DeleteCustomKeyStore<br>- DisconnectCustomKeyStore<br>- UpdateCustomKeyStore<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.DescribeCustomKeyStores`
- CLI: `aws kms describe-custom-key-stores`
- boto3: `describe_custom_key_stores` (client `kms`)
- IAM actions: `kms:DescribeCustomKeyStores`
- Paginated: inputToken `Marker`, outputToken `NextMarker`, items `CustomKeyStores`, pageSize `Limit`

Request (`DescribeCustomKeyStoresRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomKeyStoreId` | string | no | length 1..64 | Gets only information about the specified custom key store. Enter the key store ID.<br>By default, this operation gets information about all custom key stores in the account and Region. To limit the output to a particular custom key store, provide either the `CustomKeyStoreId` or `CustomKeyStoreName` parameter, but not both. |
| `CustomKeyStoreName` | string | no | length 1..256 | Gets only information about the specified custom key store. Enter the friendly name of the custom key store.<br>By default, this operation gets information about all custom key stores in the account and Region. To limit the output to a particular custom key store, provide either the `CustomKeyStoreId` or `CustomKeyStoreName` parameter, but not both. |
| `Limit` | integer | no | range 1..1000 | Use this parameter to specify the maximum number of items to return. When this value is present, KMS does not return more than the specified number of items, but it might return fewer. |
| `Marker` | string | no | length 1..1024; pattern `^[\u0020-\u00FF]*$` | Use this parameter in a subsequent request after you receive a response with truncated results. Set it to the value of `NextMarker` from the truncated response you just received. |

Response (`DescribeCustomKeyStoresResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CustomKeyStores` | list<[CustomKeyStoresListEntry](shapes-1.md#customkeystoreslistentry)> |  | Contains metadata about each custom key store. |
| `NextMarker` | string | length 1..1024; pattern `^[\u0020-\u00FF]*$` | When `Truncated` is true, this element is present and contains the value to use for the `Marker` parameter in a subsequent request. |
| `Truncated` | boolean | model default `false` | A flag that indicates whether there are more items in the list. When this value is true, the list in this response is truncated. To get more items, pass the value of the `NextMarker` element in this response to the `Marker` parameter in a subsequent request. |

Errors: [`CustomKeyStoreNotFoundException`](shapes-1.md#customkeystorenotfoundexception), [`InvalidMarkerException`](shapes-1.md#invalidmarkerexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception)

Example from the model (`smithy.api#examples` of `DescribeCustomKeyStores`, lines 2201-2207 of the model file, verbatim): To get detailed information about custom key stores in the account and Region

```json
          {
            "title": "To get detailed information about custom key stores in the account and Region",
            "documentation": "This example gets detailed information about all AWS KMS custom key stores in an AWS account and Region. To get all key stores, do not enter a custom key store name or ID.",
            "output": {
              "CustomKeyStores": []
            }
          }
```

### `DescribeKey`

- Provides detailed information about a KMS key. You can run `DescribeKey` on a [customer managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-mgn-key) or an [Amazon Web Services managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-key).<br>This detailed information includes the key ARN, creation date (and deletion date, if applicable), the key state, and the origin and expiration date (if any) of the key material. It includes fields, like `KeySpec`, that help you distinguish different types of KMS keys. It also displays the key usage (encryption, signing, or generating and verifying MACs) and the algorithms that the KMS key supports.<br>For [multi-Region keys](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html), `DescribeKey` displays the primary key and all related replica keys. For KMS keys in [CloudHSM key stores](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-cloudhsm.html), it includes information about the key store, such as the key store ID and the CloudHSM cluster ID. For KMS keys in [external key stores](https://docs.aws.amazon.com/kms/latest/developerguide/keystore-external.html), it includes the custom key store ID and the ID of the external key.<br>`DescribeKey` does not return the following information:<br>- Aliases associated with the KMS key. To get this information, use ListAliases.<br>- Whether automatic key rotation is enabled on the KMS key. To get this information, use GetKeyRotationStatus. Also, some key states prevent a KMS key from being automatically rotated. For details, see [How key rotation works](https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html#rotate-keys-how-it-works) in the Key Management Service Developer Guide.<br>- Tags on the KMS key. To get this information, use ListResourceTags.<br>- Key policies and grants on the KMS key. To get this information, use GetKeyPolicy and ListGrants.<br>In general, `DescribeKey` is a non-mutating operation. It returns data about KMS keys, but doesn't change them. However, Amazon Web Services services use `DescribeKey` to create [Amazon Web Services managed keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-key) from a predefined Amazon Web Services alias with no key ID.<br>Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:DescribeKey](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- GetKeyPolicy<br>- GetKeyRotationStatus<br>- ListAliases<br>- ListGrants<br>- ListKeys<br>- ListResourceTags<br>- ListRetirableGrants<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.DescribeKey`
- CLI: `aws kms describe-key`
- boto3: `describe_key` (client `kms`)
- IAM actions: `kms:DescribeKey`

Request (`DescribeKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Describes the specified KMS key.<br>If you specify a predefined Amazon Web Services alias (an Amazon Web Services alias with no key ID), KMS associates the alias with an [Amazon Web Services managed key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-key) and returns its `KeyId` and `Arn` in the response.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. To get the alias name and alias ARN, use ListAliases. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |

Response (`DescribeKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyMetadata` | [KeyMetadata](shapes-1.md#keymetadata) |  | Metadata associated with the key. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `DescribeKey`, lines 2301-2329 of the model file, verbatim): To get details about a KMS key in an AWS CloudHSM key store

```json
          {
            "title": "To get details about a KMS key in an AWS CloudHSM key store",
            "documentation": "The following example gets the metadata of a KMS key in an AWS CloudHSM key store.",
            "input": {
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"
            },
            "output": {
              "KeyMetadata": {
                "AWSAccountId": "123456789012",
                "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
                "Arn": "arn:aws:kms:us-west-2:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab",
                "CreationDate": 1646160362.664,
                "Description": "CloudHSM key store test key",
                "Enabled": true,
                "MultiRegion": false,
                "KeyManager": "CUSTOMER",
                "KeyState": "Enabled",
                "KeyUsage": "ENCRYPT_DECRYPT",
                "Origin": "AWS_CLOUDHSM",
                "CloudHsmClusterId": "cluster-234abcdefABC",
                "CustomKeyStoreId": "cks-1234567890abcdef0",
                "KeySpec": "SYMMETRIC_DEFAULT",
                "CustomerMasterKeySpec": "SYMMETRIC_DEFAULT",
                "EncryptionAlgorithms": [
                  "SYMMETRIC_DEFAULT"
                ]
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeKey`, lines 2330-2360 of the model file, verbatim): To get details about a KMS key in an external key store

```json
          {
            "title": "To get details about a KMS key in an external key store",
            "documentation": "The following example gets the metadata of a KMS key in an external key store.",
            "input": {
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"
            },
            "output": {
              "KeyMetadata": {
                "Arn": "arn:aws:kms:us-west-2:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab",
                "AWSAccountId": "123456789012",
                "CreationDate": 1646160362.664,
                "CustomerMasterKeySpec": "SYMMETRIC_DEFAULT",
                "CustomKeyStoreId": "cks-1234567890abcdef0",
                "Description": "External key store test key",
                "Enabled": true,
                "EncryptionAlgorithms": [
                  "SYMMETRIC_DEFAULT"
                ],
                "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
                "KeyManager": "CUSTOMER",
                "KeySpec": "SYMMETRIC_DEFAULT",
                "KeyState": "Enabled",
                "KeyUsage": "ENCRYPT_DECRYPT",
                "MultiRegion": false,
                "Origin": "EXTERNAL_KEY_STORE",
                "XksKeyConfiguration": {
                  "Id": "bb8562717f809024"
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeKey`, lines 2361-2408 of the model file, verbatim): To get details about a multi-Region key

```json
          {
            "title": "To get details about a multi-Region key",
            "documentation": "The following example gets metadata for a multi-Region replica key. This multi-Region key is a symmetric encryption key. DescribeKey returns information about the primary key and all of its replicas.",
            "input": {
              "KeyId": "arn:aws:kms:ap-northeast-1:111122223333:key/mrk-1234abcd12ab34cd56ef1234567890ab"
            },
            "output": {
              "KeyMetadata": {
                "MultiRegion": true,
                "AWSAccountId": "111122223333",
                "Arn": "arn:aws:kms:ap-northeast-1:111122223333:key/mrk-1234abcd12ab34cd56ef1234567890ab",
                "CreationDate": 1586329200.918,
                "Description": "",
                "Enabled": true,
                "KeyId": "mrk-1234abcd12ab34cd56ef1234567890ab",
                "KeyManager": "CUSTOMER",
                "KeyState": "Enabled",
                "KeyUsage": "ENCRYPT_DECRYPT",
                "Origin": "AWS_KMS",
                "CustomerMasterKeySpec": "SYMMETRIC_DEFAULT",
                "CurrentKeyMaterialId": "0b7fd7ddbac6eef27907413567cad8c810e2883dc8a7534067a82ee1142fc1e6",
                "EncryptionAlgorithms": [
                  "SYMMETRIC_DEFAULT"
                ],
                "MultiRegionConfiguration": {
                  "MultiRegionKeyType": "PRIMARY",
                  "PrimaryKey": {
                    "Arn": "arn:aws:kms:us-west-2:111122223333:key/mrk-1234abcd12ab34cd56ef1234567890ab",
                    "Region": "us-west-2"
                  },
                  "ReplicaKeys": [
                    {
                      "Arn": "arn:aws:kms:eu-west-1:111122223333:key/mrk-1234abcd12ab34cd56ef1234567890ab",
                      "Region": "eu-west-1"
                    },
                    {
                      "Arn": "arn:aws:kms:ap-northeast-1:111122223333:key/mrk-1234abcd12ab34cd56ef1234567890ab",
                      "Region": "ap-northeast-1"
                    },
                    {
                      "Arn": "arn:aws:kms:sa-east-1:111122223333:key/mrk-1234abcd12ab34cd56ef1234567890ab",
                      "Region": "sa-east-1"
                    }
                  ]
                }
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeKey`, lines 2409-2434 of the model file, verbatim): To get details about an HMAC KMS key

```json
          {
            "title": "To get details about an HMAC KMS key",
            "documentation": "The following example gets the metadata of an HMAC KMS key.",
            "input": {
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"
            },
            "output": {
              "KeyMetadata": {
                "AWSAccountId": "123456789012",
                "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
                "Arn": "arn:aws:kms:us-west-2:123456789012:key/1234abcd-12ab-34cd-56ef-1234567890ab",
                "CreationDate": 1566160362.664,
                "Enabled": true,
                "Description": "Development test key",
                "KeyUsage": "GENERATE_VERIFY_MAC",
                "KeyState": "Enabled",
                "Origin": "AWS_KMS",
                "KeyManager": "CUSTOMER",
                "CustomerMasterKeySpec": "HMAC_256",
                "MacAlgorithms": [
                  "HMAC_SHA_256"
                ],
                "MultiRegion": false
              }
            }
          },
```

Example from the model (`smithy.api#examples` of `DescribeKey`, lines 2435-2466 of the model file, verbatim): To get details about an RSA asymmetric KMS key

```json
          {
            "title": "To get details about an RSA asymmetric KMS key",
            "documentation": "The following example gets metadata for an asymmetric RSA KMS key used for signing and verification.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab"
            },
            "output": {
              "KeyMetadata": {
                "AWSAccountId": "111122223333",
                "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
                "Arn": "arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
                "CreationDate": 1571767572.317,
                "CustomerMasterKeySpec": "RSA_2048",
                "Enabled": false,
                "Description": "",
                "KeyState": "Disabled",
                "Origin": "AWS_KMS",
                "MultiRegion": false,
                "KeyManager": "CUSTOMER",
                "KeySpec": "RSA_2048",
                "KeyUsage": "SIGN_VERIFY",
                "SigningAlgorithms": [
                  "RSASSA_PKCS1_V1_5_SHA_256",
                  "RSASSA_PKCS1_V1_5_SHA_384",
                  "RSASSA_PKCS1_V1_5_SHA_512",
                  "RSASSA_PSS_SHA_256",
                  "RSASSA_PSS_SHA_384",
                  "RSASSA_PSS_SHA_512"
                ]
              }
            }
          }
```

### `DisableKey`

- Sets the state of a KMS key to disabled. This change temporarily prevents use of the KMS key for [cryptographic operations](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#cryptographic-operations).<br>The KMS key that you use for this operation must be in a compatible key state. For more information about how key state affects the use of a KMS key, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide .<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:DisableKey](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations: EnableKey<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.DisableKey`
- CLI: `aws kms disable-key`
- boto3: `disable_key` (client `kms`)
- IAM actions: `kms:DisableKey`

Request (`DisableKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies the KMS key to disable.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |

Response: none

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `DisableKey`, lines 2542-2548 of the model file, verbatim): To disable a KMS key

```json
          {
            "title": "To disable a KMS key",
            "documentation": "The following example disables the specified KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab"
            }
          }
```

### `DisableKeyRotation`

- Disables [automatic rotation of the key material](https://docs.aws.amazon.com/kms/latest/developerguide/rotating-keys-enable-disable.html) of the specified symmetric encryption KMS key.<br>Automatic key rotation is supported only on symmetric encryption KMS keys. You cannot enable automatic rotation of [asymmetric KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html), [HMAC KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/hmac.html), KMS keys with [imported key material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys.html), or KMS keys in a [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html). To enable or disable automatic rotation of a set of related [multi-Region keys](https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html#multi-region-rotate), set the property on the primary key.<br>You can enable (EnableKeyRotation) and disable automatic rotation of the key material in [customer managed KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-mgn-key). Key material rotation of [Amazon Web Services managed KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-key) is not configurable. KMS always rotates the key material for every year. Rotation of [Amazon Web Services owned KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-owned-key) varies.<br>Note:<br>In May 2022, KMS changed the rotation schedule for Amazon Web Services managed keys from every three years to every year. For details, see EnableKeyRotation.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:DisableKeyRotation](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- EnableKeyRotation<br>- GetKeyRotationStatus<br>- ListKeyRotations<br>- RotateKeyOnDemand<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.DisableKeyRotation`
- CLI: `aws kms disable-key-rotation`
- boto3: `disable_key_rotation` (client `kms`)
- IAM actions: `kms:DisableKeyRotation`

Request (`DisableKeyRotationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies a symmetric encryption KMS key. You cannot enable or disable automatic rotation of [asymmetric KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html#asymmetric-cmks), [HMAC KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/hmac.html), KMS keys with [imported key material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys.html), or KMS keys in a [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html).<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |

Response: none

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `DisableKeyRotation`, lines 2601-2607 of the model file, verbatim): To disable automatic rotation of key material

```json
          {
            "title": "To disable automatic rotation of key material",
            "documentation": "The following example disables automatic annual rotation of the key material for the specified KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab"
            }
          }
```

### `DisconnectCustomKeyStore`

- Disconnects the [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html) from its backing key store. This operation disconnects an CloudHSM key store from its associated CloudHSM cluster or disconnects an external key store from the external key store proxy that communicates with your external key manager.<br>This operation is part of the custom key stores feature in KMS, which combines the convenience and extensive integration of KMS with the isolation and control of a key store that you own and manage.<br>While a custom key store is disconnected, you can manage the custom key store and its KMS keys, but you cannot create or use its KMS keys. You can reconnect the custom key store at any time.<br>Note:<br>While a custom key store is disconnected, all attempts to create KMS keys in the custom key store or to use existing KMS keys in [cryptographic operations](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#cryptographic-operations) will fail. This action can prevent users from storing and accessing sensitive data.<br>When you disconnect a custom key store, its `ConnectionState` changes to `Disconnected`. To find the connection state of a custom key store, use the DescribeCustomKeyStores operation. To reconnect a custom key store, use the ConnectCustomKeyStore operation.<br>If the operation succeeds, it returns a JSON object with no properties.<br>Cross-account use: No. You cannot perform this operation on a custom key store in a different Amazon Web Services account.<br>Required permissions: [kms:DisconnectCustomKeyStore](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (IAM policy)<br>Related operations:<br>- ConnectCustomKeyStore<br>- CreateCustomKeyStore<br>- DeleteCustomKeyStore<br>- DescribeCustomKeyStores<br>- UpdateCustomKeyStore<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.DisconnectCustomKeyStore`
- CLI: `aws kms disconnect-custom-key-store`
- boto3: `disconnect_custom_key_store` (client `kms`)
- IAM actions: `kms:DisconnectCustomKeyStore`

Request (`DisconnectCustomKeyStoreRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `CustomKeyStoreId` | string | yes | length 1..64 | Enter the ID of the custom key store you want to disconnect. To find the ID of a custom key store, use the DescribeCustomKeyStores operation. |

Response (`DisconnectCustomKeyStoreResponse`):

(no members)

Errors: [`CustomKeyStoreInvalidStateException`](shapes-1.md#customkeystoreinvalidstateexception), [`CustomKeyStoreNotFoundException`](shapes-1.md#customkeystorenotfoundexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception)

Example from the model (`smithy.api#examples` of `DisconnectCustomKeyStore`, lines 2665-2672 of the model file, verbatim): To disconnect a custom key store from its CloudHSM cluster

```json
          {
            "title": "To disconnect a custom key store from its CloudHSM cluster",
            "documentation": "This example disconnects an AWS KMS custom key store from its backing key store. For an AWS CloudHSM key store, it disconnects the key store from its AWS CloudHSM cluster. For an external key store, it disconnects the key store from the external key store proxy that communicates with your external key manager. This operation doesn't return any data. To verify that the custom key store is disconnected, use the <code>DescribeCustomKeyStores</code> operation.",
            "input": {
              "CustomKeyStoreId": "cks-1234567890abcdef0"
            },
            "output": {}
          }
```

### `EnableKey`

- Sets the key state of a KMS key to enabled. This allows you to use the KMS key for [cryptographic operations](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#cryptographic-operations).<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:EnableKey](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations: DisableKey<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.EnableKey`
- CLI: `aws kms enable-key`
- boto3: `enable_key` (client `kms`)
- IAM actions: `kms:EnableKey`

Request (`EnableKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies the KMS key to enable.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |

Response: none

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `EnableKey`, lines 2763-2769 of the model file, verbatim): To enable a KMS key

```json
          {
            "title": "To enable a KMS key",
            "documentation": "The following example enables the specified KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab"
            }
          }
```

### `EnableKeyRotation`

- Enables [automatic rotation of the key material](https://docs.aws.amazon.com/kms/latest/developerguide/rotating-keys-enable-disable.html) of the specified symmetric encryption KMS key.<br>By default, when you enable automatic rotation of a [customer managed KMS key](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#customer-mgn-key), KMS rotates the key material of the KMS key one year (approximately 365 days) from the enable date and every year thereafter. You can use the optional `RotationPeriodInDays` parameter to specify a custom rotation period when you enable key rotation, or you can use `RotationPeriodInDays` to modify the rotation period of a key that you previously enabled automatic key rotation on.<br>You can monitor rotation of the key material for your KMS keys in CloudTrail and Amazon CloudWatch. To disable rotation of the key material in a customer managed KMS key, use the DisableKeyRotation operation. You can use the GetKeyRotationStatus operation to identify any in progress rotations. You can use the ListKeyRotations operation to view the details of completed rotations.<br>Automatic key rotation is supported only on symmetric encryption KMS keys. You cannot enable automatic rotation of [asymmetric KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html), [HMAC KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/hmac.html), KMS keys with [imported key material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys.html), or KMS keys in a [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html). To enable or disable automatic rotation of a set of related [multi-Region keys](https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html#multi-region-rotate), set the property on the primary key.<br>You cannot enable or disable automatic rotation of [Amazon Web Services managed KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-key). KMS always rotates the key material of Amazon Web Services managed keys every year. Rotation of [Amazon Web Services owned KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-owned-key) is managed by the Amazon Web Services service that owns the key.<br>Note:<br>In May 2022, KMS changed the rotation schedule for Amazon Web Services managed keys from every three years (approximately 1,095 days) to every year (approximately 365 days).<br>New Amazon Web Services managed keys are automatically rotated one year after they are created, and approximately every year thereafter.<br>Existing Amazon Web Services managed keys are automatically rotated one year after their most recent rotation, and every year thereafter.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:EnableKeyRotation](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- DisableKeyRotation<br>- GetKeyRotationStatus<br>- ListKeyRotations<br>- RotateKeyOnDemand<br>Note:<br>You can perform on-demand (RotateKeyOnDemand) rotation of the key material in customer managed KMS keys, regardless of whether or not automatic key rotation is enabled.<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.EnableKeyRotation`
- CLI: `aws kms enable-key-rotation`
- boto3: `enable_key_rotation` (client `kms`)
- IAM actions: `kms:EnableKeyRotation`

Request (`EnableKeyRotationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies a symmetric encryption KMS key. You cannot enable automatic rotation of [asymmetric KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html), [HMAC KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/hmac.html), KMS keys with [imported key material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys.html), or KMS keys in a [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html). To enable or disable automatic rotation of a set of related [multi-Region keys](https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html#multi-region-rotate), set the property on the primary key.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `RotationPeriodInDays` | integer | no | range 90..2560 | Use this parameter to specify a custom period of time between each rotation date. If no value is specified, the default value is 365 days.<br>The rotation period defines the number of days after you enable automatic key rotation that KMS will rotate your key material, and the number of days between each automatic rotation thereafter.<br>You can use the [`kms:RotationPeriodInDays`](https://docs.aws.amazon.com/kms/latest/developerguide/conditions-kms.html#conditions-kms-rotation-period-in-days) condition key to further constrain the values that principals can specify in the `RotationPeriodInDays` parameter. |

Response: none

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `EnableKeyRotation`, lines 2822-2829 of the model file, verbatim): To enable automatic rotation of key material

```json
          {
            "title": "To enable automatic rotation of key material",
            "documentation": "The following example enables automatic rotation with a rotation period of 365 days for the specified KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
              "RotationPeriodInDays": 365
            }
          }
```

### `Encapsulate`

- Generates a shared secret and its encapsulated (ciphertext) form using the public key of an ML-KEM KMS key pair. Module-Lattice-Based Key-Encapsulation Mechanism (ML-KEM), specified in [FIPS 203](https://csrc.nist.gov/pubs/fips/203/final) on the NIST website, is a post-quantum algorithm for establishing a shared secret between two parties.<br>For an example of how two parties establish a shared secret over an insecure channel using ML-KEM, see [ML-KEM keys in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/pqkeys.html#mlkem) in the Key Management Service Developer Guide.<br>The Encapsulate operation is not available in China Regions.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:Encapsulate](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- Decapsulate<br>- DeriveSharedSecret<br>- CreateKey<br>- GetPublicKey<br>- DescribeKey<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.Encapsulate`
- CLI: `aws kms encapsulate`
- boto3: `encapsulate` (client `kms`)
- IAM actions: `kms:Encapsulate`

Request (`EncapsulateRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies an asymmetric ML-KEM KMS key. KMS uses the public key in the specified key pair to encapsulate the shared secret. ML-KEM KMS keys have a `KeySpec` value of `ML_KEM_512`, `ML_KEM_768`, or `ML_KEM_1024` and a `KeyUsage` value of `ENCAPSULATE_DECAPSULATE`. To find the `KeySpec` and `KeyUsage` of a KMS key, use the DescribeKey operation.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. To get the alias name and alias ARN, use ListAliases. |
| `EncapsulationAlgorithm` | [EncapsulationAlgorithmSpec](shapes-1.md#encapsulationalgorithmspec) | yes |  | Specifies the key encapsulation algorithm used to generate the shared secret and its encapsulated form. The only valid value is `ML_KEM`. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |

Response (`EncapsulateResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string | length 1..2048 | The identifier of the ML-KEM KMS key used to encapsulate the shared secret. |
| `SharedSecret` | blob | length 1..4096; sensitive | The plaintext shared secret. It is a 32-byte cryptographically random value that both parties can use directly as key material or pass through a key derivation function to generate multiple keys and nonces. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded. |
| `SharedSecretCiphertextBlob` | blob | length 1..6144 | The encapsulated form of the shared secret. Pass this value to the Decapsulate operation to recover the shared secret. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded. The length of `SharedSecretCiphertextBlob` depends on the ML-KEM key spec. Before Base64 encoding, the encapsulated shared secret is 768 bytes for `ML_KEM_512`, 1088 bytes for `ML_KEM_768`, and 1568 bytes for `ML_KEM_1024`. |
| `EncapsulationAlgorithm` | [EncapsulationAlgorithmSpec](shapes-1.md#encapsulationalgorithmspec) |  | The key encapsulation algorithm used to generate the shared secret. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`InvalidKeyUsageException`](shapes-1.md#invalidkeyusageexception), [`KeyUnavailableException`](shapes-1.md#keyunavailableexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `Encrypt`

- Encrypts plaintext of up to 4,096 bytes using a KMS key. You can use a symmetric or asymmetric KMS key with a `KeyUsage` of `ENCRYPT_DECRYPT`.<br>You can use this operation to encrypt small amounts of arbitrary data, such as a personal identifier or database password, or other sensitive information. You don't need to use the `Encrypt` operation to encrypt a data key. The GenerateDataKey and GenerateDataKeyPair operations return a plaintext data key and an encrypted copy of that data key.<br>If you use a symmetric encryption KMS key, you can use an encryption context to add additional security to your encryption operation. If you specify an `EncryptionContext` when encrypting data, you must specify the same encryption context (a case-sensitive exact match) when decrypting the data. Otherwise, the request to decrypt fails with an `InvalidCiphertextException`. For more information, see [Encryption Context](https://docs.aws.amazon.com/kms/latest/developerguide/encrypt_context.html) in the Key Management Service Developer Guide.<br>If you specify an asymmetric KMS key, you must also specify the encryption algorithm. The algorithm must be compatible with the KMS key spec.<br>Important:<br>When you use an asymmetric KMS key to encrypt or reencrypt data, be sure to record the KMS key and encryption algorithm that you choose. You will be required to provide the same KMS key and encryption algorithm when you decrypt the data. If the KMS key and algorithm do not match the values used to encrypt the data, the decrypt operation fails.<br>You are not required to supply the key ID and encryption algorithm when you decrypt with symmetric encryption KMS keys because KMS stores this information in the ciphertext blob. KMS cannot store metadata in ciphertext generated with asymmetric keys. The standard format for asymmetric key ciphertext does not include configurable fields.<br>The maximum size of the data that you can encrypt varies with the type of KMS key and the encryption algorithm that you choose.<br>- Symmetric encryption KMS keys<br>- `SYMMETRIC_DEFAULT`: 4096 bytes<br>- `RSA_2048`<br>- `RSAES_OAEP_SHA_1`: 214 bytes<br>- `RSAES_OAEP_SHA_256`: 190 bytes<br>- `RSA_3072`<br>- `RSAES_OAEP_SHA_1`: 342 bytes<br>- `RSAES_OAEP_SHA_256`: 318 bytes<br>- `RSA_4096`<br>- `RSAES_OAEP_SHA_1`: 470 bytes<br>- `RSAES_OAEP_SHA_256`: 446 bytes<br>- `SM2PKE`: 1024 bytes (China Regions only)<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:Encrypt](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- Decrypt<br>- GenerateDataKey<br>- GenerateDataKeyPair<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.Encrypt`
- CLI: `aws kms encrypt`
- boto3: `encrypt` (client `kms`)
- IAM actions: `kms:Encrypt`

Request (`EncryptRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies the KMS key to use in the encryption operation. The KMS key must have a `KeyUsage` of `ENCRYPT_DECRYPT`. To find the `KeyUsage` of a KMS key, use the DescribeKey operation.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. To get the alias name and alias ARN, use ListAliases. |
| `Plaintext` | blob | yes | length 1..4096; sensitive | Data to be encrypted. |
| `EncryptionContext` | map<string, string> | no |  | Specifies the encryption context that will be used to encrypt the data. An encryption context is valid only for [cryptographic operations](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#cryptographic-operations) with a symmetric encryption KMS key. The standard asymmetric encryption algorithms and HMAC algorithms that KMS uses do not support an encryption context.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>An encryption context is a collection of non-secret key-value pairs that represent additional authenticated data. When you use an encryption context to encrypt data, you must specify the same (an exact case-sensitive match) encryption context to decrypt the data. An encryption context is supported only on operations with symmetric encryption KMS keys. On operations with symmetric encryption KMS keys, an encryption context is optional, but it is strongly recommended.<br>For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/encrypt_context.html) in the Key Management Service Developer Guide. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `EncryptionAlgorithm` | [EncryptionAlgorithmSpec](shapes-1.md#encryptionalgorithmspec) | no |  | Specifies the encryption algorithm that KMS will use to encrypt the plaintext message. The algorithm must be compatible with the KMS key that you specify.<br>This parameter is required only for asymmetric KMS keys. The default value, `SYMMETRIC_DEFAULT`, is the algorithm used for symmetric encryption KMS keys. If you are using an asymmetric KMS key, we recommend RSAES_OAEP_SHA_256.<br>The SM2PKE algorithm is only available in China Regions. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |

Response (`EncryptResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CiphertextBlob` | blob | length 1..6144 | The encrypted plaintext. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded. |
| `KeyId` | string | length 1..2048 | The Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) of the KMS key that was used to encrypt the plaintext. |
| `EncryptionAlgorithm` | [EncryptionAlgorithmSpec](shapes-1.md#encryptionalgorithmspec) |  | The encryption algorithm that was used to encrypt the plaintext. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`InvalidKeyUsageException`](shapes-1.md#invalidkeyusageexception), [`KeyUnavailableException`](shapes-1.md#keyunavailableexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `Encrypt`, lines 3034-3046 of the model file, verbatim): To encrypt data with a symmetric encryption KMS key

```json
          {
            "title": "To encrypt data with a symmetric encryption KMS key",
            "documentation": "The following example encrypts data with the specified symmetric encryption KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
              "Plaintext": "<binary data>"
            },
            "output": {
              "CiphertextBlob": "<binary data>",
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
              "EncryptionAlgorithm": "SYMMETRIC_DEFAULT"
            }
          },
```

Example from the model (`smithy.api#examples` of `Encrypt`, lines 3047-3060 of the model file, verbatim): To encrypt data with an asymmetric encryption KMS key

```json
          {
            "title": "To encrypt data with an asymmetric encryption KMS key",
            "documentation": "The following example encrypts data with the specified RSA asymmetric KMS key. When you encrypt with an asymmetric key, you must specify the encryption algorithm.",
            "input": {
              "KeyId": "0987dcba-09fe-87dc-65ba-ab0987654321",
              "Plaintext": "<binary data>",
              "EncryptionAlgorithm": "RSAES_OAEP_SHA_256"
            },
            "output": {
              "CiphertextBlob": "<binary data>",
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/0987dcba-09fe-87dc-65ba-ab0987654321",
              "EncryptionAlgorithm": "RSAES_OAEP_SHA_256"
            }
          }
```

### `GenerateDataKey`

- Returns a unique symmetric data key for use outside of KMS. This operation returns a plaintext copy of the data key and a copy that is encrypted under a symmetric encryption KMS key that you specify. The bytes in the plaintext key are random; they are not related to the caller or the KMS key. You can use the plaintext key to encrypt your data outside of KMS and store the encrypted data key with the encrypted data.<br>To generate a data key, specify the symmetric encryption KMS key that will be used to encrypt the data key. You cannot use an asymmetric KMS key to encrypt data keys. To get the type of your KMS key, use the DescribeKey operation.<br>You must also specify the length of the data key. Use either the `KeySpec` or `NumberOfBytes` parameters (but not both). For 128-bit and 256-bit data keys, use the `KeySpec` parameter.<br>To generate a 128-bit SM4 data key (China Regions only), specify a `KeySpec` value of `AES_128` or a `NumberOfBytes` value of `16`. The symmetric encryption key used in China Regions to encrypt your data key is an SM4 encryption key.<br>To get only an encrypted copy of the data key, use GenerateDataKeyWithoutPlaintext. To generate an asymmetric data key pair, use the GenerateDataKeyPair or GenerateDataKeyPairWithoutPlaintext operation. To get a cryptographically secure random byte string, use GenerateRandom.<br>You can use an optional encryption context to add additional security to the encryption operation. If you specify an `EncryptionContext`, you must specify the same encryption context (a case-sensitive exact match) when decrypting the encrypted data key. Otherwise, the request to decrypt fails with an `InvalidCiphertextException`. For more information, see [Encryption Context](https://docs.aws.amazon.com/kms/latest/developerguide/encrypt_context.html) in the Key Management Service Developer Guide.<br>`GenerateDataKey` also supports [Amazon Web Services Nitro Enclaves](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/nitro-enclave.html), which provide an isolated compute environment in Amazon EC2. To call `GenerateDataKey` for an Amazon Web Services Nitro enclave or NitroTPM, use the [Amazon Web Services Nitro Enclaves SDK](https://docs.aws.amazon.com/enclaves/latest/user/developing-applications.html#sdk) or any Amazon Web Services SDK. Use the `Recipient` parameter to provide the attestation document for the attested environment. `GenerateDataKey` returns a copy of the data key encrypted under the specified KMS key, as usual. But instead of a plaintext copy of the data key, the response includes a copy of the data key encrypted under the public key from the attestation document (`CiphertextForRecipient`). For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see [Cryptographic attestation support in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) in the Key Management Service Developer Guide.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>How to use your data key<br>We recommend that you use the following pattern to encrypt data locally in your application. You can write your own code or use a client-side encryption library, such as the [Amazon Web Services Encryption SDK](https://docs.aws.amazon.com/encryption-sdk/latest/developer-guide/), the [Amazon DynamoDB Encryption Client](https://docs.aws.amazon.com/dynamodb-encryption-client/latest/devguide/), or [Amazon S3 client-side encryption](https://docs.aws.amazon.com/AmazonS3/latest/dev/UsingClientSideEncryption.html) to do these tasks for you.<br>To encrypt data outside of KMS:<br>- Use the `GenerateDataKey` operation to get a data key.<br>- Use the plaintext data key (in the `Plaintext` field of the response) to encrypt your data outside of KMS. Then erase the plaintext data key from memory.<br>- Store the encrypted data key (in the `CiphertextBlob` field of the response) with the encrypted data.<br>To decrypt data outside of KMS:<br>- Use the Decrypt operation to decrypt the encrypted data key. The operation returns a plaintext copy of the data key.<br>- Use the plaintext data key to decrypt data outside of KMS, then erase the plaintext data key from memory.<br>Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:GenerateDataKey](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- Decrypt<br>- Encrypt<br>- GenerateDataKeyPair<br>- GenerateDataKeyPairWithoutPlaintext<br>- GenerateDataKeyWithoutPlaintext<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.GenerateDataKey`
- CLI: `aws kms generate-data-key`
- boto3: `generate_data_key` (client `kms`)
- IAM actions: `kms:GenerateDataKey`

Request (`GenerateDataKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Specifies the symmetric encryption KMS key that encrypts the data key. You cannot specify an asymmetric KMS key or a KMS key in a custom key store. To get the type and origin of your KMS key, use the DescribeKey operation.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. To get the alias name and alias ARN, use ListAliases. |
| `EncryptionContext` | map<string, string> | no |  | Specifies the encryption context that will be used when encrypting the data key.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>An encryption context is a collection of non-secret key-value pairs that represent additional authenticated data. When you use an encryption context to encrypt data, you must specify the same (an exact case-sensitive match) encryption context to decrypt the data. An encryption context is supported only on operations with symmetric encryption KMS keys. On operations with symmetric encryption KMS keys, an encryption context is optional, but it is strongly recommended.<br>For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/encrypt_context.html) in the Key Management Service Developer Guide. |
| `NumberOfBytes` | integer | no | range 1..1024 | Specifies the length of the data key in bytes. For example, use the value 64 to generate a 512-bit data key (64 bytes is 512 bits). For 128-bit (16-byte) and 256-bit (32-byte) data keys, use the `KeySpec` parameter.<br>You must specify either the `KeySpec` or the `NumberOfBytes` parameter (but not both) in every `GenerateDataKey` request. |
| `KeySpec` | [DataKeySpec](shapes-1.md#datakeyspec) | no |  | Specifies the length of the data key. Use `AES_128` to generate a 128-bit symmetric key, or `AES_256` to generate a 256-bit symmetric key.<br>You must specify either the `KeySpec` or the `NumberOfBytes` parameter (but not both) in every `GenerateDataKey` request. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `Recipient` | [RecipientInfo](shapes-1.md#recipientinfo) | no |  | A signed [attestation document](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/nitro-enclave-how.html#term-attestdoc) from an Amazon Web Services Nitro enclave or NitroTPM, and the encryption algorithm to use with the public key in the attestation document. The only valid encryption algorithm is `RSAES_OAEP_SHA_256`.<br>This parameter supports the [Amazon Web Services Nitro Enclaves SDK](https://docs.aws.amazon.com/enclaves/latest/user/developing-applications.html#sdk) or any Amazon Web Services SDK for Amazon Web Services Nitro Enclaves. It supports any Amazon Web Services SDK for Amazon Web Services NitroTPM.<br>When you use this parameter, instead of returning the plaintext data key, KMS encrypts the plaintext data key under the public key in the attestation document, and returns the resulting ciphertext in the `CiphertextForRecipient` field in the response. This ciphertext can be decrypted only with the private key in the enclave. The `CiphertextBlob` field in the response contains a copy of the data key encrypted under the KMS key specified by the `KeyId` parameter. The `Plaintext` field in the response is null or empty.<br>For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see [Cryptographic attestation support in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) in the Key Management Service Developer Guide. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |

Response (`GenerateDataKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CiphertextBlob` | blob | length 1..6144 | The encrypted copy of the data key. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded. |
| `Plaintext` | blob | length 1..4096; sensitive | The plaintext data key. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded. Use this data key to encrypt your data outside of KMS. Then, remove it from memory as soon as possible.<br>If the response includes the `CiphertextForRecipient` field, the `Plaintext` field is null or empty. |
| `KeyId` | string | length 1..2048 | The Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) of the KMS key that encrypted the data key. |
| `CiphertextForRecipient` | blob | length 1..6144 | The plaintext data key encrypted with the public key from the attestation document. This ciphertext can be decrypted only by using a private key from the attested environment.<br>This field is included in the response only when the `Recipient` parameter in the request includes a valid attestation document from an Amazon Web Services Nitro enclave or NitroTPM. For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see [Cryptographic attestation support in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) in the Key Management Service Developer Guide. |
| `KeyMaterialId` | string | length 64..64; pattern `^[a-f0-9]+$` | The identifier of the key material used to encrypt the data key. This field is omitted if the request includes the `Recipient` parameter. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`InvalidKeyUsageException`](shapes-1.md#invalidkeyusageexception), [`KeyUnavailableException`](shapes-1.md#keyunavailableexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `GenerateDataKey`, lines 3263-3276 of the model file, verbatim): To generate a data key

```json
          {
            "title": "To generate a data key",
            "documentation": "The following example generates a 256-bit symmetric data encryption key (data key) in two formats. One is the unencrypted (plainext) data key, and the other is the data key encrypted with the specified KMS key.",
            "input": {
              "KeyId": "alias/ExampleAlias",
              "KeySpec": "AES_256"
            },
            "output": {
              "CiphertextBlob": "<binary data>",
              "Plaintext": "<binary data>",
              "KeyId": "arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
              "KeyMaterialId": "0b7fd7ddbac6eef27907413567cad8c810e2883dc8a7534067a82ee1142fc1e6"
            }
          }
```

### `GenerateDataKeyPair`

- Returns a unique asymmetric data key pair for use outside of KMS. This operation returns a plaintext public key, a plaintext private key, and a copy of the private key that is encrypted under the symmetric encryption KMS key you specify. You can use the data key pair to perform asymmetric cryptography and implement digital signatures outside of KMS. The bytes in the keys are random; they are not related to the caller or to the KMS key that is used to encrypt the private key.<br>You can use the public key that `GenerateDataKeyPair` returns to encrypt data or verify a signature outside of KMS. Then, store the encrypted private key with the data. When you are ready to decrypt data or sign a message, you can use the Decrypt operation to decrypt the encrypted private key.<br>To generate a data key pair, you must specify a symmetric encryption KMS key to encrypt the private key in a data key pair. You cannot use an asymmetric KMS key or a KMS key in a custom key store. To get the type and origin of your KMS key, use the DescribeKey operation.<br>Use the `KeyPairSpec` parameter to choose an RSA, ECC, ML-KEM, or ML-DSA data key pair. In the China Regions, you can also choose an SM2 data key pair. Use ECC key pairs for either ECDSA signing or ECDH key agreement, but not both. Use RSA key pairs for either encryption or signing, but not both. Use SM2 key pairs for encryption, signing, or ECDH key agreement, but only one of these purposes. However, KMS cannot enforce any restrictions on the use of data key pairs outside of KMS.<br>If you are using the data key pair to encrypt data, or for any operation where you don't immediately need a private key, consider using the GenerateDataKeyPairWithoutPlaintext operation. `GenerateDataKeyPairWithoutPlaintext` returns a plaintext public key and an encrypted private key, but omits the plaintext private key that you need only to decrypt ciphertext or sign a message. Later, when you need to decrypt the data or sign a message, use the Decrypt operation to decrypt the encrypted private key in the data key pair.<br>`GenerateDataKeyPair` returns a unique data key pair for each request. The bytes in the keys are random; they are not related to the caller or the KMS key that is used to encrypt the private key. The public key is a DER-encoded X.509 SubjectPublicKeyInfo, as specified in [RFC 5280](https://tools.ietf.org/html/rfc5280). The private key is a DER-encoded PKCS8 PrivateKeyInfo, as specified in [RFC 5958](https://tools.ietf.org/html/rfc5958).<br>Note:<br>For ML-KEM and ML-DSA data key pairs, the DER-encoded PKCS8 PrivateKeyInfo contains the private key in seed format. The private key length is the same for all key pair specs within each family.<br>`GenerateDataKeyPair` also supports [Amazon Web Services Nitro Enclaves](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/nitro-enclave.html), which provide an isolated compute environment in Amazon EC2. To call `GenerateDataKeyPair` for an Amazon Web Services Nitro enclave or NitroTPM, use the [Amazon Web Services Nitro Enclaves SDK](https://docs.aws.amazon.com/enclaves/latest/user/developing-applications.html#sdk) or any Amazon Web Services SDK. Use the `Recipient` parameter to provide the attestation document for the attested environment. `GenerateDataKeyPair` returns the public data key and a copy of the private data key encrypted under the specified KMS key, as usual. But instead of a plaintext copy of the private data key (`PrivateKeyPlaintext`), the response includes a copy of the private data key encrypted under the public key from the attestation document (`CiphertextForRecipient`). For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see [Cryptographic attestation support in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) in the Key Management Service Developer Guide.<br>You can use an optional encryption context to add additional security to the encryption operation. If you specify an `EncryptionContext`, you must specify the same encryption context (a case-sensitive exact match) when decrypting the encrypted data key. Otherwise, the request to decrypt fails with an `InvalidCiphertextException`. For more information, see [Encryption Context](https://docs.aws.amazon.com/kms/latest/developerguide/encrypt_context.html) in the Key Management Service Developer Guide.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:GenerateDataKeyPair](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- Decrypt<br>- Encrypt<br>- GenerateDataKey<br>- GenerateDataKeyPairWithoutPlaintext<br>- GenerateDataKeyWithoutPlaintext<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.GenerateDataKeyPair`
- CLI: `aws kms generate-data-key-pair`
- boto3: `generate_data_key_pair` (client `kms`)
- IAM actions: `kms:GenerateDataKeyPair`

Request (`GenerateDataKeyPairRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionContext` | map<string, string> | no |  | Specifies the encryption context that will be used when encrypting the private key in the data key pair.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>An encryption context is a collection of non-secret key-value pairs that represent additional authenticated data. When you use an encryption context to encrypt data, you must specify the same (an exact case-sensitive match) encryption context to decrypt the data. An encryption context is supported only on operations with symmetric encryption KMS keys. On operations with symmetric encryption KMS keys, an encryption context is optional, but it is strongly recommended.<br>For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/encrypt_context.html) in the Key Management Service Developer Guide. |
| `KeyId` | string | yes | length 1..2048 | Specifies the symmetric encryption KMS key that encrypts the private key in the data key pair. You cannot specify an asymmetric KMS key or a KMS key in a custom key store. To get the type and origin of your KMS key, use the DescribeKey operation.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. To get the alias name and alias ARN, use ListAliases. |
| `KeyPairSpec` | [DataKeyPairSpec](shapes-1.md#datakeypairspec) | yes |  | Determines the type of data key pair that is generated.<br>RSA KMS keys can be used for either encryption and decryption or signing and verification. ECC KMS keys can be used for signing and verification or, for supported key specs, key agreement. SM2 KMS keys can be used for encryption and decryption, signing and verification, or key agreement. Each KMS key is limited to one of these usages, but these restrictions do not apply to data key pairs, which are used outside of KMS. The SM2 key spec is only available in the China Regions. The ML-KEM and ML-DSA key specs are not available in the China Regions. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `Recipient` | [RecipientInfo](shapes-1.md#recipientinfo) | no |  | A signed [attestation document](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/nitro-enclave-how.html#term-attestdoc) from an Amazon Web Services Nitro enclave or NitroTPM, and the encryption algorithm to use with the public key in the attestation document. The only valid encryption algorithm is `RSAES_OAEP_SHA_256`.<br>This parameter only supports attestation documents for Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM. To call GenerateDataKeyPair generate an attestation document use either [Amazon Web Services Nitro Enclaves SDK](https://docs.aws.amazon.com/enclaves/latest/user/developing-applications.html#sdk) for an Amazon Web Services Nitro Enclaves or [Amazon Web Services NitroTPM tools](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/attestation-get-doc.html) for Amazon Web Services NitroTPM. Then use the Recipient parameter from any Amazon Web Services SDK to provide the attestation document for the attested environment.<br>When you use this parameter, instead of returning a plaintext copy of the private data key, KMS encrypts the plaintext private data key under the public key in the attestation document, and returns the resulting ciphertext in the `CiphertextForRecipient` field in the response. This ciphertext can be decrypted only with the private key in the attested environment. The `CiphertextBlob` field in the response contains a copy of the private data key encrypted under the KMS key specified by the `KeyId` parameter. The `PrivateKeyPlaintext` field in the response is null or empty.<br>For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see [Cryptographic attestation support in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) in the Key Management Service Developer Guide. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |

Response (`GenerateDataKeyPairResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PrivateKeyCiphertextBlob` | blob | length 1..6144 | The encrypted copy of the private key. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded. |
| `PrivateKeyPlaintext` | blob | length 1..4096; sensitive | The plaintext copy of the private key. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded.<br>If the response includes the `CiphertextForRecipient` field, the `PrivateKeyPlaintext` field is null or empty. |
| `PublicKey` | blob | length 1..8192 | The public key (in plaintext). When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded. |
| `KeyId` | string | length 1..2048 | The Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) of the KMS key that encrypted the private key. |
| `KeyPairSpec` | [DataKeyPairSpec](shapes-1.md#datakeypairspec) |  | The type of data key pair that was generated. |
| `CiphertextForRecipient` | blob | length 1..6144 | The plaintext private data key encrypted with the public key from the attestation document. This ciphertext can be decrypted only by using a private key from the attested environment.<br>This field is included in the response only when the `Recipient` parameter in the request includes a valid attestation document from an Amazon Web Services Nitro enclave or NitroTPM. For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see [Cryptographic attestation support in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) in the Key Management Service Developer Guide. |
| `KeyMaterialId` | string | length 64..64; pattern `^[a-f0-9]+$` | The identifier of the key material used to encrypt the private key. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`InvalidKeyUsageException`](shapes-1.md#invalidkeyusageexception), [`KeyUnavailableException`](shapes-1.md#keyunavailableexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `GenerateDataKeyPair`, lines 3323-3338 of the model file, verbatim): To generate an RSA key pair for encryption and decryption

```json
          {
            "title": "To generate an RSA key pair for encryption and decryption",
            "documentation": "This example generates an RSA data key pair for encryption and decryption. The operation returns a plaintext public key and private key, and a copy of the private key that is encrypted under a symmetric encryption KMS key that you specify.",
            "input": {
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
              "KeyPairSpec": "RSA_3072"
            },
            "output": {
              "PrivateKeyCiphertextBlob": "<binary data>",
              "PrivateKeyPlaintext": "<binary data>",
              "PublicKey": "<binary data>",
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
              "KeyMaterialId": "0b7fd7ddbac6eef27907413567cad8c810e2883dc8a7534067a82ee1142fc1e6",
              "KeyPairSpec": "RSA_3072"
            }
          }
```

### `GenerateDataKeyPairWithoutPlaintext`

- Returns a unique asymmetric data key pair for use outside of KMS. This operation returns a plaintext public key and a copy of the private key that is encrypted under the symmetric encryption KMS key you specify. Unlike GenerateDataKeyPair, this operation does not return a plaintext private key. The bytes in the keys are random; they are not related to the caller or to the KMS key that is used to encrypt the private key.<br>You can use the public key that `GenerateDataKeyPairWithoutPlaintext` returns to encrypt data or verify a signature outside of KMS. Then, store the encrypted private key with the data. When you are ready to decrypt data or sign a message, you can use the Decrypt operation to decrypt the encrypted private key.<br>To generate a data key pair, you must specify a symmetric encryption KMS key to encrypt the private key in a data key pair. You cannot use an asymmetric KMS key or a KMS key in a custom key store. To get the type and origin of your KMS key, use the DescribeKey operation.<br>Use the `KeyPairSpec` parameter to choose an RSA, ECC, ML-KEM, or ML-DSA data key pair. In the China Regions, you can also choose an SM2 data key pair. Use ECC key pairs for either ECDSA signing or ECDH key agreement, but not both. Use RSA key pairs for either encryption or signing, but not both. Use SM2 key pairs for encryption, signing, or ECDH key agreement, but only one of these purposes. However, KMS cannot enforce any restrictions on the use of data key pairs outside of KMS.<br>`GenerateDataKeyPairWithoutPlaintext` returns a unique data key pair for each request. The bytes in the key are not related to the caller or KMS key that is used to encrypt the private key. The public key is a DER-encoded X.509 SubjectPublicKeyInfo, as specified in [RFC 5280](https://tools.ietf.org/html/rfc5280).<br>Note:<br>For ML-KEM and ML-DSA data key pairs, the DER-encoded PKCS8 PrivateKeyInfo contains the private key in seed format. The private key length is the same for all key pair specs within each family.<br>You can use an optional encryption context to add additional security to the encryption operation. If you specify an `EncryptionContext`, you must specify the same encryption context (a case-sensitive exact match) when decrypting the encrypted data key. Otherwise, the request to decrypt fails with an `InvalidCiphertextException`. For more information, see [Encryption Context](https://docs.aws.amazon.com/kms/latest/developerguide/encrypt_context.html) in the Key Management Service Developer Guide.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:GenerateDataKeyPairWithoutPlaintext](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- Decrypt<br>- Encrypt<br>- GenerateDataKey<br>- GenerateDataKeyPair<br>- GenerateDataKeyWithoutPlaintext<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.GenerateDataKeyPairWithoutPlaintext`
- CLI: `aws kms generate-data-key-pair-without-plaintext`
- boto3: `generate_data_key_pair_without_plaintext` (client `kms`)
- IAM actions: `kms:GenerateDataKeyPairWithoutPlaintext`

Request (`GenerateDataKeyPairWithoutPlaintextRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `EncryptionContext` | map<string, string> | no |  | Specifies the encryption context that will be used when encrypting the private key in the data key pair.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>An encryption context is a collection of non-secret key-value pairs that represent additional authenticated data. When you use an encryption context to encrypt data, you must specify the same (an exact case-sensitive match) encryption context to decrypt the data. An encryption context is supported only on operations with symmetric encryption KMS keys. On operations with symmetric encryption KMS keys, an encryption context is optional, but it is strongly recommended.<br>For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/encrypt_context.html) in the Key Management Service Developer Guide. |
| `KeyId` | string | yes | length 1..2048 | Specifies the symmetric encryption KMS key that encrypts the private key in the data key pair. You cannot specify an asymmetric KMS key or a KMS key in a custom key store. To get the type and origin of your KMS key, use the DescribeKey operation.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. To get the alias name and alias ARN, use ListAliases. |
| `KeyPairSpec` | [DataKeyPairSpec](shapes-1.md#datakeypairspec) | yes |  | Determines the type of data key pair that is generated.<br>RSA KMS keys can be used for either encryption and decryption or signing and verification. ECC KMS keys can be used for signing and verification or, for supported key specs, key agreement. SM2 KMS keys can be used for encryption and decryption, signing and verification, or key agreement. Each KMS key is limited to one of these usages, but these restrictions do not apply to data key pairs, which are used outside of KMS. The SM2 key spec is only available in the China Regions. The ML-KEM and ML-DSA key specs are not available in the China Regions. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |

Response (`GenerateDataKeyPairWithoutPlaintextResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `PrivateKeyCiphertextBlob` | blob | length 1..6144 | The encrypted copy of the private key. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded. |
| `PublicKey` | blob | length 1..8192 | The public key (in plaintext). When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded. |
| `KeyId` | string | length 1..2048 | The Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) of the KMS key that encrypted the private key. |
| `KeyPairSpec` | [DataKeyPairSpec](shapes-1.md#datakeypairspec) |  | The type of data key pair that was generated. |
| `KeyMaterialId` | string | length 64..64; pattern `^[a-f0-9]+$` | The identifier of the key material used to encrypt the private key. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`InvalidKeyUsageException`](shapes-1.md#invalidkeyusageexception), [`KeyUnavailableException`](shapes-1.md#keyunavailableexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `GenerateDataKeyPairWithoutPlaintext`, lines 3481-3495 of the model file, verbatim): To generate an asymmetric data key pair without a plaintext key

```json
          {
            "title": "To generate an asymmetric data key pair without a plaintext key",
            "documentation": "This example returns an asymmetric elliptic curve (ECC) data key pair. The private key is encrypted under the symmetric encryption KMS key that you specify. This operation doesn't return a plaintext (unencrypted) private key.",
            "input": {
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
              "KeyPairSpec": "ECC_NIST_P521"
            },
            "output": {
              "PrivateKeyCiphertextBlob": "<binary data>",
              "PublicKey": "<binary data>",
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
              "KeyMaterialId": "0b7fd7ddbac6eef27907413567cad8c810e2883dc8a7534067a82ee1142fc1e6",
              "KeyPairSpec": "ECC_NIST_P521"
            }
          }
```

### `GenerateDataKeyWithoutPlaintext`

- Returns a unique symmetric data key for use outside of KMS. This operation returns a data key that is encrypted under a symmetric encryption KMS key that you specify. The bytes in the key are random; they are not related to the caller or to the KMS key.<br>`GenerateDataKeyWithoutPlaintext` is identical to the GenerateDataKey operation except that it does not return a plaintext copy of the data key.<br>This operation is useful for systems that need to encrypt data at some point, but not immediately. When you need to encrypt the data, you call the Decrypt operation on the encrypted copy of the key.<br>It's also useful in distributed systems with different levels of trust. For example, you might store encrypted data in containers. One component of your system creates new containers and stores an encrypted data key with each container. Then, a different component puts the data into the containers. That component first decrypts the data key, uses the plaintext data key to encrypt data, puts the encrypted data into the container, and then destroys the plaintext data key. In this system, the component that creates the containers never sees the plaintext data key.<br>To request an asymmetric data key pair, use the GenerateDataKeyPair or GenerateDataKeyPairWithoutPlaintext operations.<br>To generate a data key, you must specify the symmetric encryption KMS key that is used to encrypt the data key. You cannot use an asymmetric KMS key or a key in a custom key store to generate a data key. To get the type of your KMS key, use the DescribeKey operation.<br>You must also specify the length of the data key. Use either the `KeySpec` or `NumberOfBytes` parameters (but not both). For 128-bit and 256-bit data keys, use the `KeySpec` parameter.<br>To generate an SM4 data key (China Regions only), specify a `KeySpec` value of `AES_128` or `NumberOfBytes` value of `16`. The symmetric encryption key used in China Regions to encrypt your data key is an SM4 encryption key.<br>If the operation succeeds, you will find the encrypted copy of the data key in the `CiphertextBlob` field.<br>You can use an optional encryption context to add additional security to the encryption operation. If you specify an `EncryptionContext`, you must specify the same encryption context (a case-sensitive exact match) when decrypting the encrypted data key. Otherwise, the request to decrypt fails with an `InvalidCiphertextException`. For more information, see [Encryption Context](https://docs.aws.amazon.com/kms/latest/developerguide/encrypt_context.html) in the Key Management Service Developer Guide.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:GenerateDataKeyWithoutPlaintext](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- Decrypt<br>- Encrypt<br>- GenerateDataKey<br>- GenerateDataKeyPair<br>- GenerateDataKeyPairWithoutPlaintext<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.GenerateDataKeyWithoutPlaintext`
- CLI: `aws kms generate-data-key-without-plaintext`
- boto3: `generate_data_key_without_plaintext` (client `kms`)
- IAM actions: `kms:GenerateDataKeyWithoutPlaintext`

Request (`GenerateDataKeyWithoutPlaintextRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Specifies the symmetric encryption KMS key that encrypts the data key. You cannot specify an asymmetric KMS key or a KMS key in a custom key store. To get the type and origin of your KMS key, use the DescribeKey operation.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. To get the alias name and alias ARN, use ListAliases. |
| `EncryptionContext` | map<string, string> | no |  | Specifies the encryption context that will be used when encrypting the data key.<br>Important:<br>Do not include confidential or sensitive information in this field. This field may be displayed in plaintext in CloudTrail logs and other output.<br>An encryption context is a collection of non-secret key-value pairs that represent additional authenticated data. When you use an encryption context to encrypt data, you must specify the same (an exact case-sensitive match) encryption context to decrypt the data. An encryption context is supported only on operations with symmetric encryption KMS keys. On operations with symmetric encryption KMS keys, an encryption context is optional, but it is strongly recommended.<br>For more information, see [Encryption context](https://docs.aws.amazon.com/kms/latest/developerguide/encrypt_context.html) in the Key Management Service Developer Guide. |
| `KeySpec` | [DataKeySpec](shapes-1.md#datakeyspec) | no |  | The length of the data key. Use `AES_128` to generate a 128-bit symmetric key, or `AES_256` to generate a 256-bit symmetric key. |
| `NumberOfBytes` | integer | no | range 1..1024 | The length of the data key in bytes. For example, use the value 64 to generate a 512-bit data key (64 bytes is 512 bits). For common key lengths (128-bit and 256-bit symmetric keys), we recommend that you use the `KeySpec` field instead of this one. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |

Response (`GenerateDataKeyWithoutPlaintextResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `CiphertextBlob` | blob | length 1..6144 | The encrypted data key. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded. |
| `KeyId` | string | length 1..2048 | The Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) of the KMS key that encrypted the data key. |
| `KeyMaterialId` | string | length 64..64; pattern `^[a-f0-9]+$` | The identifier of the key material used to encrypt the data key. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`InvalidKeyUsageException`](shapes-1.md#invalidkeyusageexception), [`KeyUnavailableException`](shapes-1.md#keyunavailableexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `GenerateDataKeyWithoutPlaintext`, lines 3706-3718 of the model file, verbatim): To generate an encrypted data key

```json
          {
            "title": "To generate an encrypted data key",
            "documentation": "The following example generates an encrypted copy of a 256-bit symmetric data encryption key (data key). The data key is encrypted with the specified KMS key.",
            "input": {
              "KeyId": "alias/ExampleAlias",
              "KeySpec": "AES_256"
            },
            "output": {
              "CiphertextBlob": "<binary data>",
              "KeyId": "arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab",
              "KeyMaterialId": "0b7fd7ddbac6eef27907413567cad8c810e2883dc8a7534067a82ee1142fc1e6"
            }
          }
```

### `GenerateMac`

- Generates a hash-based message authentication code (HMAC) for a message using an HMAC KMS key and a MAC algorithm that the key supports. HMAC KMS keys and the HMAC algorithms that KMS uses conform to industry standards defined in [RFC 2104](https://datatracker.ietf.org/doc/html/rfc2104).<br>You can use value that GenerateMac returns in the VerifyMac operation to demonstrate that the original message has not changed. Also, because a secret key is used to create the hash, you can verify that the party that generated the hash has the required secret key. You can also use the raw result to implement HMAC-based algorithms such as key derivation functions. This operation is part of KMS support for HMAC KMS keys. For details, see [HMAC keys in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/hmac.html) in the Key Management Service Developer Guide .<br>Note:<br>Best practices recommend that you limit the time during which any signing mechanism, including an HMAC, is effective. This deters an attack where the actor uses a signed message to establish validity repeatedly or long after the message is superseded. HMAC tags do not include a timestamp, but you can include a timestamp in the token or message to help you detect when its time to refresh the HMAC.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:GenerateMac](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations: VerifyMac<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.GenerateMac`
- CLI: `aws kms generate-mac`
- boto3: `generate_mac` (client `kms`)
- IAM actions: `kms:GenerateMac`

Request (`GenerateMacRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `Message` | blob | yes | length 1..4096; sensitive | The message to be hashed. Specify a message of up to 4,096 bytes.<br>`GenerateMac` and VerifyMac do not provide special handling for message digests. If you generate an HMAC for a hash digest of a message, you must verify the HMAC of the same hash digest. |
| `KeyId` | string | yes | length 1..2048 | The HMAC KMS key to use in the operation. The MAC algorithm computes the HMAC for the message and the key as described in [RFC 2104](https://datatracker.ietf.org/doc/html/rfc2104).<br>To identify an HMAC KMS key, use the DescribeKey operation and see the `KeySpec` field in the response. |
| `MacAlgorithm` | [MacAlgorithmSpec](shapes-1.md#macalgorithmspec) | yes |  | The MAC algorithm used in the operation.<br>The algorithm must be compatible with the HMAC KMS key that you specify. To find the MAC algorithms that your HMAC KMS key supports, use the DescribeKey operation and see the `MacAlgorithms` field in the `DescribeKey` response. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |
| `DryRun` | boolean | no |  | Checks if your request will succeed. `DryRun` is an optional parameter.<br>To learn more about how to use this parameter, see [Testing your permissions](https://docs.aws.amazon.com/kms/latest/developerguide/testing-permissions.html) in the Key Management Service Developer Guide. |

Response (`GenerateMacResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Mac` | blob | length 1..6144 | The hash-based message authentication code (HMAC) that was generated for the specified message, HMAC KMS key, and MAC algorithm.<br>This is the standard, raw HMAC defined in [RFC 2104](https://datatracker.ietf.org/doc/html/rfc2104). |
| `MacAlgorithm` | [MacAlgorithmSpec](shapes-1.md#macalgorithmspec) |  | The MAC algorithm that was used to generate the HMAC. |
| `KeyId` | string | length 1..2048 | The HMAC KMS key used in the operation. |

Errors: [`DisabledException`](shapes-1.md#disabledexception), [`DryRunOperationException`](shapes-1.md#dryrunoperationexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`InvalidKeyUsageException`](shapes-1.md#invalidkeyusageexception), [`KeyUnavailableException`](shapes-1.md#keyunavailableexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `GenerateMac`, lines 3830-3843 of the model file, verbatim): To generate an HMAC for a message

```json
          {
            "title": "To generate an HMAC for a message",
            "documentation": "This example generates an HMAC for a message, an HMAC KMS key, and a MAC algorithm. The algorithm must be supported by the specified HMAC KMS key.",
            "input": {
              "Message": "Hello World",
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
              "MacAlgorithm": "HMAC_SHA_384"
            },
            "output": {
              "Mac": "<HMAC_TAG>",
              "MacAlgorithm": "HMAC_SHA_384",
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab"
            }
          }
```

### `GenerateRandom`

- Returns a random byte string that is cryptographically secure.<br>You must use the `NumberOfBytes` parameter to specify the length of the random byte string. There is no default value for string length.<br>By default, the random byte string is generated in KMS. To generate the byte string in the CloudHSM cluster associated with an CloudHSM key store, use the `CustomKeyStoreId` parameter.<br>`GenerateRandom` also supports [Amazon Web Services Nitro Enclaves](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/nitro-enclave.html), which provide an isolated compute environment in Amazon EC2. To call `GenerateRandom` for a Nitro enclave or NitroTPM, use the [Amazon Web Services Nitro Enclaves SDK](https://docs.aws.amazon.com/enclaves/latest/user/developing-applications.html#sdk) or any Amazon Web Services SDK. Use the `Recipient` parameter to provide the attestation document for the attested environment. Instead of plaintext bytes, the response includes the plaintext bytes encrypted under the public key from the attestation document (`CiphertextForRecipient`). For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see [Cryptographic attestation support in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) in the Key Management Service Developer Guide.<br>For more information about entropy and random number generation, see [Entropy and random number generation](https://docs.aws.amazon.com/kms/latest/developerguide/kms-cryptography.html#entropy-and-random-numbers) in the Key Management Service Developer Guide.<br>Cross-account use: Not applicable. `GenerateRandom` does not use any account-specific resources, such as KMS keys.<br>Required permissions: [kms:GenerateRandom](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (IAM policy)<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.GenerateRandom`
- CLI: `aws kms generate-random`
- boto3: `generate_random` (client `kms`)
- IAM actions: `kms:GenerateRandom`

Request (`GenerateRandomRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `NumberOfBytes` | integer | no | range 1..1024 | The length of the random byte string. This parameter is required. |
| `CustomKeyStoreId` | string | no | length 1..64 | Generates the random byte string in the CloudHSM cluster that is associated with the specified CloudHSM key store. To find the ID of a custom key store, use the DescribeCustomKeyStores operation.<br>External key store IDs are not valid for this parameter. If you specify the ID of an external key store, `GenerateRandom` throws an `UnsupportedOperationException`. |
| `Recipient` | [RecipientInfo](shapes-1.md#recipientinfo) | no |  | A signed [attestation document](https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/nitro-enclave-how.html#term-attestdoc) from an Amazon Web Services Nitro enclave or NitroTPM, and the encryption algorithm to use with the public key in the attestation document. The only valid encryption algorithm is `RSAES_OAEP_SHA_256`.<br>This parameter supports the [Amazon Web Services Nitro Enclaves SDK](https://docs.aws.amazon.com/enclaves/latest/user/developing-applications.html#sdk) or any Amazon Web Services SDK for Amazon Web Services Nitro Enclaves. It supports any Amazon Web Services SDK for Amazon Web Services NitroTPM.<br>When you use this parameter, instead of returning plaintext bytes, KMS encrypts the plaintext bytes under the public key in the attestation document, and returns the resulting ciphertext in the `CiphertextForRecipient` field in the response. This ciphertext can be decrypted only with the private key in the attested environment. The `Plaintext` field in the response is null or empty.<br>For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see [Cryptographic attestation support in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) in the Key Management Service Developer Guide. |

Response (`GenerateRandomResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Plaintext` | blob | length 1..4096; sensitive | The random byte string. When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded.<br>If the response includes the `CiphertextForRecipient` field, the `Plaintext` field is null or empty. |
| `CiphertextForRecipient` | blob | length 1..6144 | The plaintext random bytes encrypted with the public key from the attestation document. This ciphertext can be decrypted only by using a private key from the attested environment.<br>This field is included in the response only when the `Recipient` parameter in the request includes a valid attestation document from an Amazon Web Services Nitro enclave or NitroTPM. For information about the interaction between KMS and Amazon Web Services Nitro Enclaves or Amazon Web Services NitroTPM, see [Cryptographic attestation support in KMS](https://docs.aws.amazon.com/kms/latest/developerguide/cryptographic-attestation.html) in the Key Management Service Developer Guide. |

Errors: [`CustomKeyStoreInvalidStateException`](shapes-1.md#customkeystoreinvalidstateexception), [`CustomKeyStoreNotFoundException`](shapes-1.md#customkeystorenotfoundexception), [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `GenerateRandom`, lines 3942-3951 of the model file, verbatim): To generate random data

```json
          {
            "title": "To generate random data",
            "documentation": "The following example generates 32 bytes of random data.",
            "input": {
              "NumberOfBytes": 32
            },
            "output": {
              "Plaintext": "<binary data>"
            }
          }
```

### `GetKeyLastUsage`

- Returns usage information about the last successful cryptographic operation performed with a specified KMS key, including the operation type, timestamp, and associated CloudTrail event ID.<br>The `TrackingStartDate` in the `GetKeyLastUsage` response indicates the date from which KMS began recording cryptographic activity for a given key. Use this value together with `KeyCreationDate` to understand the key's usage history:<br>- If the `KeyLastUsage` response element is present, the key has been used for a successful cryptographic operation since the `TrackingStartDate`. The response includes the operation type, timestamp, and associated CloudTrail event ID.<br>- If the `KeyLastUsage` response element is empty and `KeyCreationDate` is on or after `TrackingStartDate`, the key has not been used for a successful cryptographic operation since it was created.<br>- If the `KeyLastUsage` response element is empty and `KeyCreationDate` is before `TrackingStartDate`, there is no record of the key being used for a successful cryptographic operation since the `TrackingStartDate`. However, the key may have been used before tracking began. To determine whether the key was used before the `TrackingStartDate`, examine your past CloudTrail logs.<br>For multi-Region KMS keys, primary and replica keys track last usage independently. Each key in a multi-Region key set maintains its own usage information.<br>The `ReEncrypt` operation uses two keys: a source key for decryption and a destination key for encryption. Usage information is recorded for both keys independently, each with the CloudTrail event ID from the respective key owner's account.<br>Note:<br>Do not use `GetKeyLastUsage` as the sole indicator when scheduling a key for deletion. Instead, first [disable the key](https://docs.aws.amazon.com/kms/latest/developerguide/enabling-keys.html) and monitor CloudTrail for `DisabledException` entries, as there could be infrequent workflows that are dependent on the key. By looking for this exception, you can identify potential dependencies and workload failures before they occur. CloudTrail remains the authoritative source for all API calls made to your key.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:GetKeyLastUsage](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- DescribeKey<br>- DisableKey<br>- ScheduleKeyDeletion<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.GetKeyLastUsage`
- CLI: `aws kms get-key-last-usage`
- boto3: `get_key_last_usage` (client `kms`)
- IAM actions: `kms:GetKeyLastUsage`

Request (`GetKeyLastUsageRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies the KMS key to get usage information for. To specify a KMS key, use its key ID or key ARN. Alias names are not supported.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |

Response (`GetKeyLastUsageResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string | length 1..2048 | The globally unique identifier for the KMS key. |
| `KeyLastUsage` | [KeyLastUsageData](shapes-1.md#keylastusagedata) |  | Contains usage information about the last time the KMS key was used for a successful cryptographic operation. If the key has not been used since tracking began, this response element is an empty object. |
| `TrackingStartDate` | timestamp |  | The date from which KMS began recording cryptographic activity for this key, or the date the KMS key was created, whichever is later. |
| `KeyCreationDate` | timestamp |  | The date and time when the KMS key was created. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `GetKeyLastUsage`, lines 4026-4043 of the model file, verbatim): To retrieve the last usage for a KMS key

```json
          {
            "title": "To retrieve the last usage for a KMS key",
            "documentation": "The following example retrieves usage information about the last successful cryptographic operation performed with the specified KMS key, including the operation type, timestamp, and associated AWS CloudTrail event ID.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab"
            },
            "output": {
              "KeyCreationDate": 1773253425.56,
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
              "TrackingStartDate": 1773253425.56,
              "KeyLastUsage": {
                "Timestamp": 1773253497.0,
                "Operation": "Encrypt",
                "KmsRequestId": "040cce3e-9ef3-4651-b8cf-e47c9bafdc9b",
                "CloudTrailEventId": "2cfd5892-ea8c-4342-ad49-4b9594b06a8b"
              }
            }
          }
```

### `GetKeyPolicy`

- Gets a key policy attached to the specified KMS key.<br>A KMS key can have two key policies. You manage the `default` key policy. Resource Access Manager (RAM) manages the `AWS_RAM` key policy for KMS keys that you share through RAM. You can use `GetKeyPolicy` to view the `AWS_RAM` key policy, but you can't change it with PutKeyPolicy. To get the `AWS_RAM` key policy, set the `PolicyName` parameter to `AWS_RAM`. If the KMS key doesn't have an `AWS_RAM` key policy, `GetKeyPolicy` returns a `NotFoundException`. For information about sharing KMS keys, see [Sharing KMS keys with RAM](https://docs.aws.amazon.com/kms/latest/developerguide/key-sharing-ram.html) in the Key Management Service Developer Guide. For information about RAM managed permissions, see [Managing permissions in RAM](https://docs.aws.amazon.com/ram/latest/userguide/security-ram-permissions.html) in the RAM User Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:GetKeyPolicy](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>You can use the [kms:PolicyName](https://docs.aws.amazon.com/kms/latest/developerguide/conditions-kms.html#conditions-kms-policy-name) condition key to control access to this operation based on the value of the `PolicyName` parameter in the request. If the request doesn't include `PolicyName`, the value of `kms:PolicyName` is `default`.<br>Related operations: [PutKeyPolicy](https://docs.aws.amazon.com/kms/latest/APIReference/API_PutKeyPolicy.html)<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.GetKeyPolicy`
- CLI: `aws kms get-key-policy`
- boto3: `get_key_policy` (client `kms`)
- IAM actions: `kms:GetKeyPolicy`

Request (`GetKeyPolicyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies the KMS key whose key policy you want to get.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `PolicyName` | string | no | length 1..128; pattern `^[\w]+$` | Specifies the name of the key policy. If no policy name is specified, the default value is `default`. Valid values are `default` and `AWS_RAM`. Use `AWS_RAM` to get the key policy that RAM manages for a KMS key that you share through RAM. If the KMS key doesn't have an `AWS_RAM` key policy, the request fails with a `NotFoundException`. To get the names of key policies, use ListKeyPolicies. |

Response (`GetKeyPolicyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `Policy` | string | length 1..131072; pattern `^[\u0009\u000A\u000D\u0020-\u00FF]+$` | A key policy document in JSON format. |
| `PolicyName` | string | length 1..128; pattern `^[\w]+$` | The name of the key policy. Valid values are:<br>default<br>The key policy that you manage.<br>AWS_RAM<br>The key policy that RAM manages for KMS keys that you share through RAM. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception)

Example from the model (`smithy.api#examples` of `GetKeyPolicy`, lines 4122-4132 of the model file, verbatim): To retrieve a key policy

```json
          {
            "title": "To retrieve a key policy",
            "documentation": "The following example retrieves the key policy for the specified KMS key.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
              "PolicyName": "default"
            },
            "output": {
              "Policy": "{\n  \"Version\" : \"2012-10-17\",\n  \"Id\" : \"key-default-1\",\n  \"Statement\" : [ {\n    \"Sid\" : \"Enable IAM User Permissions\",\n    \"Effect\" : \"Allow\",\n    \"Principal\" : {\n      \"AWS\" : \"arn:aws:iam::111122223333:root\"\n    },\n    \"Action\" : \"kms:*\",\n    \"Resource\" : \"*\"\n  } ]\n}"
            }
          },
```

Example from the model (`smithy.api#examples` of `GetKeyPolicy`, lines 4133-4144 of the model file, verbatim): To retrieve the AWS_RAM key policy

```json
          {
            "title": "To retrieve the AWS_RAM key policy",
            "documentation": "The following example retrieves the AWS_RAM key policy for a KMS key that is shared with account 444455556666 through a resource share that uses a customer managed AWS RAM permission. AWS Resource Access Manager (AWS RAM) creates and manages the AWS_RAM key policy for KMS keys that you share through AWS RAM.",
            "input": {
              "KeyId": "1234abcd-12ab-34cd-56ef-1234567890ab",
              "PolicyName": "AWS_RAM"
            },
            "output": {
              "Policy": "{\n  \"Version\" : \"2012-10-17\",\n  \"Id\" : \"a1b2c3d4-5678-90ab-cdef-EXAMPLE11111\",\n  \"Statement\" : [ {\n    \"Sid\" : \"ExampleKmsKeyPermission-external-principals\",\n    \"Effect\" : \"Allow\",\n    \"Principal\" : {\n      \"AWS\" : \"arn:aws:iam::444455556666:root\"\n    },\n    \"Action\" : [ \"kms:DescribeKey\", \"kms:Encrypt\", \"kms:Decrypt\" ],\n    \"Resource\" : \"arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab\"\n  } ]\n}",
              "PolicyName": "AWS_RAM"
            }
          }
```

### `GetKeyRotationStatus`

- Provides detailed information about the rotation status for a KMS key, including whether [automatic rotation of the key material](https://docs.aws.amazon.com/kms/latest/developerguide/rotating-keys-enable-disable.html) is enabled for the specified KMS key, the [rotation period](https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html#rotation-period), and the next scheduled rotation date.<br>Automatic key rotation is supported only on symmetric encryption KMS keys. You cannot enable automatic rotation of [asymmetric KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html), [HMAC KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/hmac.html), KMS keys with [imported key material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys.html), or KMS keys in a [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html). To enable or disable automatic rotation of a set of related [multi-Region keys](https://docs.aws.amazon.com/kms/latest/developerguide/rotate-keys.html#multi-region-rotate), set the property on the primary key.<br>You can enable (EnableKeyRotation) and disable automatic rotation (DisableKeyRotation) of the key material in customer managed KMS keys. Key material rotation of [Amazon Web Services managed KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#aws-managed-key) is not configurable. KMS always rotates the key material in Amazon Web Services managed KMS keys every year. The key rotation status for Amazon Web Services managed KMS keys is always `true`.<br>You can perform on-demand (RotateKeyOnDemand) rotation of the key material in customer managed KMS keys, regardless of whether or not automatic key rotation is enabled. You can use GetKeyRotationStatus to identify the date and time that an in progress on-demand rotation was initiated. You can use ListKeyRotations to view the details of completed rotations.<br>Note:<br>In May 2022, KMS changed the rotation schedule for Amazon Web Services managed keys from every three years to every year. For details, see EnableKeyRotation.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>- Disabled: The key rotation status does not change when you disable a KMS key. However, while the KMS key is disabled, KMS does not rotate the key material. When you re-enable the KMS key, rotation resumes. If the key material in the re-enabled KMS key hasn't been rotated in one year, KMS rotates it immediately, and every year thereafter. If it's been less than a year since the key material in the re-enabled KMS key was rotated, the KMS key resumes its prior rotation schedule.<br>- Pending deletion: While a KMS key is pending deletion, its key rotation status is `false` and KMS does not rotate the key material. If you cancel the deletion, the original key rotation status returns to `true`.<br>Cross-account use: Yes. To perform this operation on a KMS key in a different Amazon Web Services account, specify the key ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:GetKeyRotationStatus](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- DisableKeyRotation<br>- EnableKeyRotation<br>- ListKeyRotations<br>- RotateKeyOnDemand<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.GetKeyRotationStatus`
- CLI: `aws kms get-key-rotation-status`
- boto3: `get_key_rotation_status` (client `kms`)
- IAM actions: `kms:GetKeyRotationStatus`

Request (`GetKeyRotationStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Gets the rotation status for the specified KMS key.<br>Specify the key ID or key ARN of the KMS key. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |

Response (`GetKeyRotationStatusResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyRotationEnabled` | boolean | model default `false` | A Boolean value that specifies whether key rotation is enabled. |
| `KeyId` | string | length 1..2048 | Identifies the specified symmetric encryption KMS key. |
| `RotationPeriodInDays` | integer | range 90..2560 | The number of days between each automatic rotation. The default value is 365 days. |
| `NextRotationDate` | timestamp |  | The next date that KMS will automatically rotate the key material. |
| `OnDemandRotationStartDate` | timestamp |  | Identifies the date and time that an in progress on-demand rotation was initiated.<br>KMS uses a background process to perform rotations. As a result, there might be a slight delay between initiating on-demand key rotation and the rotation's completion. Once the on-demand rotation is complete, KMS removes this field from the response. You can use ListKeyRotations to view the details of the completed on-demand rotation. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetParametersForImport`

- Returns the public key and an import token you need to import or reimport key material for a KMS key.<br>By default, KMS keys are created with key material that KMS generates. This operation supports [Importing key material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys.html), an advanced feature that lets you generate and import the cryptographic key material for a KMS key.<br>Before calling `GetParametersForImport`, use the CreateKey operation with an `Origin` value of `EXTERNAL` to create a KMS key with no key material. You can import key material for a symmetric encryption KMS key, HMAC KMS key, asymmetric encryption KMS key, or asymmetric signing KMS key. You can also import key material into a [multi-Region key](https://docs.aws.amazon.com/kms/latest/developerguide/multi-region-keys-overview.html) of any supported type. However, you can't import key material into a KMS key in a [custom key store](https://docs.aws.amazon.com/kms/latest/developerguide/key-store-overview.html). You can also use `GetParametersForImport` to get a public key and import token to [reimport the original key material](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys-import-key-material.html#reimport-key-material) into a KMS key whose key material expired or was deleted.<br>`GetParametersForImport` returns the items that you need to import your key material.<br>- The public key (or "wrapping key") of an RSA key pair that KMS generates.<br>You will use this public key to encrypt ("wrap") your key material while it's in transit to KMS.<br>- A import token that ensures that KMS can decrypt your key material and associate it with the correct KMS key.<br>The public key and its import token are permanently linked and must be used together. Each public key and import token set is valid for 24 hours. The expiration date and time appear in the `ParametersValidTo` field in the `GetParametersForImport` response. You cannot use an expired public key or import token in an ImportKeyMaterial request. If your key and token expire, send another `GetParametersForImport` request.<br>`GetParametersForImport` requires the following information:<br>- The key ID of the KMS key for which you are importing the key material.<br>- The key spec of the public key ("wrapping key") that you will use to encrypt your key material during import.<br>- The wrapping algorithm that you will use with the public key to encrypt your key material.<br>You can use the same or a different public key spec and wrapping algorithm each time you import or reimport the same key material.<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: No. You cannot perform this operation on a KMS key in a different Amazon Web Services account.<br>Required permissions: [kms:GetParametersForImport](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations:<br>- ImportKeyMaterial<br>- DeleteImportedKeyMaterial<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.GetParametersForImport`
- CLI: `aws kms get-parameters-for-import`
- boto3: `get_parameters_for_import` (client `kms`)
- IAM actions: `kms:GetParametersForImport`

Request (`GetParametersForImportRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | The identifier of the KMS key that will be associated with the imported key material. The `Origin` of the KMS key must be `EXTERNAL`.<br>All KMS key types are supported, including multi-Region keys. However, you cannot import key material into a KMS key in a custom key store.<br>Specify the key ID or key ARN of the KMS key.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. |
| `WrappingAlgorithm` | [AlgorithmSpec](shapes-1.md#algorithmspec) | yes |  | The algorithm you will use with the RSA public key (`PublicKey`) in the response to protect your key material during import. For more information, see [Select a wrapping algorithm](https://docs.aws.amazon.com/kms/latest/developerguide/importing-keys-get-public-key-and-token.html#select-wrapping-algorithm) in the Key Management Service Developer Guide.<br>For RSA_AES wrapping algorithms, you encrypt your key material with an AES key that you generate, then encrypt your AES key with the RSA public key from KMS. For RSAES wrapping algorithms, you encrypt your key material directly with the RSA public key from KMS.<br>The wrapping algorithms that you can use depend on the type of key material that you are importing. To import an RSA private key, you must use an RSA_AES wrapping algorithm.<br>- RSA_AES_KEY_WRAP_SHA_256 — Supported for wrapping RSA and ECC key material.<br>- RSA_AES_KEY_WRAP_SHA_1 — Supported for wrapping RSA and ECC key material.<br>- RSAES_OAEP_SHA_256 — Supported for all types of key material, except RSA key material (private key).<br>You cannot use the RSAES_OAEP_SHA_256 wrapping algorithm with the RSA_2048 wrapping key spec to wrap ECC_NIST_P521 key material.<br>- RSAES_OAEP_SHA_1 — Supported for all types of key material, except RSA key material (private key).<br>You cannot use the RSAES_OAEP_SHA_1 wrapping algorithm with the RSA_2048 wrapping key spec to wrap ECC_NIST_P521 key material.<br>- RSAES_PKCS1_V1_5 (Deprecated) — As of October 10, 2023, KMS does not support the RSAES_PKCS1_V1_5 wrapping algorithm. |
| `WrappingKeySpec` | [WrappingKeySpec](shapes-1.md#wrappingkeyspec) | yes |  | The type of RSA public key to return in the response. You will use this wrapping key with the specified wrapping algorithm to protect your key material during import.<br>Use the longest RSA wrapping key that is practical.<br>You cannot use an RSA_2048 public key to directly wrap an ECC_NIST_P521 private key. Instead, use an RSA_AES wrapping algorithm or choose a longer RSA public key. |

Response (`GetParametersForImportResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string | length 1..2048 | The Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) of the KMS key to use in a subsequent ImportKeyMaterial request. This is the same KMS key specified in the `GetParametersForImport` request. |
| `ImportToken` | blob | length 1..6144 | The import token to send in a subsequent ImportKeyMaterial request. |
| `PublicKey` | blob | length 1..4096; sensitive | The public key to use to encrypt the key material before importing it with ImportKeyMaterial. |
| `ParametersValidTo` | timestamp |  | The time at which the import token and public key are no longer valid. After this time, you cannot use them to make an ImportKeyMaterial request and you must send another `GetParametersForImport` request to get new ones. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

### `GetPublicKey`

- Returns the public key of an asymmetric KMS key. Unlike the private key of a asymmetric KMS key, which never leaves KMS unencrypted, callers with `kms:GetPublicKey` permission can download the public key of an asymmetric KMS key. You can share the public key to allow others to encrypt messages and verify signatures outside of KMS. For information about asymmetric KMS keys, see [Asymmetric KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/symmetric-asymmetric.html) in the Key Management Service Developer Guide.<br>You do not need to download the public key. Instead, you can use the public key within KMS by calling the Encrypt, ReEncrypt, or Verify operations with the identifier of an asymmetric KMS key. When you use the public key within KMS, you benefit from the authentication, authorization, and logging that are part of every KMS operation. You also reduce of risk of encrypting data that cannot be decrypted. These features are not effective outside of KMS.<br>To help you use the public key safely outside of KMS, `GetPublicKey` returns important information about the public key in the response, including:<br>- [KeySpec](https://docs.aws.amazon.com/kms/latest/APIReference/API_GetPublicKey.html#KMS-GetPublicKey-response-KeySpec): The type of key material in the public key, such as `RSA_4096` or `ECC_NIST_P521`.<br>- [KeyUsage](https://docs.aws.amazon.com/kms/latest/APIReference/API_GetPublicKey.html#KMS-GetPublicKey-response-KeyUsage): Whether the key is used for encryption, signing, or deriving a shared secret.<br>- [EncryptionAlgorithms](https://docs.aws.amazon.com/kms/latest/APIReference/API_GetPublicKey.html#KMS-GetPublicKey-response-EncryptionAlgorithms), [KeyAgreementAlgorithms](https://docs.aws.amazon.com/kms/latest/APIReference/API_GetPublicKey.html#KMS-GetPublicKey-response-KeyAgreementAlgorithms), or [SigningAlgorithms](https://docs.aws.amazon.com/kms/latest/APIReference/API_GetPublicKey.html#KMS-GetPublicKey-response-SigningAlgorithms): A list of the encryption algorithms, key agreement algorithms, or signing algorithms for the key.<br>Although KMS cannot enforce these restrictions on external operations, it is crucial that you use this information to prevent the public key from being used improperly. For example, you can prevent a public signing key from being used encrypt data, or prevent a public key from being used with an encryption algorithm that is not supported by KMS. You can also avoid errors, such as using the wrong signing algorithm in a verification operation.<br>To verify a signature outside of KMS with an SM2 public key (China Regions only), you must specify the distinguishing ID. By default, KMS uses `1234567812345678` as the distinguishing ID. For more information, see [Offline verification with SM2 key pairs](https://docs.aws.amazon.com/kms/latest/developerguide/offline-operations.html#key-spec-sm-offline-verification).<br>The KMS key that you use for this operation must be in a compatible key state. For details, see [Key states of KMS keys](https://docs.aws.amazon.com/kms/latest/developerguide/key-state.html) in the Key Management Service Developer Guide.<br>Cross-account use: Yes. To perform this operation with a KMS key in a different Amazon Web Services account, specify the key ARN or alias ARN in the value of the `KeyId` parameter.<br>Required permissions: [kms:GetPublicKey](https://docs.aws.amazon.com/kms/latest/developerguide/kms-api-permissions-reference.html) (key policy)<br>Related operations: CreateKey<br>Eventual consistency: The KMS API follows an eventual consistency model. For more information, see [KMS eventual consistency](https://docs.aws.amazon.com/kms/latest/developerguide/accessing-kms.html#programming-eventual-consistency).
- HTTP: `POST /` with `X-Amz-Target: TrentService.GetPublicKey`
- CLI: `aws kms get-public-key`
- boto3: `get_public_key` (client `kms`)
- IAM actions: `kms:GetPublicKey`

Request (`GetPublicKeyRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `KeyId` | string | yes | length 1..2048 | Identifies the asymmetric KMS key that includes the public key.<br>To specify a KMS key, use its key ID, key ARN, alias name, or alias ARN. When using an alias name, prefix it with `"alias/"`. To specify a KMS key in a different Amazon Web Services account, you must use the key ARN or alias ARN.<br>For example:<br>- Key ID: `1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Key ARN: `arn:aws:kms:us-east-2:111122223333:key/1234abcd-12ab-34cd-56ef-1234567890ab`<br>- Alias name: `alias/ExampleAlias`<br>- Alias ARN: `arn:aws:kms:us-east-2:111122223333:alias/ExampleAlias`<br>To get the key ID and key ARN for a KMS key, use ListKeys or DescribeKey. To get the alias name and alias ARN, use ListAliases. |
| `GrantTokens` | list<string> | no | length 0..10 | A list of grant tokens.<br>Use a grant token when your permission to call this operation comes from a new grant that has not yet achieved eventual consistency. For more information, see [Grant token](https://docs.aws.amazon.com/kms/latest/developerguide/grants.html#grant_token) and [Using a grant token](https://docs.aws.amazon.com/kms/latest/developerguide/using-grant-token.html) in the Key Management Service Developer Guide. |

Response (`GetPublicKeyResponse`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `KeyId` | string | length 1..2048 | The Amazon Resource Name ([key ARN](https://docs.aws.amazon.com/kms/latest/developerguide/concepts.html#key-id-key-ARN)) of the asymmetric KMS key from which the public key was downloaded. |
| `PublicKey` | blob | length 1..8192 | The exported public key.<br>The value is a DER-encoded X.509 public key, also known as `SubjectPublicKeyInfo` (SPKI), as defined in [RFC 5280](https://tools.ietf.org/html/rfc5280). When you use the HTTP API or the Amazon Web Services CLI, the value is Base64-encoded. Otherwise, it is not Base64-encoded. |
| `CustomerMasterKeySpec` | [CustomerMasterKeySpec](shapes-1.md#customermasterkeyspec) | deprecated: This field has been deprecated. Instead, use the KeySpec field. | Instead, use the `KeySpec` field in the `GetPublicKey` response.<br>The `KeySpec` and `CustomerMasterKeySpec` fields have the same value. We recommend that you use the `KeySpec` field in your code. However, to avoid breaking changes, KMS supports both fields. |
| `KeySpec` | [KeySpec](shapes-1.md#keyspec) |  | The type of the of the public key that was downloaded. |
| `KeyUsage` | [KeyUsageType](shapes-1.md#keyusagetype) |  | The permitted use of the public key. Valid values for asymmetric key pairs are `ENCRYPT_DECRYPT`, `SIGN_VERIFY`, and `KEY_AGREEMENT`.<br>This information is critical. For example, if a public key with `SIGN_VERIFY` key usage encrypts data outside of KMS, the ciphertext cannot be decrypted. |
| `EncryptionAlgorithms` | list<[EncryptionAlgorithmSpec](shapes-1.md#encryptionalgorithmspec)> |  | The encryption algorithms that KMS supports for this key.<br>This information is critical. If a public key encrypts data outside of KMS by using an unsupported encryption algorithm, the ciphertext cannot be decrypted.<br>This field appears in the response only when the `KeyUsage` of the public key is `ENCRYPT_DECRYPT`. |
| `SigningAlgorithms` | list<[SigningAlgorithmSpec](shapes-1.md#signingalgorithmspec)> |  | The signing algorithms that KMS supports for this key.<br>This field appears in the response only when the `KeyUsage` of the public key is `SIGN_VERIFY`. |
| `KeyAgreementAlgorithms` | list<[KeyAgreementAlgorithmSpec](shapes-1.md#keyagreementalgorithmspec)> |  | The key agreement algorithm used to derive a shared secret. This field is present only when the KMS key has a `KeyUsage` value of `KEY_AGREEMENT`. |
| `EncapsulationAlgorithms` | list<[EncapsulationAlgorithmSpec](shapes-1.md#encapsulationalgorithmspec)> |  | The key encapsulation algorithm used to establish a shared secret. This field is present only when the KMS key has a `KeyUsage` value of `ENCAPSULATE_DECAPSULATE`. |

Errors: [`DependencyTimeoutException`](shapes-1.md#dependencytimeoutexception), [`DisabledException`](shapes-1.md#disabledexception), [`InvalidArnException`](shapes-1.md#invalidarnexception), [`InvalidGrantTokenException`](shapes-1.md#invalidgranttokenexception), [`InvalidKeyUsageException`](shapes-1.md#invalidkeyusageexception), [`KeyUnavailableException`](shapes-1.md#keyunavailableexception), [`KMSInternalException`](shapes-1.md#kmsinternalexception), [`KMSInvalidStateException`](shapes-1.md#kmsinvalidstateexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`UnsupportedOperationException`](shapes-1.md#unsupportedoperationexception)

Example from the model (`smithy.api#examples` of `GetPublicKey`, lines 4411-4427 of the model file, verbatim): To download the public key of an asymmetric KMS key

```json
          {
            "title": "To download the public key of an asymmetric KMS key",
            "documentation": "This example gets the public key of an asymmetric RSA KMS key used for encryption and decryption. The operation returns the key spec, key usage, and encryption or signing algorithms to help you use the public key correctly outside of AWS KMS.",
            "input": {
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/0987dcba-09fe-87dc-65ba-ab0987654321"
            },
            "output": {
              "KeyId": "arn:aws:kms:us-west-2:111122223333:key/0987dcba-09fe-87dc-65ba-ab0987654321",
              "PublicKey": "<binary data>",
              "CustomerMasterKeySpec": "RSA_4096",
              "KeyUsage": "ENCRYPT_DECRYPT",
              "EncryptionAlgorithms": [
                "RSAES_OAEP_SHA_1",
                "RSAES_OAEP_SHA_256"
              ]
            }
          }
```

## Notes

- Source: https://github.com/aws/api-models-aws/blob/b62fee37db08daa9e8155b8217b59c755bf40ea0/models/kms/service/2014-11-01/kms-2014-11-01.json (api-models-aws commit `b62fee37db08daa9e8155b8217b59c755bf40ea0`, 2026-12-22). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateKey`: `CustomerMasterKeySpec` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This parameter has been deprecated. Instead, use the KeySpec parameter.").
- Mentions deprecation: input members of the operation `GetParametersForImport`: the model description of `WrappingAlgorithm` says "RSAES_PKCS1_V1_5 (Deprecated) — As of October 10, 2023, KMS does not support the RSAES_PKCS1_V1_5 wrapping algorithm." (no `smithy.api#deprecated` trait on these members; each text may refer to another item or to a status value, so read it for what is deprecated).
- Deprecated: output members of the operation `GetPublicKey`: `CustomerMasterKeySpec` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "This field has been deprecated. Instead, use the KeySpec field.").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_kms.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd/botocore/data/kms/2014-11-01/service-2.json (botocore 1.45.7: tag object `e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- 5 official example(s) of the operations on this page are not shown: the secret-pattern gate matched a value that is neither one of the documented AWS example credentials on its allowlist nor a value containing the uppercase placeholder marker `EXAMPLE`.
- Source: https://docs.aws.amazon.com/cli/latest/reference/kms/index.html (AWS CLI v2 command reference 2.44.7, retrieved 2026-12-23). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
