---
source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/tomcat/tomcat-customizing-a-migration-plan
---

# Customize migration plan for Tomcat servers

Review and edit the `m2c` CLI migration plan (`ANALYSIS_OUTPUT_PATH/config.yaml`) of a Tomcat migration before you execute it. The plan drives the extraction of workload container artifacts from the source. This page covers the base image, `catalinaHome`, user and group, SSL and sensitive data, logging, memory, `CATALINA_OPTS`, health probes, clustering and proxy configuration.

## Signature / Usage

### Specify the Docker image

The base image tag is generated from the Tomcat version (detected, major version only), the Java version (`java-version` parameter, default `11`) and the Java vendor (constant `temurin`). For Tomcat 9.0, Java 11 and `temurin` the tag is `tomcat:9.0-jre11-temurin`. If no Tomcat version is detected, `baseImage.name` is an empty string. The detected versions are in `discovery-report.yaml`.

```text
tomcatServers:
    - name: latest
      . . .
      images:
        - name: tomcat-latest
          . . .
          baseImage:
            name: BASE_IMAGE_NAME
```

### Update the installation path, user and group

```text
tomcatServers:
  - name: latest
    . . .
    images:
      - name: tomcat-latest
        . . .
        baseImage:
          name: BASE_IMAGE_NAME
          catalinaHome: PATH
```

```text
tomcatServers:
  - name: latest
    . . .
    images:
      - name: tomcat-latest
        . . .
        userName: USERNAME
        groupName: GROUP_NAME
```

### Configure SSL and sensitive data

After discovery, `excludeFiles` (paths excluded from the container image) and `sensitiveDataPaths` are filled with the sensitive paths and certificates found. Set `includeSensitiveData` to `true` to upload them; secrets are then written to `secrets.yaml` in the artifacts repository. The sample below has `includeSensitiveData: true`, which uploads the private keys and certificates in `sensitiveDataPaths` and mounts them in the container; keep it `false` unless the workload needs them (see Notes).

```text
# Sensitive data which will be filtered out of the container image.
# If includeSensitiveData is set to true the sensitive data will be mounted on the container.

includeSensitiveData: true
tomcatServers:
- name: latest
  catalinaBase: /opt/tomcat/latest
  catalinaHome: /opt/tomcat/latest
  # Exclude files from migration.
  excludeFiles:
  - /usr/local/ssl/server.pem
  - /usr/home/tomcat/keystore
  - /usr/home/tomcat/truststore
  images:
  - name: tomcat-latest
    ...
    # If set to true, sensitive data specified in sensitiveDataPaths will be uploaded to the artifacts repository.
    sensitiveDataPaths:
    - /usr/local/ssl/server.pem
    - /usr/home/tomcat/keystore
    - /usr/home/tomcat/truststore
```

### Memory allocation and `CATALINA_OPTS`

```text
tomcatServers:
    - name: latest
      . . .
      images:
        - name: tomcat-latest
          . . .
          resources:
            memory:
              limit: 2048M
              requests: 1280M
```

Read `Xmx` from the source:

```bash
ps aux | grep catalina
```

```text
tomcatServers:
    - name: latest
      . . .
      images:
        - name: tomcat-latest
          . . .
          resources:
            . . .
          catalinaOpts: "-Xss10M"
```

### Health probes

Default (after discovery); remove the `probes` section to turn probes off.

```yaml
tomcatServers:
- name: latest
  images:
  - name: tomcat-latest
    ports:
    - 8080
    probes:
      livenessProbe:
        tcpSocket:
          port: 8080
      readinessProbe:
        tcpSocket:
          port: 8080
```

Adapted (not in the official docs): the `httpGet` key of `livenessProbe` is indented to the level of its sibling `initialDelaySeconds` so the YAML parses, and the empty `httpGet:` key is removed from `readinessProbe`, which keeps `tcpSocket`.

```yaml
tomcatServers:
- name: latest
  images:
  - name: tomcat-latest
    ports:
    - 8080
    probes:
      livenessProbe:
        httpGet:
          path: /healthz
          port: 8080
          httpHeaders:
          - name: Custom-Header
            value: Awesome
        initialDelaySeconds: 3
        periodSeconds: 3
      readinessProbe:
        tcpSocket:
          port: 8080
```

### Clustering (Tomcat 9 or later)

Kubernetes provider:

```xml
<Cluster className="org.apache.catalina.ha.tcp.SimpleTcpCluster">
<Channel className="org.apache.catalina.tribes.group.GroupChannel">
<Membership className="org.apache.catalina.tribes.membership.cloud.CloudMembershipService" membershipProviderClassName="org.apache.catalina.tribes.membership.cloud.KubernetesMembershipProvider"/>
</Channel>
</Cluster>
```

DNS provider:

```xml
<Cluster className="org.apache.catalina.ha.tcp.SimpleTcpCluster">
<Channel className="org.apache.catalina.tribes.group.GroupChannel">
<Membership className="org.apache.catalina.tribes.membership.cloud.CloudMembershipService" membershipProviderClassName="org.apache.catalina.tribes.membership.cloud.DNSMembershipProvider"/>
</Channel>
</Cluster>
```

`jvmRoute` based on the pod name:

```text
<Engine name="Catalina" defaultHost="localhost" jvmRoute="${HOSTNAME}">
```

### Replace a reverse proxy with an Ingress

The Tomcat Kubernetes Service must be `type: NodePort`.

```yaml
apiVersion: networking.k8s.io/v1
kind: Ingress
metadata:
  name: my-tomcat-ingress
spec:
  rules:
  - host: APP_DOMAIN
    http:
      paths:
      - pathType: ImplementationSpecific
        backend:
          service:
            name: my-tomcat-service
            port:
              name: my-tomcat-port
```

## Options / Props

| Item | Description |
|------|-------------|
| Memory `limit` | Recommended 200% of `Xmx`; `requests` recommended 150% of `Xmx` |
| Generated JVM flags | `-XX:MaxRAMPercentage=50.0 -XX:InitialRAMPercentage=50.0 -XX:+UseContainerSupport` (initial and maximum heap are 50% of the limit) |
| `-Xmx` / `-Xms` | `-Xmx` overwrites `-XX:MaxRAMPercentage`; `-Xms` overwrites `-XX:InitialRAMPercentage`. If `catalinaOpts` contains `-Xms`, `InitialRAMPercentage`, `InitialRAMFraction` or `InitialHeapSize`, the `InitialRAMPercentage=50` variable is not set |
| Always excluded directories | `/bin`, `/lib`, `/temp`, `/logs`, `/work` (in addition to `excludeFiles`) |
| Probe mechanisms | Exactly one of `exec`, `grpc` (alpha), `httpGet` (status >= 200 and < 400), `tcpSocket`; default `tcpSocket` |
| Tomcat v8.5 | Clustering must be disabled: comment out `<Cluster ... />` in `server.xml` |
| Tomcat v9 or later | `Cluster` with a `CloudMembershipService` membership and the `KubernetesMembershipProvider` (Kubernetes provider) or `DNSMembershipProvider` (DNS provider) |
| Logging | `log4j v2`, `logback` and `log4j v1.x` residing in `CATALINA_HOME`; paths outside `CATALINA_HOME` are not supported; file appenders are converted to console appenders in an extra archive |

## Notes

- Source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/tomcat/tomcat-customizing-a-migration-plan (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Applies to Tomcat servers migrated with the `m2c` CLI (Linux VMs). Windows IIS, WebSphere, WordPress and generic Linux plans are separate pages.
- Permissive: `includeSensitiveData: true` uploads private keys and certificates (`sensitiveDataPaths`) to the artifacts repository and mounts them in the container. The sensitive paths are excluded by default; removing a path from `excludeFiles` puts the file in the container image.
- Corrected from the official docs: the original `livenessProbe` shows `httpGet:` indented 7 spaces and `initialDelaySeconds: 3` at 8 spaces under `livenessProbe:`. The `readinessProbe` had an empty `httpGet:` above `tcpSocket:`; the source says each probe must define exactly one mechanism, so the empty `httpGet:` is removed and `tcpSocket` is kept, as in the source's first probes example.
- Source inconsistency: the clustering list says "Tomcat v8.5 or above: Clustering must be disabled on Tomcat version 8.5" and then "Tomcat v9 or above" can enable `Cluster`. Cloud environments do not support multicast (`SimpleTcpListener` uses multicast heartbeat messages).
- The source also shows the generated Dockerfile output (`FROM tomcat:8.5-jdk11-openjdk`, `ENV CATALINA_OPTS=...`, `setenv.sh` handling). `setenv.sh` content is not evaluated by Migrate to Containers or GKE, so put variables in `CATALINA_OPTS`. Omitted from fences.
- Proxy guidance: remove `proxyName` and `proxyPort` from the `Connector` to disable proxy configuration, migrate the proxy VM, use an Ingress, or use Cloud Service Mesh with Cloud Load Balancing (GKE Enterprise). For Java proxy settings, remove them from `setenv.sh` (or the file that keeps them) or point them to the new egress proxy.
- Corrected from the official docs: the clustering text says "you can enable the `Cluster` class using `KubernetesMembershipService`" (https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/tomcat/tomcat-customizing-a-migration-plan); its Kubernetes provider sample uses `className="org.apache.catalina.tribes.membership.cloud.CloudMembershipService"` with `membershipProviderClassName="org.apache.catalina.tribes.membership.cloud.KubernetesMembershipProvider"`, so the table names those classes.
- Corrected from the official docs: the source writes the Service type as `type: Nodeport`; the Kubernetes Service type is spelled `NodePort` (`type: NodePort` in https://docs.cloud.google.com/kubernetes-engine/docs/concepts/service, `gcp-gke`).
- Distance: `gcp-gke` covers Ingress, Cloud Service Mesh and GKE Enterprise; `gcp-load-balancing` covers Cloud Load Balancing.

## Related

- [linux-customizing-a-migration-plan.md](./linux-customizing-a-migration-plan.md)
- [websphere-customizing-a-migration.md](./websphere-customizing-a-migration.md)
