---
source: https://firebase.google.com/docs/auth/configure-oauth-rest-api
---

# Configure OAuth Providers with the REST API

Manage a project's OAuth identity provider configurations with the Identity Platform REST API `projects.defaultSupportedIdpConfigs`.

## Signature / Usage

Get an OAuth 2.0 access token with Editor access, for example from a service account:

Adapted (not in the official docs): passed an options object to `google-auth-library`'s `JWT` constructor, which no longer takes positional arguments.

```javascript
const googleAuth = require('google-auth-library');
const SCOPES = ['https://www.googleapis.com/auth/cloud-platform'];

async function getAccessToken() {
    const serviceAccount = require('/path/to/service_account_key.json');
    const jwtClient = new googleAuth.JWT({
        email: serviceAccount.client_email,
        key: serviceAccount.private_key,
        scopes: SCOPES,
    });
    return jwtClient.authorize().then((tokens) => tokens.access_token);
}
```

Add a provider configuration:

Adapted (not in the official docs): removed `require('node-fetch')` (v3 is ESM only) in favor of the global `fetch` of Node.js 18 and later.

```javascript
const GCIP_API_BASE = 'https://identitytoolkit.googleapis.com/v2';

async function addIdpConfig(projectId, accessToken, idpId, clientId, clientSecret) {
    const uri = `${GCIP_API_BASE}/projects/${projectId}/defaultSupportedIdpConfigs?idpId=${idpId}`;
    const options = {
        method: 'POST',
        headers: {
            'Authorization': `Bearer ${accessToken}`
        },
        body: JSON.stringify({
            name: `projects/${projectId}/defaultSupportedIdpConfigs/${idpId}`,
            enabled: true,
            clientId: clientId,
            clientSecret: clientSecret,
        }),
    };
    return fetch(uri, options).then((response) => {
        if (response.ok) {
            return response.json();
        } else if (response.status == 409) {
            throw new Error('IdP configuration already exists. Update it instead.');
        } else {
            throw new Error('Server error.');
        }
    });
}

(async () => {
    const projectId = 'your-firebase-project-id';
    const accessToken = await getAccessToken();
    const idpId = 'facebook.com';
    const clientId = 'your-facebook-client-id';
    const clientSecret = 'your-facebook-client-secret';
    try {
        await addIdpConfig(projectId, accessToken, idpId, clientId, clientSecret);
    } catch (err) {
        console.error(err.message);
    }
})().catch(console.error);
```

The new configuration is returned:

```javascript
{
  name: 'projects/your-numerical-project-id/defaultSupportedIdpConfigs/facebook.com',
  enabled: true,
  clientId: 'your-facebook-client-id',
  clientSecret: 'your-facebook-client-secret'
}
```

Read and update it:

```javascript
async function getIdpCfg(projectId, accessToken, idpId) {
    const uri = `${GCIP_API_BASE}/projects/${projectId}/defaultSupportedIdpConfigs/${idpId}`;
    const options = {
        method: 'GET',
        headers: {
            'Authorization': `Bearer ${accessToken}`
        },
    };
    return fetch(uri, options).then((response) => {
        if (response.ok) {
            return response.json();
        } else if (response.status == 404) {
            throw new Error('IdP configuration not found. First add the IdP'
                            + ' configuration to your project.');
        } else {
            throw new Error('Server error.');
        }
    });
}

async function updateIdpConfig(accessToken, idpCfg) {
    const uri = `${GCIP_API_BASE}/${idpCfg.name}`;
    const options = {
        method: 'PATCH',
        headers: {
            'Authorization': `Bearer ${accessToken}`
        },
        body: JSON.stringify(idpCfg),
    };
    return fetch(uri, options).then((response) => {
        if (response.ok) {
            return response.json();
        } else if (response.status == 404) {
            throw new Error('IdP configuration not found. First add the IdP'
                            + ' configuration to your project.');
        } else {
            throw new Error('Server error.');
        }
    });
}

(async () => {
    const projectId = 'your-firebase-project-id';
    const accessToken = await getAccessToken();
    const idpId = 'facebook.com';
    try {
        // Get the IdP's current configuration.
        const idpCfg = await getIdpCfg(projectId, accessToken, idpId);

        // Update the configuration. (For example, disable the IdP.)
        idpCfg.enabled = false;
        await updateIdpConfig(accessToken, idpCfg);
    } catch (err) {
        console.error(err.message);
    }
})().catch(console.error);
```

## Options / Props

| Provider | IdP ID |
| --- | --- |
| Apple | `apple.com` |
| Apple Game Center | `gc.apple.com` |
| Facebook | `facebook.com` |
| GitHub | `github.com` |
| Google | `google.com` |
| Google Play Games | `playgames.google.com` |
| LinkedIn | `linkedin.com` |
| Microsoft | `microsoft.com` |
| Twitter | `twitter.com` |
| Yahoo | `yahoo.com` |

| Status | Meaning |
| --- | --- |
| 409 on POST | The provider is already configured; update it instead |
| 404 on GET / PATCH | Not configured yet; add it first |

## Notes

- Source: https://firebase.google.com/docs/auth/configure-oauth-rest-api (retrieved 2026-12-23)
- Client secrets and service account keys are secrets: never commit them; `/path/to/service_account_key.json` is a placeholder.
- `node-fetch` v3 being ESM only is stated in its [README](https://github.com/node-fetch/node-fetch#commonjs).
- REST reference: <https://cloud.google.com/identity-platform/docs/reference/rest/v2/projects.defaultSupportedIdpConfigs>
- Adapted: the `JWT` constructor of `google-auth-library` (checked with 11.4.1) accepts only an options object.

## Related

- [Google Sign-In](./web-google-signin.md)
