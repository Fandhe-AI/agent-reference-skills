---
source: https://developers.cloudflare.com/workers/static-assets/direct-upload/
---

# Direct Uploads

Upload static assets and attach them to a Worker through the Workers API. An advanced approach for programmatic integrations; most users should deploy with Wrangler.

## Signature / Usage

Three phases: register a manifest, upload the assets, attach the assets when creating a Worker version.

```
sequenceDiagram
    participant User
    participant Workers API
    User<<->>Workers API: Submit manifest<br/>POST /client/v4/accounts/:accountId/workers/scripts/:scriptName/assets-upload-session
    User<<->>Workers API: Upload files<br/>POST /client/v4/accounts/:accountId/workers/assets/upload?base64=true
    User<<->>Workers API: Upload script version<br/>PUT /client/v4/accounts/:accountId/workers/scripts/:scriptName
```

Workers for Platforms variant:

```
sequenceDiagram
    participant User
    participant Workers API
    User<<->>Workers API: Submit manifest<br/>POST /client/v4/accounts/:accountId/workers/dispatch/namespaces/:dispatchNamespace/scripts/:scriptName/assets-upload-session
    User<<->>Workers API: Upload files<br/>POST /client/v4/accounts/:accountId/workers/assets/upload?base64=true
    User<<->>Workers API: Upload script version<br/>PUT /client/v4/accounts/:accountId/workers/dispatch/namespaces/:dispatchNamespace/scripts/:scriptName
```

### 1. Upload the manifest

Include every file path the new version needs, including unchanged files. Each key in `manifest` is a file path, and its value is an object with `hash` and `size` (in bytes).

Adapted (not in the official docs): the URL is wrapped in double quotes; see Notes.

```bash
curl -X POST "https://api.cloudflare.com/client/v4/accounts/{account_id}/workers/scripts/{script_name}/assets-upload-session" \
--header 'content-type: application/json' \
--header 'Authorization: Bearer <API_TOKEN>' \
--data '{
  "manifest": {
		"/filea.html": {
			"hash": "08f1dfda4574284ab3c21666d1a2b3c4",
			"size": 12
		},
		"/fileb.html": {
			"hash": "4f1c1af44620d531446ceef93f7e8d9c",
			"size": 23
		},
		"/filec.html": {
			"hash": "54995e302614e0523757a04ec16f5e4d",
			"size": 23
		}
	}
}'
```

Response (JWT valid for one hour; `buckets` lists hashes to upload together):

```json
{
	"result": {
		"jwt": "<UPLOAD_TOKEN>",
		"buckets": [
			["08f1dfda4574284ab3c21666d1a2b3c4", "4f1c1af44620d531446ceef93f7e8d9c"],
			["54995e302614e0523757a04ec16f5e4d"]
		]
	},
	"success": true,
	"errors": null,
	"messages": null
}
```

### 2. Upload the files

Upload as `multipart/form-data` with base64-encoded contents, `base64=true`, and `Authorization: Bearer <upload JWT>`. Upload each bucket in a separate request. Non-final bucket uploads return HTTP `202` with an empty `result: {}` and no `jwt`; once every file in the manifest is uploaded, the final bucket upload returns HTTP `201` with the completion `jwt` (valid for one hour).

### 3. Create or deploy a version

Provide the completion token in `assets.jwt` of the metadata part:

```json
{
  "main_module": "main.js",
  "assets": {
    "jwt": "<completion_token>"
  },
  "compatibility_date": "2021-09-14"
}
```

Reuse existing assets:

```json
{
  "main_module": "main.js",
  "keep_assets": true,
  "compatibility_date": "2021-09-14"
}
```

Asset routing configuration:

```json
{
  "main_module": "main.js",
  "assets": {
    "jwt": "<completion_token>",
    "config": {
      "html_handling": "auto-trailing-slash"
    }
  },
  "compatibility_date": "2021-09-14"
}
```

Assets binding:

```json
{
  "main_module": "main.js",
  "assets": {
    "jwt": "<completion_token>"
  },
  "bindings": [
    {
      "name": "ASSETS",
      "type": "assets"
    }
  ],
  "compatibility_date": "2021-09-14"
}
```

### Update asset configuration without re-uploading files

`keep_assets: true` ignores `assets.config`, so use one of these options:

- Re-submit the existing manifest to `assets-upload-session`. All hashes already exist, so the API returns `buckets: []` and a completion `jwt` immediately. Pass that `jwt` and the updated `assets.config` to `PUT .../workers/scripts/{script_name}` (deploys) or `POST .../workers/scripts/{script_name}/versions`. Omit `keep_assets`.
- Send `PATCH /accounts/{account_id}/workers/workers/{worker_id}/versions/latest` with `Content-Type: application/merge-patch+json` and only the fields to update. Do not include `keep_assets: true`. This creates a new version without deploying it; add `?deploy=true` to deploy immediately.

```json
{
  "assets": {
    "config": {
      "html_handling": "auto-trailing-slash"
    }
  }
}
```

### Assets-only Worker (no script)

Omit `main_module` and any JavaScript module parts, and send only the `metadata` part with `assets` containing the completion `jwt` and optional `config`. This works on both the script upload `PUT` and the version upload `POST`.

```json
{
  "assets": {
    "jwt": "<completion_token>",
    "config": {
      "html_handling": "auto-trailing-slash"
    }
  }
}
```

## Notes

- Manifest rules: every path key must start with `/`; every `hash` must be a non-empty, even-length hexadecimal string of 2 to 32 characters. A missing leading `/` or a longer digest (such as a 64-character SHA-256 hash) returns HTTP `400` (error code `10304`). To share asset deduplication with Wrangler, hash each file with `blake3(base64(bytes) + extension).slice(0, 32)`, omitting the leading dot from `extension` (`"html"`, or `""` for none).
- If all assets were previously uploaded, `buckets` is empty and `jwt` is already a completion token; skip to creating the script/version.
- `keep_assets: true` copies both the asset bundle and `assets.config` from the most recently uploaded version, which may differ from the deployed version, and ignores any `assets.config` in the same request without an error. To combine existing and new files, submit a manifest with every required path and attach the new completion token.
- The `Content-Type` of each file part is attached when serving. To avoid sending a `Content-Type`, send `application/null` at upload time.
- Limits differ by account plan; see https://developers.cloudflare.com/workers/platform/limits/#account-plan-limits.
- Adapted from the official docs: the manifest `curl` URL is wrapped in double quotes so the `{...}` placeholders are not brace-expanded by the shell.
- The official page also includes a full programmatic example (TypeScript/JavaScript, using the `cloudflare` SDK: `client.workers.scripts.assets.upload.create`, `client.workers.assets.upload.create`, `client.workers.beta.workers.versions.create`, `client.workers.scripts.deployments.create`) from https://github.com/cloudflare/cloudflare-typescript/blob/main/examples/workers/script-with-assets-upload.ts. It is omitted here for length. The hash it uses is the first 32 hex chars of `sha256(base64(content) + extension)`.
- Endpoint reference: https://developers.cloudflare.com/api/resources/workers/subresources/scripts/subresources/assets/subresources/upload/methods/create/

### Versions

- The Version upload API creates a version without deploying it; the Script upload API creates a version and deploys it. See Deployment management (cloudflare-wrangler skill; https://developers.cloudflare.com/workers/versions-and-deployments/deployment-management/) to separate version creation from deployment.
- Cloudflare reuses files you have already uploaded, but does not add their paths to the new manifest automatically; uploading new files does not change earlier versions' assets (https://developers.cloudflare.com/workers/versions-and-deployments/version-skew/).
- The completion token confirms that asset upload is complete; you must still attach the assets to a Worker version and deploy it to receive production traffic, and the deployment change takes time to reach every location on the network.
- Source: https://developers.cloudflare.com/workers/static-assets/direct-upload/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24)

## Related

- [Headers](./headers.md)
- [Configuration and Bindings](./binding.md)
- [HTML handling](./routing-html-handling.md)
