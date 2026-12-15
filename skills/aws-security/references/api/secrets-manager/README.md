# AWS Secrets Manager API (secrets-manager)

| Name | Description | Path |
|---|---|---|
| `AssociateCrossAccountReplica` | Links a primary secret in your account to a replica secret in a different Amazon Web Services account and starts ... | [operations-1.md](operations-1.md#associatecrossaccountreplica) |
| `BatchGetSecretValue` | Retrieves the contents of the encrypted fields `SecretString` or `SecretBinary` for up to 20 secrets. | [operations-1.md](operations-1.md#batchgetsecretvalue) |
| `CancelRotateSecret` | Turns off automatic rotation, and if a rotation is currently in progress, cancels the rotation. | [operations-1.md](operations-1.md#cancelrotatesecret) |
| `CreateSecret` | Creates a new secret. | [operations-1.md](operations-1.md#createsecret) |
| `DeleteResourcePolicy` | Deletes the resource-based permission policy attached to the secret. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteSecret` | Deletes a secret and all of its versions. | [operations-1.md](operations-1.md#deletesecret) |
| `DescribeSecret` | Retrieves the details of a secret. | [operations-1.md](operations-1.md#describesecret) |
| `DisassociateCrossAccountReplica` | Removes the link between a primary secret in your account and a cross-account replica secret, and stops replication to ... | [operations-1.md](operations-1.md#disassociatecrossaccountreplica) |
| `GetRandomPassword` | Generates a random password. | [operations-1.md](operations-1.md#getrandompassword) |
| `GetResourcePolicy` | Retrieves the JSON text of the resource-based policy document attached to the secret. | [operations-1.md](operations-1.md#getresourcepolicy) |
| `GetSecretValue` | Retrieves the contents of the encrypted fields `SecretString` or `SecretBinary` from the specified version of a secret, ... | [operations-1.md](operations-1.md#getsecretvalue) |
| `ListResourcePolicies` | Lists the resource-based policies attached to a secret. | [operations-1.md](operations-1.md#listresourcepolicies) |
| `ListSecretVersionIds` | Lists the versions of a secret. | [operations-1.md](operations-1.md#listsecretversionids) |
| `ListSecrets` | Lists the secrets that are stored by Secrets Manager in the Amazon Web Services account, not including secrets that are ... | [operations-1.md](operations-1.md#listsecrets) |
| `PutResourcePolicy` | Attaches a resource-based permission policy to a secret. | [operations-1.md](operations-1.md#putresourcepolicy) |
| `PutSecretValue` | Creates a new version of your secret by creating a new encrypted value and attaching it to the secret. | [operations-1.md](operations-1.md#putsecretvalue) |
| `RemoveRegionsFromReplication` | For a secret that is replicated to other Regions, deletes the secret replicas from the Regions you specify. | [operations-1.md](operations-1.md#removeregionsfromreplication) |
| `ReplicateSecretToRegions` | Replicates the secret to a new Regions. | [operations-1.md](operations-1.md#replicatesecrettoregions) |
| `RestoreSecret` | Cancels the scheduled deletion of a secret by removing the `DeletedDate` time stamp. | [operations-1.md](operations-1.md#restoresecret) |
| `RotateSecret` | Configures and starts the asynchronous process of rotating the secret. | [operations-1.md](operations-1.md#rotatesecret) |
| `StopReplicationToReplica` | Removes the link between a replica secret and its primary secret, and stops replication to the replica. | [operations-1.md](operations-1.md#stopreplicationtoreplica) |
| `TagResource` | Attaches tags to a secret. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes specific tags from a secret. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateSecret` | Modifies the details of a secret, including metadata and the secret value. | [operations-1.md](operations-1.md#updatesecret) |
| `UpdateSecretVersionStage` | Modifies the staging labels attached to a version of a secret. | [operations-1.md](operations-1.md#updatesecretversionstage) |
| `ValidateResourcePolicy` | Validates that a resource policy does not grant a wide range of principals access to your secret. | [operations-1.md](operations-1.md#validateresourcepolicy) |
| Data types | Structures, unions, enums and errors referenced by the operations of `secrets-manager`. | [shapes-1.md](shapes-1.md) |
