---
source: https://developers.cloudflare.com/d1/best-practices/import-export-data/
---

# Bulk import to D1 using REST API

Import a `.sql` file into D1 through the REST API `/import` flow: init, upload to the returned R2 URL, ingest, then poll. Bulk imports up to 5 GiB.

Adapted (not in the official docs): the poll loop stops after a configurable deadline (`MAX_WAIT_MS`, default 15 minutes) and throws, instead of polling indefinitely; see Notes.

```js
import crypto from "node:crypto";
import { readFileSync } from "node:fs";

const ACCOUNT_ID = process.env.CLOUDFLARE_ACCOUNT_ID;
const DATABASE_ID = process.env.D1_DATABASE_ID;
const API_TOKEN = process.env.CLOUDFLARE_API_TOKEN;
const SQL_FILE = process.argv[2] ?? "users_export.sql";

const D1_IMPORT_URL = `https://api.cloudflare.com/client/v4/accounts/${ACCOUNT_ID}/d1/database/${DATABASE_ID}/import`;
const headers = {
	"Content-Type": "application/json",
	Authorization: `Bearer ${API_TOKEN}`,
};

const MAX_WAIT_MS = Number(process.env.D1_IMPORT_MAX_WAIT_MS ?? 15 * 60 * 1000);

async function pollImport(initialBookmark) {
	let bookmark = initialBookmark;
	const deadline = Date.now() + MAX_WAIT_MS;

	while (Date.now() < deadline) {
		const res = await fetch(D1_IMPORT_URL, {
			method: "POST",
			headers,
			body: JSON.stringify({
				action: "poll",
				current_bookmark: bookmark,
			}),
		});
		const data = await res.json();
		if (!res.ok || !data.success) {
			throw new Error(`Poll failed: ${JSON.stringify(data.errors)}`);
		}

		const { result } = data;
		console.log("Poll status:", result.status, result.messages ?? "");

		if (
			result.status === "complete" ||
			result.error === "Not currently importing anything."
		) {
			return result;
		}
		if (!result.success || result.status === "error") {
			throw new Error(result.error ?? "D1 import failed");
		}

		bookmark = result.at_bookmark ?? bookmark;
		await new Promise((resolve) => setTimeout(resolve, 1000));
	}

	throw new Error(`D1 import did not finish within ${MAX_WAIT_MS} ms`);
}

async function importSqlFile() {
	// For multi-gigabyte dumps, stream the file to hash and upload rather than buffering in memory.
	const sql = readFileSync(SQL_FILE);
	const etag = crypto.createHash("md5").update(sql).digest("hex");

	// 1. Init upload
	const initRes = await fetch(D1_IMPORT_URL, {
		method: "POST",
		headers,
		body: JSON.stringify({ action: "init", etag }),
	});
	const initData = await initRes.json();
	if (!initRes.ok || !initData.success) {
		throw new Error(`Init failed: ${JSON.stringify(initData.errors)}`);
	}
	const { upload_url: uploadUrl, filename } = initData.result;

	// 2. Upload to R2
	const r2Res = await fetch(uploadUrl, {
		method: "PUT",
		body: sql,
	});
	if (!r2Res.ok) {
		throw new Error(`R2 upload failed with HTTP ${r2Res.status}`);
	}
	const r2Etag = r2Res.headers.get("ETag")?.replace(/"/g, "");
	if (r2Etag !== etag) {
		throw new Error(`ETag mismatch: expected ${etag}, got ${r2Etag}`);
	}

	// 3. Start ingestion
	const ingestRes = await fetch(D1_IMPORT_URL, {
		method: "POST",
		headers,
		body: JSON.stringify({ action: "ingest", etag, filename }),
	});
	const ingestData = await ingestRes.json();
	if (!ingestRes.ok || !ingestData.success) {
		throw new Error(`Ingest failed: ${JSON.stringify(ingestData.errors)}`);
	}

	// 4. Poll until complete
	if (ingestData.result.status !== "complete") {
		await pollImport(ingestData.result.at_bookmark);
	}
	console.log("Import completed successfully.");
}

await importSqlFile();
```

Run the script with your account ID, database UUID, and API token set as environment variables:

```sh
CLOUDFLARE_ACCOUNT_ID="<ACCOUNT_ID>" \
D1_DATABASE_ID="<DATABASE_ID>" \
CLOUDFLARE_API_TOKEN="<API_TOKEN>" \
node import-rest.mjs users_export.sql
```

## Notes

- Source: https://developers.cloudflare.com/d1/best-practices/import-export-data/#import-using-the-rest-api (cloudflare-docs production `9849621`, retrieved 2026-12-10). The earlier tutorial `d1/tutorials/import-to-d1-with-rest-api/` was removed upstream (the URL now redirects) and its faker-based sample is replaced by this official `import-rest.mjs`, which already checks HTTP/API errors and the R2 ETag.
- The API token needs Account > D1 > Edit. With the Cloudflare CLI (`cf`): `cf accounts tokens permission-groups list --name "D1"` to find the D1 Write permission group ID, then `cf accounts tokens create --name "D1 Import API Token" --policies '[...]'` (see `references/d1/import-export-data.md`). Keep the token in an environment variable.
- The four steps: (1) init upload with the MD5 hash (`etag`) of the file; (2) `PUT` the file to the returned upload URL and verify the response `ETag`; (3) `ingest` with the hash and filename; (4) poll with the returned bookmark until ingestion finishes.
- Adapted from the official docs: the official `pollImport` loops with `while (true)`; this sample adds a `MAX_WAIT_MS` deadline (override with `D1_IMPORT_MAX_WAIT_MS`) so a stuck import cannot poll forever.
- A `statement too long` error means the SQL must be split into smaller batches (see import-export-data).
- Related: [import-export-data](../references/d1/import-export-data.md), [D1 README](../references/d1/README.md).
