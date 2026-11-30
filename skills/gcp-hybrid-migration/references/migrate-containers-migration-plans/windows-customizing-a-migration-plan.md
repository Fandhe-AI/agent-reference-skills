---
source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/windows/windows-customizing-a-migration-plan
---

# Customize migration plan for Windows IIS services

Review and edit the `m2c` CLI migration plan of a Windows IIS migration before you execute it. The plan has a `globalSettings` section (`globalIis`, `image`, `target`, `msvcRuntimes`, `pathEnvVarAdditionalEntries`), an `images` list (one output image each, with its own `Dockerfile` and `deployment_spec.yaml` in the artifacts zip) and a `version` field. Windows IIS only; Linux, Tomcat, WebSphere and WordPress have their own pages.

## Signature / Usage

### Runtimes and PATH

Migrate to Containers detects Microsoft Visual C++ Runtimes on the source VM. Possible values (the 2015 runtime also supports 2017, 2019 and 2022):

```yaml
msvcRuntimes:
    - MSVC2012_x64
    - MSVC2013_x64
    - MSVC2015_x64
    - MSVC2012_x86
    - MSVC2013_x86
    - MSVC2015_x86
```

```yaml
pathEnvVarAdditionalEntries:
  - "C:\\myDllsFolder"
  - "C:\\ProgramData\\SomeSoftware"
```

### Health probes

Probes are disabled by default; set `enabled` to `true`. The default `exec` probes run the PowerShell script `probe.ps1`, which calls the IIS `appcmd` tool to check the IIS sites.

Adapted (not in the official docs): `images:` is written as a list item (`- name:`) with `probes` nested under it, as in the source's plan structure, so the YAML parses.

```yaml
images:
- name: IMAGE_NAME
  probes:
    enabled: false
    livenessProbe:
        probehandler:
            exec:
                command:
                    - powershell.exe
                    - C:\m4a\probe.ps1
        initialdelayseconds: 0
        timeoutseconds: 1
        periodseconds: 10
        successthreshold: 1
        failurethreshold: 3
        terminationgraceperiodseconds: null
    readinessProbe:
        probehandler:
            exec:
                command:
                    - powershell.exe
                    - C:\m4a\probe.ps1
        initialdelayseconds: 0
        timeoutseconds: 1
        periodseconds: 10
        successthreshold: 1
        failurethreshold: 3
        terminationgraceperiodseconds: null
```

### Additional services and files (`windowsServices`, `useractions`)

The first sample below writes `globalIIS:` and a registry entry as `- key:`, while the plan structure and the connection string samples write `globalIis:` and the second sample writes `- path: KEY`. YAML keys are case-sensitive and the sources do not say which form `m2c` reads; keep the key names that your generated plan uses (see Notes).

```text
version: v1
globalSettings:
    target:
       ...
    globalIIS:
    ...
images:
  - name: migrated-image-zgwb2
    workloads:
    sites:
      site:
        - applications:
          ...
          bindings:
          - port: 80
            protocol: http
          name: Default Web Site
          ...
    windowsServices:
    - MyService
    useractions:
      files:
        - source: C:\Program Files\MyService
          target: C:\Program Files\MyService
      registry:
        currentcontrolset:
          - key: services\MyService
```

```text
useractions:
  files:
  - source: DRIVE:\FOLDER-OR-FILE-PATH
    target: DRIVE:\FOLDER-OR-FILE-PATH
  - source: C:\myfolder
    target: C:\myfolder
  - source: D:\myfile
    target: D:\myfile
  - source: D:\myfile
    target: C:\myfile
  ...
  registry:
    currentcontrolset:
    - path: KEY
    ...
    software:
    - path: KEY
    ...
```

### Sites: use HTTP behind Cloud Load Balancing, Ingress or Cloud Service Mesh

Set `protocol` to `http` to let a front end handle SSL. Only HTTP and HTTPS are allowed; other protocols are skipped.

Adapted (not in the official docs): `bindings` and `name` are moved from inside the `virtualdirectories` entry to the site level, where the source's plan structure places them.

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

### Application pool identity

Adapted (not in the official docs): `identitytype="NetworkService"` is written as `identitytype: NetworkService`, the YAML form used elsewhere on the page.

```yaml
migrationPlan:
    applications:
      iis:
        applicationhost:
          apppools:
          - name: DefaultAppPool
            # Allowed values include: ApplicationPoolIdentity (default), NetworkService, LocalSystem, LocalService
            identitytype: NetworkService
          - managedruntimeversion: v4.0
            name: .NET v4.5 Classic
          - managedruntimeversion: v4.0
            name: .NET v4.5
```

For `NetworkService` the generated Dockerfile directive is:

```text
RUN c:\windows\system32\inetsrv\appcmd.exe set apppool \"DefaultAppPool\" \"/-processModel.identityType:NetworkService\";
```

### gMSA

```text
migrationPlan:
    applications:
      iis:
        # Allowed values include: auto (default), all
        enablegmsa: auto|all
```

### Connection strings

Site scope and global scope:

```text
sites:
  site:
    # Add the site connection strings here.
    connectionstrings:
    - name: connectionname1
      providername: System.Data.SqlClient
      connectionstring: Database=connectedDB1;Password=Welcome1;User=admin;
    - name: connectionname2
      providername: System.Data.OleDb
      connectionstring: Database=connectedDB2;Password=Welcome2;User=admin;
  - applications:
    - path: /
      virtualdirectories:
      ...
```

```text
globalIis:
  enablegmsa: auto
  connectionStrings:
  connectionstring:
    - name: connectionname3
      providername: System.Data.SqlClient
      connectionstring: Database=connectedDB3;Password=Welcome3;User=admin;
  applicationhost:
      ...
```

### Security (authentication and authorization)

```text
globalIis:
    security:
      authentication:
        windowsAuthentication:
          providers:
          - NTLM
      authorization:
        - add:
          user:John
          access:
          role:
         - remove:
              user:Jane
              access: GET
              role: 
            ...
```

## Options / Props

| Item | Description |
|------|-------------|
| `globalSettings.image.extraFeatures` | Windows features to install on the pods; not all Windows features can be installed on Windows containers, so manual edits can cause build errors |
| `globalSettings.target` | Base Windows image (for example 1909); rarely edited |
| `apppools[].identitytype` | `ApplicationPoolIdentity` (default), `NetworkService`, `LocalSystem`, `LocalService` |
| `enablegmsa` | `auto` (default): convert to gMSA if the current configuration is not allowed; `all`: always convert to gMSA and treat `identitytype` as `NetworkService` |
| `providername` | `System.Data.SqlClient`, `System.Data.OleDb`, `System.Data.Odbc`, `System.Data.OracleClient` |
| `registry` paths | Keys under `HKEY_LOCAL_MACHINE\System\CurrentControlSet` (`currentcontrolset`) or `HKEY_LOCAL_MACHINE\Software` (`software`) |
| Access types (authorization) | HTTP verbs POST, GET, PUT, PATCH, DELETE |
| Probe types | Liveness, readiness and startup probes (probe v1 core) |

## Notes

- Source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/windows/windows-customizing-a-migration-plan (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Corrected from the official docs: the probes sample starts with `images:` then `name: IMAGE_NAME` at column 0 followed by an indented `probes:`; the sites sample places `bindings:` / `name: Default Web Site` inside the `virtualdirectories` entry while the plan structure puts them in the site; the apppool sample writes `identitytype="NetworkService"`.
- Source inconsistency: the apppools and gMSA samples use a `migrationPlan: applications: iis:` layout, while the plan structure lists `globalSettings: globalIis:`. The Dockerfile directive is shown as written, with `\"` escapes. Whether the `connectionStrings`, `security` and `windowsServices` samples are valid as written is not stated; they are kept verbatim as `text`.
- Source inconsistency: the services sample writes `globalIIS:` while the plan structure (`globalSettings: globalIis:`) and the connection string sample write `globalIis:`; its registry entry is `- key: services\MyService`, while the `useractions` sample writes `- path: KEY`. Both samples are kept as written.
- Source inconsistency: for `providername` the source says "only supports a value of `System.Data.SqlClient`" and then lists four providers.
- Credentials: the connection string samples embed example passwords (`Welcome1`, `Welcome2`, `Welcome3`); the source shows no protection mechanism. Detected connection strings are copied from the source VM into the plan; ones in encrypted `applicationhost.config` sections are not detected. External dependencies (files, Windows users, data sources) must be handled manually, and Windows users require editing the Dockerfile.
- Permissive: the authorization sample is an example only; Windows authentication verifies Active Directory users and needs the Windows authentication feature in the `image` section.
- By default only the virtual directories of the sites in the image are copied; add other files and registry values under `useractions`. Windows containers run and monitor a single IIS service; extra services go in `windowsServices` with their binaries in `useractions`.
- The source also shows the full migration plan structure as an indented listing; it is summarized in the summary and tables above.
- Distance: `gcp-load-balancing` covers Cloud Load Balancing; `gcp-gke` covers Ingress and Cloud Service Mesh.

## Related

- [prepare-windows-cluster.md](./prepare-windows-cluster.md)
- [build-container-image.md](./build-container-image.md)
