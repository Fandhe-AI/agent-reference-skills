---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-api-keys
---

# Authenticate with API keys (SAP SSF or Secret Manager)

For the few Google Cloud APIs that authenticate with API keys (for example Google Maps Platform), the on-premises or any cloud edition (v1.16) of ABAP SDK for Google Cloud can keep the key encrypted in SAP Secure Store and Forward (SSF) or in Secret Manager. Regardless of where the SAP system is hosted, API keys work as long as the target API supports them; check the API's own authentication documentation.

## Signature / Usage

### Create an API key

In the Google Cloud console go to **Credentials > Create Credentials > API key**. The key string looks like `AIzaSyDaGmWKa4JsXZ-HjGw7ISLn_3namBGewQe` and the SDK appends it to the HTTP request. By default API keys are unrestricted; the source recommends restricting each key to the APIs it may call ("Add API restrictions").

```bash
gcloud services api-keys create --key-id="my-key-id" \
    --api-target=service=bar.googleapis.com
```

### Option A: key stored in SAP SSF

The key is stored encrypted in table `/GOOG/APIKEY_BIN`; on each call it is read, decrypted and appended to the endpoint URI. The table cannot be viewed with standard tools (`SE16`, `SE16N`, `SE11`). The SSF application must be set up in every SAP system. SAP Cryptographic Library version 8.5 or later is required (see SAP Notes [1848999 - Central Note for CommonCryptoLib 8 (SAPCRYPTOLIB)](https://launchpad.support.sap.com/#/notes/1848999) and [397175 - SAP Cryptographic software - export control](https://launchpad.support.sap.com/#/notes/397175)); verify in `STRUST` with **Environment > Display SSF Version**.

1. `SE16`, table `SSFAPPLIC`, new entry `ZG_APK` (default name; another name is allowed if you set it in **Authorization Parameter 1**).
2. `SM30`, view `VSSFARGS`: create an entry for `ZG_APK` (`API Key Encryption for GCP`); parameters populate automatically.
3. `STRUST`: under node **SSF API Key Encryption for GCP** choose **Create**, algorithm `RSA`, keep defaults, save.
4. `/GOOG/SDK_IMG` (or `SPRO`) > **ABAP SDK for Google Cloud > Basic Settings > Configure API Key (Using SSF)**: enter the client key name and the API key, **Save**, **Execute** to store it.
5. Configure the client key (below), the RFC destinations (without them the SDK uses the default endpoints in each API client stub), and **Configure Service Mapping**.
6. To delete a key: the same screen, enter the client key name, select **Delete**, **Execute**.

| `SSFAPPLIC` field | Value |
|---|---|
| `APPLIC` | `ZG_APK` |
| `B_TOOLKIT`, `B_FORMAT`, `B_PAB`, `B_PROFID`, `B_PROFILE`, `B_DISTRIB` | Select the flag. |
| `B_HASHALG`, `B_ENCRALG`, `B_INCCERTS`, `B_DETACHED`, `B_ASKPWD` | Leave blank. |
| `DESCRIPT` | `API Key Encryption for GCP` |

### Option B: key stored in Secret Manager

Secret Manager gives central management, automated rotation policies, and CMEK and replication policy options. Enable the Secret Manager API, create a secret and store the key as the latest version; the SDK retrieves only the latest secret version by default.

1. Secret Manager APIs use tokens, so first set up a token-based client key for Secret Manager access (access token, JWT or WIF) and note its name.
2. Create a second client key for the secret (below).
3. Create RFC destinations and service mapping, for example:

| Name | Service Name | RFC Destination |
|---|---|---|
| **Google Cloud Key Name** | `addressvalidation:v1` | `ZGOOG_ADDRVALDN_V1` |

4. Validate retrieval: **Utilities > Validate API key retrieval (Using Secret Manager)**, enter the client key name, **Execute**. Then **Utilities > Validate Authentication Configuration** for both options.

### RFC destination authorization (both options)

Version 1.16 and later: dialog and background users who call Google Cloud APIs need authorization object `S_RFC_ADM` with `ACTVT = 03` (display) on each configured RFC destination.

## Options / Props

### Client key fields

| Field | SSF | Secret Manager |
|---|---|---|
| **Google Cloud Key Name** | For example `DEMO_API_KEY`. | For example `DEMO_API_KEY`. |
| **Google Cloud Service Account Name** | Leave blank. | Leave blank. |
| **Google Cloud Scope** | `https://www.googleapis.com/auth/cloud-platform` | Same. |
| **Project ID** | ID of the project that contains the target APIs. | Same. |
| **Command name** | Leave blank. | Leave blank. |
| **Authorization Class** | `/GOOG/CL_AUTH_API_KEY_SSF` | `/GOOG/CL_AUTH_API_KEY_SM` |
| **Token Caching** | Recommended after configuration and testing. | Same. |
| **Token Refresh Seconds** | Default `3500`. | Default `3500`. |
| **Authorization Parameter 1** | SSF application name, only if it differs from `ZG_APK`. | Name of the client key created for Secret Manager access, for example `CLIENT_KEY_SM`. |
| **Authorization Parameter 2** | Leave blank. | Name of the secret that holds the API key, for example `TEST_SECRET`. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-api-keys (on-premises or any cloud edition v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/services/api-keys/create (gcloud 593.0.0 help); `bar.googleapis.com` is the help's placeholder service. The source creates the key in the console; it also shows console click-paths for Secret Manager (omitted).
- Protection of the key: SSF stores it encrypted locally with the SAP Cryptographic Library; Secret Manager keeps it in a secret outside the SAP system. An unrestricted API key can be used against any API it is enabled for.
- Secret Manager and API key administration belong to `gcp-security` and `gcp-foundation`.
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (RFC destination authorization, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).

## Related

- [authentication-overview.md](./authentication-overview.md)
- [authentication-access-token.md](./authentication-access-token.md)
- [authentication-jwt.md](./authentication-jwt.md)
- [authentication-wif.md](./authentication-wif.md)
