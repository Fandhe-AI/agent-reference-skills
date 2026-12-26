# Vercel Functions Limits

All limits for Vercel Functions using the Node.js runtime.

## Core Limits

| Feature | Hobby | Pro | Enterprise |
|---------|-------|-----|------------|
| Max memory | 2 GB / 1 vCPU | 4 GB / 2 vCPUs | 4 GB / 2 vCPUs |
| Default duration | 300s | 300s | 300s |
| Max duration | 300s | 800s (1800s extended, Beta) | 800s (1800s extended, Beta) |
| Bundle size (uncompressed) | 250 MB | 250 MB | 250 MB |
| Bundle size — Python | 500 MB | 500 MB | 500 MB |
| Bundle size — Large functions (Beta; Node.js, Bun, Python) | Up to 5 GB | Up to 5 GB | Up to 5 GB |
| Concurrency | Scales automatically | Scales automatically | Scales automatically |
| Function regions | 1 | Up to 3 | All |
| Functions per deployment | 12 | No limit | No limit |

## Edge Runtime Limits

| Feature | Hobby | Pro | Enterprise |
|---------|-------|-----|------------|
| Bundle size (after gzip) | 1 MB | 2 MB | 4 MB |
| Response must begin within | 25s | 25s | 25s |
| Max streaming duration | 300s | 300s | 300s |

## Request / Payload Limits

| Limit | Value |
|-------|-------|
| Max request body size | 4.5 MB by default; 20 MiB in Public Beta for Node.js, Python and Bun (see below) |
| Max response body size | 4.5 MB (streamed responses excepted) |
| Request over the limit | 413 `FUNCTION_PAYLOAD_TOO_LARGE` |
| Response over the limit | 500 `FUNCTION_RESPONSE_PAYLOAD_TOO_LARGE` |

### 20 MiB request bodies (Public Beta)

1. Enable fluid compute for the project
2. Set the function memory to **Performance (4 GB)** (Pro and Enterprise)
3. Set `VERCEL_SUPPORT_LARGE_REQUEST_BODY=1` for each environment to enable, then redeploy

- The opt-in applies to the whole project in each selected environment, so it can be tested in Preview first
- With it enabled, Routing Middleware receives headers and metadata but cannot access request bodies
- Functions and Routing Middleware on the Edge runtime keep the 4.5 MB limit; switch to the Node.js runtime for larger bodies
- For larger requests, start reading the body as soon as it arrives and process it in smaller chunks where possible
- For files over the limit, upload from the browser directly to Vercel Blob (client uploads); the function only authorizes the upload
- To check a route's response size, run the app locally with production data:

```bash
curl -so /dev/null -w '%{size_download}\n' localhost:3000/your/route
```

## File System

| Limit | Value |
|-------|-------|
| File descriptors | 1,024 shared across concurrent executions (including runtime) |
| `/tmp` scratch space | 500 MB (writable) |
| Rest of filesystem | Read-only |

## Function Name

- Maximum 128 characters (including file extension)
- No spaces allowed (use `-` or `_`)

## Environment Variables

| Limit | Value |
|-------|-------|
| Total env vars per deployment | 64 KB |
| Max single variable size | 64 KB |

### Inaccessible Env Vars (when fluid compute is enabled)

`AWS_EXECUTION_ENV`, `AWS_LAMBDA_*`, `LAMBDA_*`, `_AWS_XRAY_*`, `_HANDLER`, `_LAMBDA_TELEMETRY_LOG_FD`

Full list per docs: `AWS_EXECUTION_ENV`, `AWS_LAMBDA_EXEC_WRAPPER`, `AWS_LAMBDA_FUNCTION_MEMORY_SIZE`, `AWS_LAMBDA_FUNCTION_NAME`, `AWS_LAMBDA_FUNCTION_VERSION`, `AWS_LAMBDA_INITIALIZATION_TYPE`, `AWS_LAMBDA_LOG_GROUP_NAME`, `AWS_LAMBDA_LOG_STREAM_NAME`, `AWS_LAMBDA_RUNTIME_API`, `AWS_XRAY_CONTEXT_MISSING`, `AWS_XRAY_DAEMON_ADDRESS`, `LAMBDA_RUNTIME_DIR`, `LAMBDA_TASK_ROOT`, `_AWS_XRAY_DAEMON_ADDRESS`, `_AWS_XRAY_DAEMON_PORT`, `_HANDLER`, `_LAMBDA_TELEMETRY_LOG_FD`

## Large Functions (Beta)

Deploy uncompressed bundles up to **5 GB** for workloads shipping large dependencies, model files, or binaries.

| Item | Detail |
|------|--------|
| Supported runtimes | `nodejs`, `bun`, `python` |
| Requirement | Fluid compute with Active CPU enabled (Fluid compute is on by default for new projects) |
| Enable | New projects are eligible by default. Existing projects opt in with the `VERCEL_SUPPORT_LARGE_FUNCTIONS` environment variable: `1` enables, `0` disables (always takes precedence over the project default) |
| Scope | Only Functions exceeding the standard bundle size limit use the large functions beta; others use the standard path |
| Secure Compute / Static IPs | Supported |
| Not supported | BYOC |

## Puppeteer and Headless Chromium

The `puppeteer` package downloads a Chrome build of about 280 MB for Linux, larger than the standard bundle size limit. Install `puppeteer-core` (downloads no browser) with `@sparticuz/chromium`, a Chromium build for serverless environments:

```ts title="app/api/title/route.ts"
import chromium from '@sparticuz/chromium';
import puppeteer from 'puppeteer-core';

export async function GET() {
  const browser = await puppeteer.launch({
    args: await puppeteer.defaultArgs({
      args: chromium.args,
      headless: 'shell',
    }),
    executablePath: await chromium.executablePath(),
    headless: 'shell',
  });

  try {
    const page = await browser.newPage();
    await page.goto('https://example.com', { waitUntil: 'networkidle2' });
    return Response.json({ title: await page.title() });
  } finally {
    await browser.close();
  }
}
```

- `@sparticuz/chromium` ships a compressed Chromium binary that counts toward the bundle size; if the function exceeds 250 MB, enable large functions
- Next.js keeps both packages out of the server bundle by default; if your version bundles them, add them to `serverExternalPackages`
- Without large functions, use `@sparticuz/chromium-min` and pass `chromium.executablePath()` the URL of a Chromium archive you host (slower first request on a new instance)
- `@sparticuz/chromium` recommends 1,600 MB of memory or more

## Archiving

| Deployment type | Archived when not invoked |
|----------------|---------------|
| Production | Within 2 weeks |
| Preview | Within 3 days |

Archived functions are unarchived when invoked, which can make the initial cold start at least 1 second longer than usual.

## Notes

- Source: https://vercel.com/docs/functions/limitations (fetched 2026-12-26)
- Source: https://vercel.com/docs/functions/runtimes/edge (fetched 2026-12-26; Edge runtime bundle size limit, "Code size limit")
- Source: https://vercel.com/docs/functions/runtimes (fetched 2026-12-26; "Archiving")
- The 4.5 MB response body limit does not apply to streamed responses
- Large functions (Beta) are supported with Secure Compute and Static IPs, but not yet with BYOC; durations above 800s likewise work with Secure Compute and Static IPs but not BYOC
- To find what makes a function exceed the 250 MB limit, set the `VERCEL_ANALYZE_BUILD_OUTPUT` environment variable to `1` and redeploy; build logs then list each function's uncompressed size and largest files. Common causes: heavy dependencies (use `npm ls <package>` / `npm dedupe`), static assets traced into the function, dynamic imports with variable paths. In Next.js use `outputFileTracingExcludes` instead of `excludeFiles`
- 504 `FUNCTION_INVOCATION_TIMEOUT` returned when max duration is exceeded
- File descriptor exhaustion causes "too many open files" errors — use connection pooling and close resources promptly
- Bundle size includes code, imported libraries, fonts, and all bundled files (enforced by AWS Lambda limits)
- Use `includeFiles` / `excludeFiles` in `vercel.json` to control bundle contents (not supported in Next.js — use `outputFileTracingIncludes` instead)

## Related

- [max-duration.md](./max-duration.md)
- [memory.md](./memory.md)
- [runtimes.md](./runtimes.md)
- [usage-and-pricing.md](./usage-and-pricing.md)
