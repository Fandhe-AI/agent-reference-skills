---
source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-tls
---

# Configure Cassandra authentication and TLS (Apigee hybrid v1.17)

In Apigee hybrid v1.17, TLS is enabled by default for communication between Cassandra nodes and between clients and Cassandra nodes, and client communication requires authentication. Usernames and passwords can be set directly in the overrides file or in a Kubernetes Secret.

## Signature / Usage

Run the `helm` commands on this page from your Helm charts directory (`APIGEE_HELM_CHARTS_HOME`, set when you downloaded the charts; see the `apigee-hybrid-install-config` category), because the chart paths such as `apigee-datastore/` are relative to it.

### Change the default passwords in the overrides file

```yaml
cassandra:
   auth:
     default:  ## the password for the new default user (static username: cassandra)
       password: "NEW_PASSWORD"
     admin: ## the password for the admin user (static username: admin_user)
       password: "NEW_PASSWORD"
     ddl: ## the password for the DDL User (static username: ddl_user)
       password: "NEW_PASSWORD"
     dml: ## the password for the DML User (static username: dml_user)
       password: "NEW_PASSWORD"
     jmx:
       username: "jmxuser" ## the username for the JMX User
       password: "NEW_PASSWORD" ## the password for the JMX User
     jolokia:
       username: "jolokiauser" ## the username to access jolokia interface
       password: "NEW_PASSWORD" ## the password for jolokia user
```

### Use a Kubernetes Secret

Save the template to a YAML file such as `my-secret.yaml`; usernames must be provided with each password and all values are Base64-encoded.

```yaml
apiVersion: v1
kind: Secret
metadata:
  name: SECRET_NAME
  namespace: APIGEE_NAMESPACE
type: Opaque
data:
  default.password: DEFAULT_PASSWORD   #base64-encoded string
  admin.user: ADMIN_USERNAME   #base64-encoded string
  admin.password: ADMIN_PASSWORD   #base64-encoded string
  dml.user: DML_USERNAME   #base64-encoded string
  dml.password: DML_PASSWORD   #base64-encoded string
  ddl.user: DDL_USERNAME   #base64-encoded string
  ddl.password: DDL_PASSWORD   #base64-encoded string
  jmx.user: JMX_USERNAME   #base64-encoded string
  jmx.password: JMX_PASSWORD   #base64-encoded string
  jolokia.user: JOLOKIA_USERNAME   #base64-encoded string
  jolokia.password: JOLOKIA_PASSWORD   #base64-encoded string
```

```bash
kubectl apply -f SECRET_FILE
```

Reference the Secret in the overrides file:

```yaml
cassandra:
  auth:
    secret: SECRET_NAME
```

Apply the updated override to the cluster:

```bash
helm upgrade datastore apigee-datastore/ \
--namespace APIGEE_NAMESPACE \
--atomic \
-f OVERRIDES_FILE.yaml
```

### Check the Cassandra logs

Adapted (not in the official docs): the pod name is `apigee-cassandra-default-2` instead of `apigee-cassandra-2`.

```bash
kubectl logs apigee-cassandra-default-2 -n APIGEE_NAMESPACE -f
```

```text
INFO  00:44:36 Starting listening for CQL clients on /10.0.2.12:9042 (encrypted)...
INFO  00:44:36 Binding thrift service to /10.0.2.12:9160
INFO  00:44:36 enabling encrypted thrift connections between client and server
INFO  00:44:36 Listening for thrift clients...
```

## Options / Props

| User | Static username | Purpose |
|---|---|---|
| DML User | `dml_user` | Read and write data to Cassandra (KMS, KVM, Cache and Quota). |
| DDL User | `ddl_user` | Used by MART for data definition tasks such as keyspace creation, update and deletion. |
| Admin User | `admin_user` | Administrative activities on the Cassandra cluster. |
| Default Cassandra user | `cassandra` | Created when authentication is enabled; superuser for adding roles and modifying the schema. |
| JMX User | configurable (`jmxuser` in the example) | Authenticate and communicate with the Cassandra JMX interface. |
| Jolokia User | configurable (`jolokiauser` in the example) | Authenticate and communicate with the Cassandra JMX API. |

## Notes

- Applies to Apigee hybrid v1.17.
- Security: default passwords are provided and can be viewed in `values.yaml`; as a best practice change them. The example uses `NEW_PASSWORD` placeholders; never commit real passwords. The Secret option keeps credentials out of the overrides file; Secret data is only Base64-encoded, not encrypted.
- The defaults set with this overrides procedure can only be changed at the time of initial setup (the source says "Password rotation or change after hybrid setup is not possible"); to change Cassandra credentials later, use the separate procedure for rotating Cassandra credentials that the source links. All usernames must be lowercase with no special characters.
- Certificate Authority (CA) rotation is not supported. A server certificate generated with a passphrase is not supported.
- The default `cassandra` user is used by the `apigee-cassandra-user-setup` job during initial installation, instance upgrades and provisioning of a new instance in region expansion; its password is changed after initial use, so the new password must be known to use the account. No other component uses it.
- If you are rotating Cassandra credentials with the separate rotation procedure, skip applying the datastore chart at the Secret step and continue with that process.
- Corrected from the official docs: the source checks the logs of `apigee-cassandra-2`; Cassandra pods are named `apigee-cassandra-default-N` (as in the source's cassandra-scaling page), so the command uses `apigee-cassandra-default-2`.
- If you see `Error: UPGRADE FAILED: "datastore" has no deployed releases`, replace `upgrade` with `install` and run the command again.
- Distance line: Vault-backed Cassandra secrets are in the identity and secrets category of this skill; Secret Manager and KMS are in `gcp-security`.
- Source: https://docs.cloud.google.com/apigee/docs/hybrid/v1.17/cassandra-tls (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [cassandra-production.md](./cassandra-production.md)
- [cassandra-external.md](./cassandra-external.md)
