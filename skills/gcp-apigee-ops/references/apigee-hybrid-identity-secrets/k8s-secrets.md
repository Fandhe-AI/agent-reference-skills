---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/k8s-secrets
---

# Using Kubernetes secrets in API proxies

How to store sensitive data (TLS certificates and keys, property files) in an environment-scoped Kubernetes secret and read it from flow variables in an API proxy. This page applies to **Apigee hybrid** v1.17 only.

## Signature / Usage

`apigee` in the commands on this page is the default Apigee namespace; replace it if you installed Apigee hybrid in another namespace.

### Create the secret

Adapted (not in the official docs): the source's third `--from-file` argument opens a double quote that is never closed (`"filepath/cert-file.pem`); the stray quote is removed so the shell command is valid.

```bash
kubectl -n namespace create secret generic org-env-policy-secret \
  --from-file=filepath/prop-file.properties \
  --from-file=filepath/key-file.key \
  --from-file=filepath/cert-file.pem
```

Example with the files in one directory (set `policy_secrets_path` to that directory; the source does not set it):

```bash
kubectl -n apigee create secret generic myorg-test-policy-secret \
  --from-file="$policy_secrets_path"/credential.properties \
  --from-file="$policy_secrets_path"/secrets.properties \
  --from-file="$policy_secrets_path"/public.key \
  --from-file="$policy_secrets_path"/fullchain.pem
```

### Read the secret in a flow variable

A `credential.properties` file in the secret holds `apikey=...`; read it with an Assign Message policy:

```xml
<AssignMessage name="assignvariable-2">
  <AssignVariable>
    <Name>my-apikey</Name>
    <Ref>private.secret.credential.properties.apikey</Ref>
  </AssignVariable>
</AssignMessage>
```

## Options / Props

### Supported file types

| File format | Supported file extensions |
|---|---|
| TLS certificate and key files | `*.crt`, `*.key`, and `*.pem` |
| Property files | `*.properties` |

### Flow variable name `private.secret.credential.properties.apikey`

| Variable name part | Description |
|---|---|
| `private.secret` | The fixed namespace of the variable. All Kubernetes secrets stored in the hybrid cluster share this namespace. |
| `credential.properties` | The name of a file stored in the Kubernetes secret. This filename must be in lowercase letters. |
| `apikey` | The name of a key stored in a properties file. |

### `kubectl create secret` placeholders

| Placeholder | Description |
|---|---|
| `namespace` | The Kubernetes namespace where your runtime components are deployed. |
| `org` / `env` | Your Apigee organization name and an environment name. |
| `filepath` | Path to a file to include; at least one file is required. |
| `prop-file` / `key-file` / `cert-file` | Names of the properties, TLS key and TLS certificate files. |

## Notes

- Applies to Apigee hybrid v1.17 only. The Kubernetes secret is environment scoped only; organization and proxy scoped secrets are not supported. The source describes it as an option alongside the key-value map (KVM) feature.
- Timing: after creation it can take up to 90 seconds for the change to reach all clusters; message processors poll for secret changes every 30 seconds and update the cache when they detect one.
- Updating: the source says "`kubectl` does not support updating Kubernetes secrets" and has you delete the existing secret and recreate it. `kubectl` can update a secret in place: `kubectl edit --help` (kubectl v1.33) says the edit command "allows you to directly edit any API resource you can retrieve via the command-line tools". An in-place update avoids the gap between deletion and recreation; message processors pick up the change on their 30-second poll. Deleting the secret removes the data that running proxies read; try it in a disposable environment first.
- Credential handling: the source's sample properties files hold example credentials (`username=admin`, `password=...`, an `apikey=...`); they are not reproduced here. Use your own values and keep them out of source control.
- Corrected from the official docs: the source wrote `--from-file="filepath/cert-file.pem` (unbalanced quote).
- The Assign Message policy is documented in `gcp-apigee` (policies).
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/k8s-secrets (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [storing-sa-keys-in-k8s-secrets.md](./storing-sa-keys-in-k8s-secrets.md)
- [key-encryption.md](./key-encryption.md)
