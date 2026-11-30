---
source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/websphere/websphere-customizing-a-migration
---

# Customize migration plan for WebSphere workloads (Liberty and traditional)

Review and edit the `m2c` CLI migration plan (`ANALYSIS_OUTPUT_PATH/config.yaml`) of a WebSphere migration before you execute it. This page merges the `websphere-container` plugin plan (WebSphere Liberty, `webSphereApplicationServers`) and the deprecated `websphere-traditional` plugin plan (`applications`, `scannerOptions`), which the source says was supported only until December 2023 and is no longer available after that.

## Signature / Usage

### WebSphere Liberty plan structure

```yaml
# List of discovered WebSphere application servers and how to migrate their
# hosted applications to containers.
webSphereApplicationServers:
# The application server installation path.
- home: /opt/ibm/wlp
  applicationServerInfo:
    name: WebSphere Application Server
    profile: Liberty
    version: 23.0.0.4
    edition: Base
    # List of Java installations available to the application server.
    javaDevelopmentKits:
    - home: /opt/ibm/java
      vendor: IBM Corporation
      version:
        jdk: java version 1.8.0_361
        jre: Java(TM) SE Runtime Environment
        jvm: IBM J9 VM
  # List of hosted applications and how to migrate them to containers.
  applications:
  - path: /opt/ibm/wlp/usr/servers/defaultServer/apps/app.war
    # Application archives to be migrated into the target container.
    archives:
    - /opt/ibm/wlp/usr/servers/defaultServer/apps/app.war
    # Application configuration files to be migrated into the target container.
    configurations:
      serverXML: /opt/ibm/wlp/usr/servers/defaultServer/server.xml
      serverEnv:
      - /opt/ibm/wlp/usr/servers/defaultServer/server.env
      bootstrapProperties:
      - /opt/ibm/wlp/usr/servers/defaultServer/bootstrap.properties
      variableProperties:
      - /opt/ibm/wlp/usr/servers/defaultServer/variables/variable.properties
      jvmOptions:
      - /opt/ibm/wlp/usr/servers/defaultServer/jvm.options
    # Application resource files to be migrated into the target container.
    resources:
      locations:
      - /opt/ibm/wlp/usr/servers/defaultServer/resources/ports.xml
      libraries:
      - /opt/ibm/wlp/usr/servers/defaultServer/resources/postgresql.jar
      keystores:
      - /opt/ibm/wlp/output/defaultServer/resources/security/key.p12
      sharedResources:
        - /opt/ibm/wlp/usr/shared/resources/jdbc.jar
      additionalResources:
      - /opt/ibm/wlp/output/defaultServer/resources/mongodb.jar
    javaRuntime:
      se: SE8
      ee: EE7
      vendor: IBM Corporation
    targetJavaRuntime:
      se: SE8
      ee: EE7
      vendor: IBM Corporation
    targetApplicationServer:
      profile: Liberty
      version: 23.0.0.4
      edition: Base
    targetContainer:
      # The target container base image name.
      baseImage: ibmcom/websphere-liberty:full-java8-ibmjava-ubi
      # The application server installation path within the target container
      # base image.
      home: /opt/ibm/wlp
      # The application server default server name.
      server: defaultServer
      # The UID or name of the user configured within the target container
      # base image. Defaults to 1001 for Liberty profile.
      user: "1001"
      # The GID or name of the group configured within the target container
      # base image. Defaults to 0 for Liberty profile.
      group: "0"
      # Application ports to be exposed in Kubernetes artifacts.
      ports:
      - name: http-tcp-9080
        port: 9080
        protocol: TCP
      - name: https-tcp-9443
        port: 9443
        protocol: TCP
      # Specify whether discovered keystores are automatically converted to
      # Kubernetes secrets. Defaults to true.
      enableSecrets: true
```

### Exclude applications

Remove applications from the `applications` list.

```yaml
applications:
# Exclude app1.war:
# - path: app1.war
#  ...
- path: app2.war
```

### Control application files and keystores

Update `configurations` and `resources`. By default files under `keystores` are migrated to Kubernetes secrets; disable that to migrate them as is.

```yaml
applications:
- path: app.war
  resources:
    keystores:
    - key.p12
  targetContainer:
    # Do not migrate keystores to Kubernetes secrets:
    enableSecrets: false
```

### Control Kubernetes ports

```yaml
applications:
- path: app.war
  targetContainer:
    ports:
    # Exclude http-tcp-9080:
    # - name: http-tcp-9080
    #   port: 9080
    #   protocol: TCP
    # Include https-tcp-9443:
    - name: https-tcp-9443
      port: 9443
      protocol: TCP
```

### Target Java runtime, application server and container

```yaml
applications:
- path: app.war
  targetJavaRuntime:
    se: SE
    ee: EE
    vendor: VENDOR
```

```yaml
applications:
- path: app.war
  targetApplicationServer:
    profile: PROFILE
    version: VERSION
    edition: EDITION
```

```yaml
applications:
- path: app.war
  targetContainer:
    baseImage: BASE_IMAGE
    home: HOME
    server: SERVER
    user: USER
    group: GROUP
```

### WebSphere traditional (deprecated plugin)

Select applications by removing entries from `applications`:

```text
applications:
- appName: hello-world-servlet-ear
  httpEndpoints:
  - httpPort: 9080
    httpsPort: 9443
    id: defaulthttpendpoint
  image:
    name: hello-world-servlet-ear
  path: /opt/IBM/WebSphere/AppServer/profiles/AppSrv01/config/cells/m4a-twas-ndNode01Cell/applications/Hello-World-Servlet.ear
...
- appName: commons-ejb-ear-provided-ear
  httpEndpoints:
  - httpPort: 9080
    httpsPort: 9443
    id: defaulthttpendpoint
  image:
    name: commons-ejb-ear-provided-ear
  path: /opt/IBM/WebSphere/AppServer/profiles/AppSrv01/config/cells/m4a-twas-ndNode01Cell/applications/commons-ejb-ear-provided.ear
  sharedLibraries:
  - /opt/IBM/WebSphere/AppServer/sharedJars/commons-io-2.8.0.jar
```

`scannerOptions` are the arguments passed to the IBM WebSphere Application Server Migration Toolkit for Application Binaries (https://www.ibm.com/support/pages/migration-toolkit-application-binaries):

```yaml
scannerOptions:
  # Setting 'includeSensitiveData: true' will upload sensitive data, if exists, such as private keys, to the artifacts repository
  includeSensitiveData: false
  sourceAppServer: was90
```

## Options / Props

| Field (Liberty plan) | Allowed values / default |
|----------------------|--------------------------|
| `targetJavaRuntime.se` | `SE8`, `SE11`, `SE17` |
| `targetJavaRuntime.ee` | `EE7`, `EE8`, `EE9`, `EE10` (Java EE or Jakarta EE) |
| `targetJavaRuntime.vendor` | `IBM Corporation`, `Oracle Corporation` |
| `targetApplicationServer.profile` | `Liberty`, `Traditional` |
| `targetApplicationServer.edition` | `Base`, `Core`, `Open`, `ND` |
| `targetContainer.user` | UID or name; defaults to `1001` for the Liberty profile |
| `targetContainer.group` | GID or name; defaults to `0` for the Liberty profile |
| `targetContainer.enableSecrets` | Defaults to `true` (keystores converted to Kubernetes secrets) |

## Notes

- Source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/websphere/websphere-customizing-a-migration (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/migrate/containers/docs/m2c-cli/websphere-traditional/websphere-traditional-customizing-a-migration (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Deprecated: "The `websphere-traditional` plugin is now deprecated. For existing customers, this plugin is still supported till December 2023, after which it will no longer be available. If you're new to WebSphere workload modernization, then use the `websphere-container` plugin with the Migrate to Containers CLI instead."
- Permissive: with `includeSensitiveData: true` (traditional plan) sensitive artifacts such as private keys are uploaded to the user repository; on `liberty` and `openliberty` they are stored in a secret file artifact used when building the app container. `enableSecrets: false` migrates keystores as is instead of as Kubernetes secrets.
- Source inconsistency: the target application server instructions use `PROFILE`, `VERSION`, `EDITION` in the sample but describe `TARGET_VERSION` and `TARGET_EDITION` in the replacement list.
- The `webSphereApplicationServers` plan structure and the `targetContainer` fields are copied as the source writes them; image names and versions are samples.
- Distance: `gcp-gke` covers deploying the generated artifacts; application-server-specific docs are IBM's.

## Related

- [tomcat-customizing-a-migration-plan.md](./tomcat-customizing-a-migration-plan.md)
- [linux-customizing-a-migration-plan.md](./linux-customizing-a-migration-plan.md)
