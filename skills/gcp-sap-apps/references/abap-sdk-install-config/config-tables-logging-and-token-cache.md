---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config
---

# SDK configuration tables, application logging, token caching, Role Finder and advanced settings

Configuration reference for the on-premises or any cloud edition (v1.15): the tables `/GOOG/CLIENT_KEY`, `/GOOG/SERVIC_MAP` and `/GOOG/LOG_CONFIG`, application logging, token caching, the Role Finder utility and the system-level parameters in `/GOOG/SDK_PARAM`. All screens open from `/GOOG/SDK_IMG` (or `SPRO` > **SAP Reference IMG**) > **ABAP SDK for Google Cloud**. BTP logging is covered in `install-btp.md`.

## Signature / Usage

### Application logging

The SDK has an embedded logging framework that writes SAP application logs; the log object `ZGOOG` and subobject `ZABAP_SDK` ship with the transports as defaults. View logs with `SLG1` (see `troubleshooting-on-premises-or-any-cloud.md`).

- Configure the shipped object: **Basic Settings > Configure Logging Framework** > **New Entries**, **Object** `ZGOOG`, **Subobject** `ZABAP_SDK`, **Log Level**, **Retention**, **End At** and **Is Default**.
- Add your own: same screen with your object and subobject names. Only one configuration may be the default: clear **Is Default** on the current default, then select it on the new entry. A non-default custom object can still be used by passing the log object and subobject when you instantiate the API client stubs.
- Disable a configuration: set **End At** to a past date.

### Token caching

For high call volume, enable **Token Caching** in the client key so an access token or API key is reused until it expires or is revoked, reducing HTTP calls. Tokens are cached in the Shared Memory of the application server for **Token Refresh Seconds**; if that is blank or `0`, the value of parameter `CMD_SECS_DEFLT` in the advanced settings applies. After you change the roles of the service account, the new token appears only after the cached one expires; to clear it use **Utilities > Clear Cache** and select **Clear shared memory area** (entire cache) or **Clear instance from memory** (one instance, specify its name), then run the report.

### Role Finder

To apply least privilege, find the IAM roles for an API: **Utilities > Fetch API Relevant Roles** (or transaction `/GOOG/ROLE_FINDER`), enter a valid client key and the **Google Service Name**, optionally select **Full Details** to show the permissions inside each role, and **Execute**.

The Role Finder returns the roles for one API (the **Google Service Name** you enter). The gcloud command below is not a replacement: it lists every role grantable on the project, across all services.

```bash
gcloud iam list-grantable-roles \
    //cloudresourcemanager.googleapis.com/projects/PROJECT_ID
```

### Advanced settings

Optional; override SDK defaults at system level for all SDK components in table `/GOOG/SDK_PARAM`: **Basic Settings > Configure Parameters** > **New Entries**, enter **Parameter Name** and **Parameter Value**, save. Change them only after analyzing the impact on SDK performance; you are responsible for avoiding failures and performance issues.

## Options / Props

### Table `/GOOG/CLIENT_KEY` (Configure Client Key)

| Field | Data type | Length | Description |
|---|---|---|---|
| **Google Cloud Key Name** | CHAR | 20 | Name of the client key configuration, for example `CLIENT_KEY_API_KEY`. |
| **Google Cloud Service Account Name** | CHAR | 255 | Service account in email address format. |
| **Google Cloud Scope** | CHAR | 255 | API access scope `https://www.googleapis.com/auth/cloud-platform` (corresponds to "Allow full access to all Cloud APIs" on the host VM). |
| **Project ID** | CHAR | 255 | ID of the project that contains the target APIs. |
| **Command Name** | CHAR | 18 | OS command name; generally blank. |
| **Authorization Class** | CHAR | 30 | Authorization class used to communicate with Google Cloud. |
| **Token Caching** | CHAR | 1 | Whether retrieved access tokens are cached; enable after you finish configuring and testing. |
| **Token Refresh Seconds** | INT4 | 10 | Seconds before an access token expires and is refreshed. `1` to `3599` overrides the default `3500`; `0` uses the default. |
| **Authorization Parameter 1** | CHAR | 255 | Extra parameter for specific situations; generally blank. |
| **Authorization Parameter 2** | CHAR | 255 | Extra parameter for specific situations; generally blank. |

### Table `/GOOG/LOG_CONFIG` (Configure Logging Framework)

| Field | Description |
|---|---|
| **Object** | Log object name. |
| **Subobject** | Log subobject name. |
| **Log Level** | Minimum level: `I` Information, Warnings, and Errors; `W` Warnings and Errors; `E` Errors Only. The source recommends `I`. |
| **Retention** | Days logs are retained; afterwards logs can be considered for deletion with transaction `SLG2`. |
| **End At** | End date of the configuration; default `9999/12/31`. |
| **Is Default** | Marks the default log configuration. |
| **Changed by** / **Changed on** / **Changed at** | User, date and time of the last change. |

### Advanced settings parameters (table `/GOOG/SDK_PARAM`)

| Parameter name | Description | Default value | Valid value |
|---|---|---|---|
| `CMD_SECS_DEFLT` | If token caching is enabled, the duration in seconds after which a cached token expires. | 3500 | 1 to 3599 |

The service mapping table `/GOOG/SERVIC_MAP` is described in `config-endpoints-and-service-map.md`.

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (v1.15; retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/iam/list-grantable-roles (gcloud 593.0.0 help); it lists all IAM roles grantable on a project; it does not replace the SDK's Role Finder (an ABAP utility that works per API). The source shows only the SAP GUI path. The source also shows console click-paths and screenshots (omitted).
- Clearing the shared memory cache removes every cached token on the application server; later calls retrieve new tokens.
- In the BTP edition logging is configured with the **Google SDK: Application Log Configuration** app and the object `/GOOG/LOG_OBJECT` / subobject `/GOOG/LOG_SUBOBJECT` (see `install-btp.md`).
- IAM role names and permissions belong to `gcp-foundation`.

## Related

- [config-endpoints-and-service-map.md](./config-endpoints-and-service-map.md)
- [install-on-premises-or-any-cloud.md](./install-on-premises-or-any-cloud.md)
- [troubleshooting-on-premises-or-any-cloud.md](./troubleshooting-on-premises-or-any-cloud.md)
