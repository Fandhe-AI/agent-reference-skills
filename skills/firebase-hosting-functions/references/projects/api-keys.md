---
source: https://firebase.google.com/docs/projects/api-keys
---

# API keys

An API key for Firebase services identifies your project and app. It does **not** authorize access to data: Security Rules, App Check, and IAM do that.

## Signature / Usage

Show the configuration object, with the field `apiKey`, of a web app:

```bash
firebase apps:sdkconfig WEB FIREBASE_APP_ID
```

A few REST APIs of Firebase take the key as a query parameter:

```text
https://identitytoolkit.googleapis.com/v1/accounts:signInWithCustomToken?key=API_KEY
```

### Restrict a key to some APIs

List the keys, and read the current restrictions of the key:

Adapted (not in the official docs): the Google Cloud page [Manage API keys](https://docs.cloud.google.com/docs/authentication/api-keys) names the `list` command; `describe` is added to read the restrictions before you replace them.

```bash
gcloud services api-keys list --project=PROJECT_ID
gcloud services api-keys describe KEY_ID --project=PROJECT_ID
```

> [!CAUTION]
> `update` **replaces** the whole list of APIs. Pass every API that the app needs, or its calls fail. Try the new list with a test key and a test app first.

Snippet taken from https://docs.cloud.google.com/docs/authentication/api-keys

```bash
gcloud services api-keys update KEY_ID \
--api-target=service=SERVICE_1 --api-target=service=SERVICE_2
```

### Use a key for each environment

Use the key of the staging project in the staging app. Set the keys in environment variables or a configuration file instead of the code, to avoid mistakes when you promote code.

## Options / Props

### APIs that a Firebase web key needs

| Product | Service names |
| --- | --- |
| All products | `firebase.googleapis.com`, `logging.googleapis.com` |
| Authentication | `identitytoolkit.googleapis.com`, `securetoken.googleapis.com` |
| Cloud Firestore | `firestore.googleapis.com`, `datastore.googleapis.com` |
| Realtime Database | `firebasedatabase.googleapis.com` (*) |
| Cloud Storage | `firebasestorage.googleapis.com` |
| Security Rules | `firebaserules.googleapis.com` (*) |
| Hosting | `firebasehosting.googleapis.com` (*) |
| App Check | `firebaseappcheck.googleapis.com` |
| Cloud Messaging | `fcmregistrations.googleapis.com`, `firebaseinstallations.googleapis.com` |
| Remote Config | `firebaseremoteconfig.googleapis.com`, `firebaseremoteconfigrealtime.googleapis.com`, `firebaseinstallations.googleapis.com` |
| Performance Monitoring | `firebaseinstallations.googleapis.com`, `firebaseremoteconfig.googleapis.com`, `firebaseremoteconfigrealtime.googleapis.com`, `mobilecrashreporting.googleapis.com`, `play.googleapis.com` |
| AI Logic | `firebasevertexai.googleapis.com` |

### Conditions for a key in public code (all are required)

| Condition | Details |
| --- | --- |
| Used only for Firebase services | No other product or API uses the key |
| API restrictions contain the necessary APIs | The APIs of the table above |
| API restrictions contain **no other API** | Especially not the Generative Language API |
| Data is protected | Security Rules and App Check |

## Notes

- (*) Only necessary if you use the key with third-party tools or direct REST calls. The table is a selection for web apps; the [official list](https://firebase.google.com/docs/projects/api-keys#faq-required-apis-for-restricted-firebase-api-key) also has the products for mobile apps.
- **Never put a Gemini Developer API key in code or configuration files**, and never add that API (`Generative Language API`) to a public key. Create a [separate, restricted key](https://cloud.google.com/docs/authentication/api-keys#adding_api_restrictions) for each API that is not a Firebase service.
- Firebase creates a `Browser key` with the project, an `iOS key` with an Apple app, and an `Android key` with an Android app. Since May 2024, new keys are restricted to the Firebase-related APIs. Keys that you created yourself were not changed.
- An environment variable that a web build inserts is still visible in the browser. It separates environments; it does not hide the key.
- With password sign-in, an attacker can use the key to try passwords. Lower the [quota](https://console.cloud.google.com/apis/api/identitytoolkit.googleapis.com/quotas) of `identitytoolkit.googleapis.com` to your normal traffic, and raise it when the traffic grows.
- All calls with a deleted key fail. Check first that no released app uses it. A key cannot be moved to another project.
- Corrected: the official Firebase page says that deleting a key is permanent. The Google Cloud page [Manage API keys](https://docs.cloud.google.com/docs/authentication/api-keys) says that you can restore the key **within 30 days**, in the console (**Restore deleted credentials**) or with `gcloud services api-keys undelete KEY_ID`. `gcloud services api-keys list --show-deleted` shows the ID. The restore can take a few minutes; after 30 days it is not possible.
- `API_KEY_SERVICE_BLOCKED` or `403` "Requests to this API ... are blocked": the API is missing in the restrictions of the key.
- "Failed to fetch this Firebase app's measurement ID from the server": add the Firebase Management API to the restrictions.
- "API key is invalid": the key has restrictions that do not match the app, was deleted, or belongs to another project. Get the configuration object again.
- Source: https://firebase.google.com/docs/projects/api-keys (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Firebase CLI command reference](../cli/commands.md)
- [General security guidelines](./dev-workflows-general-security-guidelines.md)
