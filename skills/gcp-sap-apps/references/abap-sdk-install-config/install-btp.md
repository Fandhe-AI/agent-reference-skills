---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/install-config
---

# Install and set up the SAP BTP edition

Install and configure the SAP BTP edition (v1.1) of ABAP SDK for Google Cloud in the SAP BTP, ABAP environment. The SDK is deployed as the product `/GOOG/ABAP_SDK` through the SAP BTP Landscape Portal; configuration is done with Fiori apps instead of SAP GUI transactions.

## Signature / Usage

### Upload the Google certificates

Upload the Google certificates into the **Maintain Certificate Trust List** app of your ABAP environment. You need the business catalog `SAP_CORE_BC_SEC` (included in the predefined business role `SAP_BR_ADMINISTRATOR`).

1. Download **GTS Root R1** and **GTS CA 1C3** from the Google Trust Services repository (https://pki.goog/repository/).
2. In the SAP BTP cockpit select your subaccount, **Instances and Subscriptions > Instances**, open your ABAP instance, then **All spaces > Administration > Security > Maintain Certificate Trust List**, **Add**, select the certificates and **Upload**.

### Install through the Landscape Portal

1. Get the product registered in your Landscape Portal: under component **BC-CP-ABA** open a medium priority case with SAP (through SAP for Me or the Landscape Portal) with this description, then provide other details and submit:

```text
We would like the following product registered to our Landscape Portal:
* Product: /GOOG/ABAP_SDK
* Publisher: Google
```

   Registration can take up to 3 business days; if the SDK is still not registered after that, contact Cloud Customer Care.
2. In the Landscape Portal **Deploy** app select **Product** `/GOOG/ABAP_SDK`, **Target version** `1.1.0`, the ABAP instance under **Available systems**, then **Deploy**. **Product Version Deployment Status** shows completion.

### Give users access to the SDK Fiori apps

From version 1.1 the SDK ships Fiori apps for configuration and application logging, a predefined space `/GOOG/SDK_CONFIG_SPACE` and a predefined page `/GOOG/SDK_CONFIG_PAGE`. Add the SDK business catalogs to users' business roles with the business role templates (you need business catalog `SAP_CORE_BC_SEC`).

1. **Maintain Business Roles** app > **Create from template**: **Template** `/GOOG/BRT_SDK`, a new business role ID and description, **Use Predefined Spaces** selected.
2. Under **Access categories**, set **Read, Write, Value Help** to **Unrestricted**. On **Business Users**, **Edit** and **Add** the users; **Save**.
3. For view-only users, repeat with template `/GOOG/BRT_SDK_DISPLAY` and **Read, Write, Value Help** set to **No access**.

### Configure logging

Set a default log configuration so the SDK logs messages to SAP application logs. The SDK ships log object `/GOOG/LOG_OBJECT` and subobject `/GOOG/LOG_SUBOBJECT`. In the **Google SDK: Application Log Configuration** app: **Create**; **Log config type** `OBJ_SUBOBJ`, **Object** `/GOOG/LOG_OBJECT`, **Subobject** `/GOOG/LOG_SUBOBJECT`; **Continue**; enter **Retention days**, **Log level** (`I`: Information, Warnings and Errors; `W`: Warnings and Errors; `E`: Errors Only; the source recommends `I`), **End at** (default `9999/12/31`) and **Is default**; **Create**. To disable a configuration, open it in the app, **Edit**, set **End At** to a past date and **Save**. View logs in **Google SDK: Application Logs Display**.

### Configure authentication

Use `authentication-btp.md` in the authentication category.

## Options / Props

### Business role templates and Fiori apps

| Business role template | App name | Description |
|---|---|---|
| `/GOOG/BRT_SDK` | **Google SDK: Main Configuration** | Configure authentication to securely connect with Google Cloud APIs. |
| `/GOOG/BRT_SDK` | **Google SDK: Application Log Configurations** | Configure logging of errors, warnings and info messages into SAP application logs. |
| `/GOOG/BRT_SDK` | **Google SDK: Application Logs Display** | View the SDK application logs. |
| `/GOOG/BRT_SDK` | **Vertex AI SDK: Configure Model Gen Parameters** | Configure model generation parameters. |
| `/GOOG/BRT_SDK` | **Vertex AI SDK: Vector Search Configuration** | Configure Vector Search parameters. |
| `/GOOG/BRT_SDK_DISPLAY` | **Google SDK: Display Main Configuration** | View the SDK configurations. |
| `/GOOG/BRT_SDK_DISPLAY` | **Google SDK: Display Log Configuration** | View the application log configurations. |
| `/GOOG/BRT_SDK_DISPLAY` | **Google SDK: Application Logs Display** | View the SDK application logs. |
| `/GOOG/BRT_SDK_DISPLAY` | **Vertex AI SDK: Display Model Gen Parameters** | View the model generation parameters. |
| `/GOOG/BRT_SDK_DISPLAY` | **Vertex AI SDK: Display Vector Search Config** | View the Vector Search parameter configuration. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/btp/latest/install-config (SAP BTP edition v1.1; retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0).
- The fenced case description is the source's own indented block. The source also shows console click-paths and screenshots (omitted).
- The need to submit a case to SAP to obtain the SDK is, per the source, "only a temporary approach until a permanent distribution mechanism is established".
- The source names the Agent Platform SDK for ABAP apps "Vertex AI SDK: ..." in the app name column; copied as written.
- **Unrestricted** access in the first role template lets users read, write and use value help; limit it to SDK administrators and developers and use `/GOOG/BRT_SDK_DISPLAY` for view-only users.
- Usage metrics, licensing and support lifecycle for this edition are summarized in `install-config-prerequisites.md`; custom endpoints in `config-endpoints-and-service-map.md`.

## Related

- [install-config-prerequisites.md](./install-config-prerequisites.md)
- [config-endpoints-and-service-map.md](./config-endpoints-and-service-map.md)
- [troubleshooting-btp.md](./troubleshooting-btp.md)
