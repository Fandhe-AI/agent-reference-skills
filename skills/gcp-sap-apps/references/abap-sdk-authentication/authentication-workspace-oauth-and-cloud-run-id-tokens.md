---
source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-oauth-client-credentials
---

# OAuth 2.0 client credentials for Google Workspace APIs and ID tokens for Cloud Run functions

Two authentication methods for APIs that need something other than the standard access token (on-premises or any cloud edition v1.16): OAuth 2.0 client credentials, which retrieve a token in the context of an end user for Google Workspace APIs such as Google Sheets (any hosting, as long as the SAP system supports OAuth 2.0), and ID tokens, which Cloud Run functions require to invoke their HTTP endpoints. For the other methods see `authentication-overview.md`.

## Signature / Usage

### OAuth 2.0 client credentials (Google Workspace APIs)

The SDK ships the OAuth 2.0 service provider type `/GOOG/ABAP_SDK` (for your client profile), the authentication class `/GOOG/CL_OAUTH_GOOGLE` (for the client key), and BAdI implementations that pre-populate Google-specific OAuth parameters (endpoints and parameter settings). The transport for this method must be imported after the core SDK transport (see the install category).

Google Cloud console:

1. **APIs & Services > OAuth consent screen**: user type **External**, **Create**; fill **App name**, **User support email**, **Authorized domains**, **Developer contact information**; **Save and Continue**.
2. **APIs & Services > Credentials > Create Credentials > OAuth client ID**: **Application type** **Web application**; add the **Authorized redirect URI** (your SAP redirection URI, from the OAuth 2.0 settings in transaction `SICF`); note the **Client ID** and **Client secret**.

SAP landscape:

1. **OAuth 2.0 client profile**: `SE80` > select **Development Object** > create **Others > OAuth 2.0 Client Profile** in your namespace, **Type** `/GOOG/ABAP_SDK`, add the scopes you need ("OAuth 2.0 Scopes for Google APIs"), and include the profile in a transport request. The sample profile `/GOOG/OAUTH_PROFILE_SAMPLE` carries scopes for commonly used Workspace APIs such as Drive and Sheets.
2. **OAuth 2.0 client** (SAP administrator, once per SAP system: development, test and production): `OA2C_CONFIG` > **Create**; select the client profile, enter a configuration name and the Client ID; on **Administration**, **General Setting** enter the client secret; fill **Access Settings** proxy host, port, user and password if a proxy routes outbound traffic; **Save**.
3. **Client key**: `/GOOG/SDK_IMG` (or `SPRO`) > **Configure Client Key** (table below).
4. **Request tokens** (every end user, once per SAP system; repeat after the scopes change): `OA2C_GRANT` > select the client ID > **Request OAuth 2.0 Tokens** > sign in with Google and **Allow**. A green **Access Status** means access is allowed per the profile.
5. Validate with **Utilities > Validate Authentication Configuration**.

Multiple Google Cloud projects: create the consent screen and client ID credentials in every project; create the client profile once and configure an OAuth 2.0 client per client ID with a unique configuration name. When one profile serves more than one client ID, give each client key its own configuration name in **Authorization Parameter 2**.

### ID tokens (Cloud Run functions)

You invoke Cloud Run functions through the SDK class `/GOOG/CL_CLOUDFUNC_INVOKER`: the function's name and location are used to get its HTTP endpoint, which is then invoked with an ID token.

1. Enable the IAM Service Account Credentials API and the Cloud Functions API.
2. Create a service account to get function details with `Service Account Token Creator` and `Cloud Functions Viewer`.
3. Create another service account to invoke functions: for 1st gen functions grant `Cloud Functions Invoker`; for 2nd gen functions grant `Cloud Run Invoker`.
4. Set up token-based authentication for the Cloud Run functions API with a client key for the first service account: on a Compute Engine VM use `authentication-access-token.md`; for SAP RISE or systems outside Google Cloud use `authentication-jwt.md` or `authentication-wif.md`.
5. Configure a client key for invoking functions with the second service account (table below).

```bash
gcloud functions add-invoker-policy-binding FUNCTION-1 \
    --member=MEMBER-1
```

### RFC destination authorization (both methods)

Version 1.16 and later: dialog and background users who call Google Cloud APIs need authorization object `S_RFC_ADM` with `ACTVT = 03` (display) on each configured RFC destination.

## Options / Props

### Client key: OAuth 2.0 client credentials

| Field | Value |
|---|---|
| **Google Cloud Key Name** | Name of the client key configuration. |
| **Google Cloud Service Account Name** | Leave blank. |
| **Google Cloud Scope** | Leave blank. |
| **Google Cloud Project Identifier** | ID of the project that contains the target APIs. |
| **Command name** | Leave blank. |
| **Authorization Class** | `/GOOG/CL_OAUTH_GOOGLE` |
| **Token Caching**, **Token Refresh Seconds** | Leave blank. |
| **Authorization Parameter 1** | Name of the OAuth client profile. |
| **Authorization Parameter 2** | Configuration name of the OAuth 2.0 client; mandatory if one profile is associated with more than one client ID. |

### Client key: ID token to invoke Cloud Run functions

| Field | SAP system on a Compute Engine VM | SAP RISE or outside Google Cloud |
|---|---|---|
| **Google Cloud Service Account Name** | Service account permitted to invoke functions, for example `sap-example-svc-acct@example-project-123456.iam.gserviceaccount.com`. | Same. |
| **Google Cloud Scope** | `https://www.googleapis.com/auth/cloud-platform` | Same. |
| **Project ID** | Project with the Cloud Run functions API enabled. | Same. |
| **Authorization Class** | `/GOOG/CL_AUTH_ID_TOKEN` | JWT: `/GOOG/CL_AUTH_JWT_ID_TOKEN`. WIF: your child class implementing `/GOOG/CL_AUTH_WIF_ID_TOKEN`. |
| **Authorization Parameter 1** | Leave blank. | JWT: this page's source says to set it when you use a custom SSF application name; the JWT page's source always sets it to the SSF application name (see `authentication-jwt.md`), so use the SSF application you created for the JWT client key. WIF: workload identity pool ID. |
| **Authorization Parameter 2** | Leave blank. | JWT: blank. WIF: workload identity provider ID. |
| **Command name**, **Authorization Field**, **Token Caching**, **Token Refresh Seconds** | Leave blank. | Leave blank. |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-oauth-client-credentials and https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/authentication-cloud-functions (on-premises or any cloud edition v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- Source: https://docs.cloud.google.com/sap/docs/abap-sdk/on-premises-or-any-cloud/latest/install-config (RFC destination authorization, v1.16; retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0).
- Snippet taken from https://docs.cloud.google.com/sdk/gcloud/reference/functions/add-invoker-policy-binding (gcloud 593.0.0 help); the source grants the invoker roles in the console. The source also shows console click-paths (omitted).
- Source inconsistency: the Cloud Run functions page says to set **Authorization Parameter 1** for JWT "if you're using a custom name for the SSF application", whereas the JWT page sets it to the name of the SSF application created there in every case. Set it to the same SSF application as the JWT client key.
- Granting an invoker role lets the member call the function: grant it only to the SAP service account, not to broad principals.
- The OAuth consent screen uses user type **External**, as the source states.
- OAuth refresh tokens are per end user; the error "No refresh token available for current user" means a user has not requested tokens (see the install category troubleshooting).
- Cloud Run functions and Workspace APIs belong to `gcp-run` and Google Workspace documentation (the `gws` skill); IAM to `gcp-foundation`.

## Related

- [authentication-overview.md](./authentication-overview.md)
- [authentication-access-token.md](./authentication-access-token.md)
- [authentication-jwt.md](./authentication-jwt.md)
- [authentication-wif.md](./authentication-wif.md)
