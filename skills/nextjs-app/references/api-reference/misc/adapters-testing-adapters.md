# Testing Adapters

Next.js provides an end-to-end test harness for validating deployment adapters, driven by environment-variable-provided deploy/logs/cleanup scripts.

## Signature / Usage

```bash
NEXT_TEST_MODE=deploy \
NEXT_TEST_DEPLOY_SCRIPT_PATH=./scripts/e2e-deploy.sh \
NEXT_TEST_DEPLOY_LOGS_SCRIPT_PATH=./scripts/e2e-logs.sh \
NEXT_TEST_CLEANUP_SCRIPT_PATH=./scripts/e2e-cleanup.sh \
node run-tests.js --type e2e
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| NEXT_TEST_DEPLOY_SCRIPT_PATH | env var | Executable that builds and deploys the isolated test app; must print the deployment URL to stdout and exit non-zero on failure. |
| NEXT_TEST_DEPLOY_LOGS_SCRIPT_PATH | env var | Executable returning build/runtime logs; output must include `BUILD_ID:`, `DEPLOYMENT_ID:`, `IMMUTABLE_ASSET_TOKEN:` marker lines. |
| NEXT_TEST_CLEANUP_SCRIPT_PATH | env var | Optional executable that tears down the deployment after tests complete. |

## Notes

- Deploy/logs/cleanup scripts each run as a separate process with `cwd` set to the isolated temp app; persist shared data (build IDs, logs) to files in the working directory to pass it between them.
- The logs and cleanup scripts additionally receive `NEXT_TEST_DIR` and `NEXT_TEST_DEPLOY_URL` as environment variables.
- Use `IMMUTABLE_ASSET_TOKEN: undefined` if the adapter does not produce an immutable asset token.
- A reference GitHub Actions workflow (`test-e2e-deploy.yml`) builds Next.js plus the adapter, then shards e2e tests across a matrix job.

- Reporting results (`v16.5.1` docs): the reference workflow adds a "Save test results" step (`actions/upload-artifact@v4`, `**/*.results.json`) and an `upload-results` job that runs `node scripts/upload-adapter-test-results.mjs --results-root ../adapter-test-results` from a `vercel/next.js` checkout. Results feed the Adapter Support by Provider matrix on nextjs.org. The upload authenticates with a GitHub Actions OIDC token, so the job needs `id-token: write`; no secret is issued or stored, and provider name and commit SHA come from the token claims. Listing is open to adapters in the Ecosystem Working Group (your repository and workflow are registered as part of that process); until then the upload returns `403 Forbidden`.

```yaml
    permissions:
      contents: read
      # Minting a GitHub OIDC token to authenticate the results upload.
      id-token: write
```

## Related

- [Adapters](./adapters.md)
- [Output Types](./adapters-output-types.md)
