---
source: https://docs.cloud.google.com/managed-spark/docs/concepts/accessing/gateways
---

# Component Gateway

Component Gateway securely exposes web endpoints of default and optional components (YARN ResourceManager, HDFS, MapReduce, Spark history, Jupyter, Zeppelin and others) on supported image versions, without SSH tunnels or firewall changes for inbound traffic.

## Signature / Usage

### Create a cluster with Component Gateway

```text
gcloud dataproc clusters create cluster-name \
    --enable-component-gateway \
    --region=region \
    other args ...
```

REST: set `EndpointConfig.enableHttpPortAccess` to `true` in a `clusters.create` request.

### Find the gateway URLs

```bash
gcloud dataproc clusters describe cluster-name \
    --region=region
```

Sample output:

```text
...
config:
  endpointConfig:
    enableHttpPortAccess: true
    httpPorts:
      HDFS NameNode:
 https://584bbf70-7a12-4120-b25c-31784c94dbb4-dot-dataproc.google.com/hdfs/
      MapReduce Job History:
 https://584bbf70-7a12-4120-b25c-31784c94dbb4-dot-dataproc.google.com/jobhistory/
      Spark HistoryServer:
 https://584bbf70-7a12-4120-b25c-31784c94dbb4-dot-dataproc.google.com/sparkhistory/
      YARN ResourceManager:
 https://584bbf70-7a12-4120-b25c-31784c94dbb4-dot-dataproc.google.com/yarn/
      YARN Application Timeline:
 https://584bbf70-7a12-4120-b25c-31784c94dbb4-dot-dataproc.google.com/apphistory/
...
```

REST: `clusters.get` returns the `endpointConfig.httpPorts` map.

### Call HTTP APIs programmatically

Authenticate with a `Proxy-Authorization` header carrying an OAuth 2.0 Bearer token:

```bash
$ ACCESS_TOKEN="$(gcloud auth print-access-token)"
$ curl -H "Proxy-Authorization: Bearer ${ACCESS_TOKEN}" "https://xxxxxxxxxxxxxxx-dot-us-central1.dataproc.googleusercontent.com/yarn/jmx"
```

### VPC-SC: configure DNS with Cloud DNS

Create a private managed zone for your VPC network:

```bash
gcloud dns managed-zones create ZONE_NAME \
 --visibility=private \
 --networks=https://www.googleapis.com/compute/v1/projects/PROJECT_ID/global/networks/NETWORK_NAME \
 --description=DESCRIPTION \
 --dns-name=dataproc.cloud.google.com \
 --project=PROJECT_ID
```

Adapted (not in the official docs): the `transaction start` command passes the same `--project=PROJECT_ID` as `managed-zones create` and `transaction execute` (see Notes).

```bash
gcloud dns record-sets transaction start --zone=ZONE_NAME --project=PROJECT_ID
```

Adapted (not in the official docs): the record name is quoted because of the `*` wildcard, and the command passes `--project=PROJECT_ID` like the other DNS steps (see Notes).

```bash
gcloud dns record-sets transaction add --name="*.dataproc.cloud.google.com." \
    --type=A 199.36.153.4 199.36.153.5 199.36.153.6 199.36.153.7 \
    --zone=ZONE_NAME \
    --ttl=300 \
    --project=PROJECT_ID
```

Adapted (not in the official docs): the record name is quoted, and the command passes `--project=PROJECT_ID` like the other DNS steps (see Notes).

```bash
gcloud dns record-sets transaction add --name="dataproc.cloud.google.com." \
    --type=A 199.36.153.4 199.36.153.5 199.36.153.6 199.36.153.7 \
    --zone=ZONE_NAME \
    --ttl=300 \
    --project=PROJECT_ID
```

```bash
gcloud dns record-sets transaction execute --zone=ZONE_NAME --project=PROJECT_ID
```

### VPC-SC: configure DNS locally on the master (short-term testing only)

Stage the initialization action to Cloud Storage.

Adapted (not in the official docs): heredoc delimiter quoted (`<<'EOF'`) so the local shell does not expand `$(...)`, `${ROLE}` and `${HOSTNAME}` while writing the script (they must be evaluated on the cluster master); as a result the body, including `\\(` in the `sed` expression, is written to the file as shown; `${PROXY_ENDPOINT}` is quoted in the `echo` command (see Notes).

```bash
cat <<'EOF' >component-gateway-vpc-sc-dns-init-action.sh
#!/bin/bash
readonly ROLE="$(/usr/share/google/get_metadata_value attributes/dataproc-role)"

if [[ "${ROLE}" == 'Master' ]]; then
  readonly PROXY_ENDPOINT=$(grep "^dataproc.proxy.agent.endpoint=" \
    "/etc/google-managed-spark/dataproc.properties" | \
    tail -n 1 | cut -d '=' -f 2- | sed -r 's/\\([#!=:])/\1/g')

  readonly HOSTNAME=$(echo "${PROXY_ENDPOINT}" | \
    sed -n -E 's;^https://([^/?#]*).*;\1;p')

  echo "199.36.153.4 ${HOSTNAME}  # Component Gateway VPC-SC" >> "/etc/hosts"
fi
EOF

gcloud storage cp component-gateway-vpc-sc-dns-init-action.sh gs://BUCKET/
```

Create the cluster with the staged action and Component Gateway:

```text
gcloud dataproc clusters create cluster-name \
    --region=region \
    --initialization-actions=gs://BUCKET/component-gateway-vpc-sc-dns-init-action.sh \
    --enable-component-gateway \
    other args ...
```

### Regenerate the default SSL certificate

On the master node with the `m-0` name suffix (via SSH):

```bash
keytool -list -v -keystore /var/lib/knox/security/keystores/gateway.jks
```

Adapted (not in the official docs): the backup directory is created before the move (`mkdir -p /tmp/backup`), and the move must succeed before you restart Knox (see Notes).

```bash
mkdir -p /tmp/backup && mv /var/lib/knox/security/keystores/gateway.jks /tmp/backup/gateway.jks
```

```bash
systemctl restart knox
```

```bash
systemctl status google-dataproc-component-gateway
systemctl status knox
```

## Notes
- Corrected from the official docs: in the private DNS steps the source passes `--project=PROJECT_ID` only to `gcloud dns managed-zones create` and `gcloud dns record-sets transaction execute`, while `transaction start` and both `transaction add` commands use the default project; if the default project differs from `PROJECT_ID`, they don't find the zone. The commands here pass `--project=PROJECT_ID` to every step. The source also writes `--name=*.dataproc.cloud.google.com.` unquoted, which the shell can expand as a file name pattern; the names are quoted here.
- Corrected from the official docs: the source moves the keystore with `mv /var/lib/knox/security/keystores/gateway.jks /tmp/backup/gateway.jks` without creating `/tmp/backup`, so the move fails where the directory doesn't exist and the expired certificate stays in place. The command here runs `mkdir -p /tmp/backup` first; restart Knox only after the move succeeded.

- Default Knox Gateway SSL certificate validity: 5 years from cluster creation on clusters created with image versions 2.0.93, 2.1.41, 2.2.7 and later; 13 months from cluster creation on clusters created with earlier image versions.
- Source inconsistency: the source's Considerations section says "The default Knox Gateway SSL Certificate is valid for 13 months from the cluster creation date", while its Regenerate section gives 5 years for image versions 2.0.93, 2.1.41, 2.2.7 and later.
- Users need the `dataproc.clusters.use` IAM permission to access enabled component web interfaces.
- With Component Gateway enabled, Apache Knox and Inverting Proxy are added to the first master node. If the certificate expires, all gateway URLs become inactive; if your organization provided the certificate, obtain and replace it, otherwise renew the self-signed one as above. Move the old `gateway.jks` to a backup directory before restarting Knox.
- The gateway proxies a subset of services and does not give direct `node:port` access; to use an SSH SOCKS proxy for that, disable Component Gateway when you create the cluster. Enabling Component Gateway doesn't disable SSH, but using both for web interfaces at once (hybrid access) is unsupported and untested. It can be used for REST APIs such as YARN and Apache Livy and for history servers. It strips `Proxy-Authorization` before forwarding to Knox.
- The base URL is the scheme and authority of the `httpPorts` URLs.
- VPC Service Controls: requests through the gateway count as part of the Dataproc API surface, so policies for `dataproc.googleapis.com` also control gateway UIs. For clusters without external IPs using private Google connectivity, configure the network to reach `*.dataproc.cloud.google.com` through the restricted range `199.36.153.4/30` (private connectivity for all Google APIs plus DNS as above). Local master DNS configuration is for short-term testing and development, not production.
- Console: component UIs are enabled by default when creating a cluster in the console (clear "Enable components in the UI" to disable). Terraform `google_dataproc_cluster` can also enable it.
- Corrected from the official docs: the source writes `cat <<EOF >component-gateway-vpc-sc-dns-init-action.sh` with an unquoted delimiter, so the local shell would run `$(/usr/share/google/get_metadata_value attributes/dataproc-role)` and expand `${ROLE}` / `${HOSTNAME}` while writing the file and would turn `\\(` into `\(`; changed to `<<'EOF'`.
- The source's second `describe` sample (with `<var>` and `&#92;` markup and `<var>` placeholders) is omitted because its code is mangled; the `describe` and output samples above come from other blocks. The sample outputs contain `...` and are shown as `text`.
- The source path `/etc/google-managed-spark/dataproc.properties` is copied as written; this is not checked against a verification source.
- Naming: formerly Dataproc Component Gateway.
- Source: https://docs.cloud.google.com/managed-spark/docs/concepts/accessing/gateways (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the source writes `$(echo ${PROXY_ENDPOINT} | ...)` without quotes; the value read from `dataproc.properties` is quoted as `"${PROXY_ENDPOINT}"`.

### Workforce Identity Federation limitation

- Component Gateway doesn't propagate the end-user identity of Workforce Identity Federation users to VPC Service Controls (`cloud.datalab.tunnel.tunnelTraffic`), so identity-based ingress rules can't match these requests.
- To allow them through a service perimeter, the source configures an ingress rule with `identityType: ANY_IDENTITY` for `dataproc.googleapis.com`. That admits callers without evaluating individual identities at the perimeter, so per-user access control relies on IAM roles. To limit exposure, specify a network-based access level (such as an IP-based condition) in the rule's `sources`; don't use device-based access levels, and never use `accessLevel: "*"`. See the source page for the YAML rule.

## Related

- [components-overview.md](./components-overview.md)
- [cluster-properties.md](./cluster-properties.md)
- [create-cluster.md](./create-cluster.md)
