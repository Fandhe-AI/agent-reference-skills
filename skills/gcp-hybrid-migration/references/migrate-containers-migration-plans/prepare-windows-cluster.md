---
source: https://docs.cloud.google.com/migrate/containers/docs/windows/prepare-windows-cluster
---

# Prepare a Windows cluster for deployment

Prepare the GKE Windows cluster that hosts a migrated Windows IIS container: registry, gMSA, SSL, logging, ACLs, the .NET Global Assembly Cache and COM object registration. Prerequisites: the migration is complete with generated artifacts, the Windows cluster exists (see the GKE page on creating a Windows cluster), and `kubectl` is set up and connected to it.

## Signature / Usage

### Choose a Docker registry

Use Artifact Registry (recommended, in the same project as the deployment cluster; GKE can access it by default) or any Docker registry that supports basic authentication. For a private registry see https://kubernetes.io/docs/tasks/configure-pod-container/pull-image-private-registry/.

### Use HTTP bindings behind an HTTPS front end (recommended)

Set `protocol` to `http` in the site binding and use Cloud Load Balancing, Ingress or Cloud Service Mesh as the HTTPS front end. Only HTTP and HTTPS are allowed in `protocol`; others are skipped.

Adapted (not in the official docs): `bindings` and `name` are moved from inside the `virtualdirectories` entry to the site level, as in the plan structure on the Windows migration plan page.

```yaml
sites:
  site:
  - applications:
    - path: /
      virtualdirectories:
        - path: /
          physicalpath: '%SystemDrive%\inetpub\wwwroot'
    bindings:
    - port: 8080
      protocol: http
    name: Default Web Site
```

### Store SSL certificates as Kubernetes secrets (not recommended)

1. Create a PFX file with the certificate and password.
2. Create a configuration YAML file that defines site access:

```yaml
sites:
 - sitename: "sitename"
   sslport: 443
   pfxpath: c:\sslconfig\pfx
   password: "password"
   thumbprint: "3e858d0551fc0536f52d411dad92b680a4fad4da"
```

Get the SHA-1 thumbprint of the PFX file:

```text
Get-PfxCertificate -FilePath "path to pfx"
```

3. Create the Kubernetes secret:

```bash
kubectl create secret generic secret-name --from-file=pfx=path-to-pfx --from-file=config=path-to-config
```

4. Create the volume and volume mount in the deployment of the image.

Adapted (not in the official docs): `spec:` and everything below it are dedented by one space so that `spec` is a top-level key of the Pod rather than a key under `metadata`.

```yaml
apiVersion: v1
kind: Pod
metadata:
 name: iis-pod
 labels:
   app: iis-server-simple
spec:
   nodeSelector:
     kubernetes.io/os: windows
   containers:
   - name: iis-server
     image: your-image-url
     volumeMounts:
     - name: ssl-secret
       mountPath: c:\sslconfig
     env:
     - name: M4A_CERT_YAML
       value: c:\sslconfig\config
   volumes:
   - name: ssl-secret
     secret:
       secretName: secret-name
```

## Options / Props

| Item | Description |
|------|-------------|
| `sitename` | Site configured to use SSL; `sites` can contain multiple entries |
| `sslport` | Port for SSL connections (typically 443) |
| `pfxpath` | Path to the PFX file; configure it in the pod's `volumeMounts` |
| `password` | Password of the PFX file |
| `thumbprint` | SHA-1 thumbprint of the PFX file |
| `mountPath` | Same path as `pfxpath` |
| `M4A_CERT_YAML` | Environment variable with the full path to the configuration YAML file |

## Notes

- Source: https://docs.cloud.google.com/migrate/containers/docs/windows/prepare-windows-cluster (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the sites sample nests `bindings:` and `name:` inside the `virtualdirectories` entry; the migration plan structure on the Windows migration plan page of this category (windows-customizing-a-migration-plan.md) places them at the site level, so the sample here follows that structure.
- Corrected from the official docs: the Pod sample shows `spec:` indented one space inside `metadata:` (`    spec:` below `    name: iis-pod`). This correction is not backed by a verification source; it is a repair of the indentation only.
- Credentials: "We don't recommended storing SSL certificates as Kubernetes secrets as this might cause security issues." The configuration file holds the PFX `password` in plain text; do not store certificate private keys inside a container image because they are accessible to anyone reading the image. Try in a disposable project first.
- SSL options: by default an HTTPS binding gets a self-signed certificate generated on container initialization and regenerated every run (testing only, not production); recommended is an HTTPS front end; or Kubernetes secrets.
- gMSA: containers are not domain-joined but cluster nodes can be. Migrate to Containers discovers IIS application pool configuration and recommends gMSA in the plan; built-in accounts (`ApplicationPoolIdentity`, `NetworkService`, `LocalSystem`, `LocalService`) keep their configuration. To support gMSA, edit the plan (`enablegmsa`), configure Active Directory for VMs to automatically join the domain, and configure gMSA for Windows Pods and containers. Active Directory limits computer names to 15 characters, which can conflict with node names (see the GKE "Using gMSA" page).
- Logging: LogMonitor extracts logs; IIS logging and Application / System event logs are forwarded to Cloud Logging. Edit `LogMonitorConfig.json` in the `m4a` directory of the expanded `artifacts.zip`.
- ACLs: `set_acls.bat` (run by `docker build`) sets ACLs with `icacls` for the `IUSR` account and `IIS_IUSRS` group; edit it to add or remove permissions. The .NET GAC assemblies are copied to `m4a\gac` and installed by `install_gac.ps1`; delete assemblies from `m4a\gac` to remove them. COM object DLLs are registered automatically; .NET COM objects are not supported.
- Distance: `gcp-gke` covers Windows clusters and Ingress; `gcp-load-balancing` covers Cloud Load Balancing; `gcp-foundation` covers IAM.

## Related

- [windows-customizing-a-migration-plan.md](./windows-customizing-a-migration-plan.md)
- [build-container-image.md](./build-container-image.md)
