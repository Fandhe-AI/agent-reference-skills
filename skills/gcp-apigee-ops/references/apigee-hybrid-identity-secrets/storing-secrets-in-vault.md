---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/storing-secrets-in-vault
---

# Storing AX hash salt, Redis password and encryption keys in Hashicorp Vault

How to keep the AX Hash Salt, Redis password and encryption keys of Apigee hybrid v1.17 in Hashicorp Vault instead of `overrides.yaml`, using the Kubernetes Secrets Store CSI driver and the Vault CSI provider. This page applies to **Apigee hybrid** v1.17.

## Signature / Usage

Run the `helm` commands on this page from your Helm charts directory (`APIGEE_HELM_CHARTS_HOME`, set when you downloaded the charts; see the `apigee-hybrid-install-config` category), because the chart paths such as `apigee-datastore/` are relative to it.

First create the four secrets in Vault at the paths and with the keys listed under Options / Props (the source does this in the Vault UI or API; see Notes). The `SecretProviderClass` objects below read those paths and keys.

When you move a running installation to Vault, store the encryption key values that the runtime already uses, unchanged and in the same Base64 encoding: the values of the encryption key properties in your overrides file, or, if you never set them, the default keys that the installer stored as Kubernetes Secrets in the runtime plane (key-encryption.md). Do not generate new keys for this move. The key encryption page warns that "If you change the encryption keys after the runtime is created in your cluster, previously encrypted data can no longer work (it cannot be decrypted)", and Apigee hybrid does not support rotating these keys. Generate new keys only for a new installation.

### Create Vault policies and roles

Policy files grant read access to one secret path each (the other three follow the same shape):

```text
cat axhashsalt-auth-policy.txt
path "secret/data/apigee/axhashsalt" {
  capabilities = ["read"]
}
```

Then write the policy (shown for the AX hash salt; the source repeats it for each policy):

```bash
vault policy write apigee-axhashsalt-auth axhashsalt-auth-policy.txt
```

Script that lists the encoded Kubernetes service account names to bind (`generate-encoded-sas.sh`; set `APIGEE_ORG` to your organization name and `APIGEE_ENV_LIST` to a comma-separated list of environment names before you run it):

Adapted (not in the official docs): Shell variable expansions are double-quoted to prevent word splitting and globbing.

```bash
# generate-encoded-sas.sh

ORG="${APIGEE_ORG}"            # Apigee organization name
ENVS="${APIGEE_ENV_LIST}"      # comma separated env names, for example: dev,prod

ORG_SHORT_NAME=$(echo "${ORG}" | head -c 15)
ENCODE=$(echo -n "${ORG}" | shasum -a 256 | head -c 7)
ORG_ENCODE=$(echo "$ORG_SHORT_NAME-$ENCODE")
NAMES="apigee-manager,apigee-redis-default,apigee-redis-envoy-default,apigee-mart-${ORG_ENCODE},apigee-mint-task-scheduler-${ORG_ENCODE}"

for ENV in ${ENVS//,/ }
do
  ENV_SHORT_NAME=$(echo "${ENV}" | head -c 15)
  ENCODE=$(echo -n "${ORG}:${ENV}" | shasum -a 256 | head -c 7)
  ENV_ENCODE=$(echo "$ORG_SHORT_NAME-$ENV_SHORT_NAME-$ENCODE")
  NAMES+=",apigee-runtime-${ENV_ENCODE},apigee-synchronizer-${ENV_ENCODE}"
done

echo "${NAMES}"
```

Create a Vault role per policy, binding the service account names from the script (AX hash salt shown; Redis, org and env encryption keys use `apigee-redis`, `apigee-orgencryptionkeys`, `apigee-envencryptionkeys` with their policies):

```bash
vault write auth/kubernetes/role/apigee-axhashsalt \
	bound_service_account_names=BOUND_SA_NAMES \
	bound_service_account_namespaces=APIGEE_NAMESPACE \
	policies=apigee-axhashsalt-auth \
	ttl=1m
```

In version 1.17.4 and later, the `apigee-valkey` chart reads the password with the `apigee-redis` Vault role. Bind the `apigee-valkey-default` and `apigee-valkey-envoy-default` service accounts to this role only, not to the other roles. After you create the role, rewrite it with the two names added to `BOUND_SA_NAMES`:

```bash
vault write auth/kubernetes/role/apigee-redis \
	bound_service_account_names=BOUND_SA_NAMES,apigee-valkey-default,apigee-valkey-envoy-default \
	bound_service_account_namespaces=APIGEE_NAMESPACE \
	policies=apigee-redis-auth \
	ttl=1m
```

### Create `SecretProviderClass` objects

Set `secretPath` and `secretKey` to the Vault path and key of the secret (see the table under Options / Props) before applying the file; the source leaves them empty.

Adapted (not in the official docs): `secretPath` and `secretKey` are filled with the AX hash salt path and key from this page instead of the empty strings.

```yaml
# axhashsalt-spc.yaml

apiVersion: secrets-store.csi.x-k8s.io/v1
kind: SecretProviderClass
metadata:
  name: apigee-axhashsalt-spc
spec:
  provider: vault
  parameters:
    roleName: apigee-axhashsalt
    vaultAddress: VAULT_ADDRESS
    # "objectName" is an alias used within the SecretProviderClass to reference
    # that specific secret. This will also be the filename containing the secret.
    # Apigee Hybrid expects these exact values so they must not be changed.
    # "secretPath" is the path in Vault where the secret should be retrieved.
    # "secretKey" is the key within the Vault secret response to extract a value from.
    objects: |
      - objectName: "ax-hash-salt"
        secretPath: "secret/data/apigee/axhashsalt"
        secretKey: "ax-hash-salt"
```

```bash
kubectl -n APIGEE_NAMESPACE apply -f axhashsalt-spc.yaml
```

### Enable the external secrets in `overrides.yaml` and upgrade

Set only the properties whose Vault secret, policy, role and `SecretProviderClass` you have created (the AX hash salt ones are shown above; create the Redis, org and env ones the same way first):

```yaml
axHashSaltSecretProviderClass: apigee-axhashsalt-spc
```

```yaml
redis:
  auth:
    secretProviderClass: apigee-redis-spc
```

In version 1.17.4, the runtime moves from `ApigeeRedis` to `ApigeeValkey`. If you installed the `apigee-valkey` chart (version 1.17.4 or later), also add the same value for Valkey:

```yaml
valkey:
  auth:
    secretProviderClass: apigee-redis-spc
```

```yaml
encryptionKeySecretProviderClass: apigee-orgencryptionkeys-spc
```

```yaml
envs:
- name: ENV_NAME
  encryptionKeySecretProviderClass: apigee-envencryptionkeys-spc
```

Adapted (not in the official docs): the Helm release name `org` replaced by `ORG_NAME`, the release name the Helm chart installation page installs the `apigee-org` chart with.

```bash
helm upgrade ORG_NAME apigee-org/ \
  --namespace APIGEE_NAMESPACE \
  -f overrides.yaml
```

In version 1.17.4 and later, also upgrade the `apigee-valkey` chart:

```bash
helm upgrade valkey apigee-valkey/ \
  --namespace APIGEE_NAMESPACE \
  -f overrides.yaml
```

Upgrade order: AX hash salt and org keys: `apigee-org`; Redis: `apigee-operator` then `apigee-redis` (then `apigee-valkey` in 1.17.4 and later); env keys: `apigee-env` once per environment (`helm upgrade ENV_RELEASE_NAME apigee-env/ --namespace APIGEE_NAMESPACE --set env=ENV_NAME -f overrides.yaml`).

### Rollback (AX hash salt)

```text
# Comment out or delete the following line:
# axHashSaltSecretProviderClass: apigee-axhashsalt-spc
```

Then upgrade the `apigee-org` chart (release `ORG_NAME`) again. Encryption keys roll back env first (per environment), then org.

### Rollback (Redis and Valkey)

Redis rollback upgrades `apigee-redis` then `apigee-operator` (in 1.17.4 and later, `apigee-valkey` first). First remove the Redis password reference from the `redis` block in `overrides.yaml`:

```yaml
redis:
  auth:
  # Comment out or delete the following line:
  # secretProviderClass: apigee-redis-spc
```

In version 1.17.4 and later, also clear the property in the `valkey` block. Set the value to an empty string instead of deleting the line: if the line is the only property under `valkey.auth`, deleting it leaves an empty `auth:` key, which Helm reads as null, and the chart then drops its default Valkey password settings.

```yaml
valkey:
  auth:
    # Set the following value to an empty string:
    secretProviderClass: ""
```

With only this line under `valkey.auth`, the chart uses the default value of `valkey.auth.password`, which is public. If you set `redis.auth.password` or `redis.auth.secret` before you stored the password in Vault, set the same property under `valkey.auth`. If not, set your own password in `valkey.auth.password`, or a Kubernetes secret in `valkey.auth.secret`.

In version 1.17.4 and later, upgrade the `apigee-valkey` chart first, then `redis` and `operator`:

```bash
helm upgrade valkey apigee-valkey/ \
  --namespace APIGEE_NAMESPACE \
  -f overrides.yaml
```

Then upgrade the `redis` and `operator` charts, in this order:

```bash
helm upgrade redis apigee-redis/ \
  --namespace APIGEE_NAMESPACE \
  -f overrides.yaml
helm upgrade operator apigee-operator/ \
  --namespace APIGEE_NAMESPACE \
  -f overrides.yaml
```

## Options / Props

### Vault secrets and expected object names

| Vault secret path | Keys in the secret / expected object file names |
|---|---|
| `secret/data/apigee/axhashsalt` | `ax-hash-salt` |
| `secret/data/apigee/redis` | `redis-password` |
| `secret/data/apigee/orgencryptionkeys` | `kmsEncryptionKey`, `kvmEncryptionKey`, `contractEncryptionKey` |
| `secret/data/apigee/envencryptionkeys` | `cacheEncryptionKey`, `kvmEncryptionKey`, `envKvmEncryptionKey`, `kmsEncryptionKey` |

### Overrides properties

| Property | Value |
|---|---|
| `axHashSaltSecretProviderClass` | `apigee-axhashsalt-spc` |
| `redis.auth.secretProviderClass` | `apigee-redis-spc` |
| `valkey.auth.secretProviderClass` (1.17.4 and later) | `apigee-redis-spc` |
| `encryptionKeySecretProviderClass` (org) | `apigee-orgencryptionkeys-spc` |
| `envs[].encryptionKeySecretProviderClass` | `apigee-envencryptionkeys-spc` |

## Notes

- Adapted from the official docs: the `apigee-env` release is written `ENV_RELEASE_NAME` instead of `ENV_NAME`. `ENV_RELEASE_NAME` is the Helm release name you installed the environment chart with; the Helm chart installation page says it is usually the same as `ENV_NAME`, but it must differ from the environment group's release name when an environment and an environment group share a name (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30). `--set env=` still takes the environment name.
- Adapted from the official docs: unquoted shell variable expansions in the commands are double-quoted (`"${VAR}"`).
- Applies to Apigee hybrid v1.17. Prerequisites: a Kubernetes Secrets Store CSI driver and the Vault CSI provider; supported versions are listed on the Apigee hybrid "supported platforms and versions" page (sections "Secret Store CSI driver" and "Vault").
- Credential handling: the `contractEncryptionKey` value is the Base64 encoding of a key that is exactly 16, 24 or 32 bytes long (the AES key sizes), as the key encryption page requires (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/key-encryption); for a new installation, `ENCRYPTION_KEY="$(head -c 32 /dev/random | openssl base64)"` stores a Base64-encoded 32-byte key in a variable without printing it (key-encryption.md). For a running installation keep the existing key values, as the Signature / Usage section says; the "cannot be decrypted" warning is quoted from https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/key-encryption (retrieved 2026-11-30). Create the secrets in the Vault UI or API (the source's JSON examples use placeholders such as `AX_HASH_SALT_VALUE`); the Vault roles use `ttl=1m` and bind only the listed Kubernetes service accounts.
- After the procedure, all secrets, including Cassandra backup service account secrets and Google service account keys, may still be present in Kubernetes secrets; the source says they can be deleted once securely stored in Vault. This procedure switches only the AX hash salt, the Redis password and the encryption keys to Vault (`SecretProviderClass` overrides); storing other values in Vault does not change what the components read. Delete a Kubernetes secret only after its consumers have been switched to the Vault reference and the upgraded components have been checked. Google service account keys, including the Cassandra backup and restore keys (`cassandraBackup` / `cassandraRestore` in `secret/data/apigee/orgsakeys`), are moved by the service account key page (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/storing-sa-keys-in-vault), and Cassandra database credentials by their own page (https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/storing-cassandra-secrets-in-vault) (both retrieved 2026-11-30); keep those Kubernetes secrets until that migration and its checks are done.
- `VAULT_ADDRESS` is the Vault endpoint; for Vault in the same cluster and namespace as Apigee it is generally `http://vault.APIGEE_NAMESPACE.svc.cluster.local:VAULT_SERVICE_PORT` (plain `http://` inside the cluster, as the source writes it).
- Source inconsistency: the source says the `contractEncryptionKey` value "must be a base64 encoded string with a length of 16, 24, or 32 characters"; the key encryption page requires a Base64-encoded string of exactly 16, 24 or 32 bytes, and its example, which pipes 32 bytes from `/dev/random` into `openssl base64` (in the source it prints the key; key-encryption.md stores it in a variable instead), encodes 32 random bytes into a 44-character string. The byte rule is used here. The source also links "Data encryption" for the key format to this same page.
- Adapted from the official docs: the source's `SecretProviderClass` examples leave `secretPath` and `secretKey` as empty strings and then apply the file, so the CSI driver would have no Vault path to read. The AX hash salt example is filled with the path that the policy grants (`secret/data/apigee/axhashsalt`) and the key in that secret (`ax-hash-salt`); the Cassandra Vault page shows the same form in its comment (`secretPath: "secret/data/apigee/cassandra"`, https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/storing-cassandra-secrets-in-vault, retrieved 2026-11-30). Fill the Redis, org and env classes the same way from the table above (for example `secret/data/apigee/redis` / `redis-password`).
- The source also shows the Redis, org and env `SecretProviderClass` YAML, the other three policy files and Vault role commands, and the full rollback for encryption keys; they follow the AX hash salt pattern.
- Corrected from the official docs: the source's upgrade and rollback commands use the Helm release name `org` (`helm upgrade org apigee-org/`); the Helm chart installation page installs the organization chart as release `$ORG_NAME` (`helm upgrade $ORG_NAME apigee-org/`, https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/install-helm-charts, retrieved 2026-11-30), and [key-encryption.md](./key-encryption.md) uses `helm upgrade ORG_NAME apigee-org/`, so `ORG_NAME` is used here.
- Other Vault pages (Cassandra secrets, service account keys) are separate Apigee hybrid pages.
- Distance: `gcp-security` covers Secret Manager and KMS.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/storing-secrets-in-vault (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [key-encryption.md](./key-encryption.md)
- [storing-sa-keys-in-k8s-secrets.md](./storing-sa-keys-in-k8s-secrets.md)
