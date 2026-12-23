---
source: https://github.com/googleapis/google-cloud-node/blob/google-auth-library-v11.4.1/core/packages/google-auth-library-nodejs/README.md#compute
---

# Compute client

On Google Cloud, `Compute` authenticates with the default service account of the environment or a specific service account.

## Signature / Usage

```js
const {auth, Compute} = require('google-auth-library');

const client = new Compute({
  // Specifying the service account email is optional.
  serviceAccountEmail: 'my-service-account@example.com'
});
const projectId = await auth.getProjectId();
const url = `https://dns.googleapis.com/dns/v1/projects/${projectId}`;
const res = await client.fetch(url);
console.log(res.data);
```

## Options / Props

| Name | Type | Description |
|------|------|-------------|
| `serviceAccountEmail` | string | Optional service account to use instead of the default one. |

## Notes

- In most cases use Application Default Credentials (`adc-googleauth.md`); direct use of the `Compute` class is for very specific scenarios (README).
- `GoogleAuth#getUniverseDomain()` falls back to `googleapis.com` only when no ADC credentials are found; other errors from resolving the client are re-thrown (`googleauth.ts`).
- Applies to google-auth-library 11.4.1 (npm), `node>=22`. `Compute` and `ComputeOptions` are exported from the package index; `auth` is the default `GoogleAuth` instance exported by the same package.
- Source inconsistency: the doc comment on `getUniverseDomain()` lists the metadata server (`gcpMetadata.universe`, for a `Compute` client) as a third step, but the 11.4.1 implementation reads only `universe_domain` in `clientOptions` and then `(await this.getClient()).universeDomain`; it does not call `getUniverseDomainFromMetadataServer()` (`googleauth.ts`). An `AuthClient` created without a universe domain has `googleapis.com` (`authclient.ts`), so on a VM in a non-default universe set `universeDomain` explicitly.
- Fragment: the block uses top-level `await`.
- Source: https://github.com/googleapis/google-cloud-node/blob/google-auth-library-v11.4.1/core/packages/google-auth-library-nodejs/README.md (retrieved 2026-12-23; pinned at tag google-auth-library-v11.4.1, Apache 2.0)
- Source: https://github.com/googleapis/google-cloud-node/blob/google-auth-library-v11.4.1/core/packages/google-auth-library-nodejs/src/auth/googleauth.ts (retrieved 2026-12-23; pinned at tag google-auth-library-v11.4.1)
- Source: https://github.com/googleapis/google-cloud-node/blob/google-auth-library-v11.4.1/core/packages/google-auth-library-nodejs/src/auth/authclient.ts (retrieved 2026-12-23; pinned at tag google-auth-library-v11.4.1)

## Related

- [adc-googleauth.md](./adc-googleauth.md)
- [id-tokens.md](./id-tokens.md)
- [impersonated-credentials.md](./impersonated-credentials.md)
