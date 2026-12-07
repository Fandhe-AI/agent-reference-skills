---
source: https://geminicli.com/docs/integration-tests
---

# Integration tests

End-to-end tests that execute the built `gemini` bundle in a controlled environment and verify behavior against the file system.

## Signature / Usage

Build the bundle first (re-run after changing CLI source, not after changing tests):

```bash
npm run bundle
```

Run all integration tests:

```bash
npm run test:integration:all
```

```bash
npm run test:e2e
```

Run a subset of test files or a single test by name:

```bash
npm run test:e2e list_directory write_file
```

```bash
npm run test:e2e -- --test-name-pattern "reads a file"
```

Regenerate faked model responses (golden files):

```bash
REGENERATE_MODEL_GOLDENS="true" npm run test:e2e
```

Deflake a new test:

```bash
npm run deflake -- --runs=5 --command="npm run test:e2e -- -- --test-name-pattern '<your-new-test-name>'"
```

```bash
gh workflow run deflake.yml --ref <your-branch> -f test_name_pattern="<your-test-name-pattern>"
```

Sandbox matrix:

```bash
npm run test:integration:sandbox:none
```

```bash
npm run test:integration:sandbox:docker
```

```bash
npm run test:integration:sandbox:podman
```

Diagnostics:

```bash
KEEP_OUTPUT=true npm run test:integration:sandbox:none
```

```bash
VERBOSE=true npm run test:integration:sandbox:none
```

Lint:

```bash
npm run lint
```

```bash
npm run lint:fix
```

## Options / Props

| Name | Type | Description |
| --- | --- | --- |
| `REGENERATE_MODEL_GOLDENS` | env var (`"true"`) | Regenerate faked model responses. |
| `KEEP_OUTPUT` | env var (`true`) | Keep temporary files of the test run; the runner prints the run directory. |
| `VERBOSE` | env var (`true`) | Detailed output; with `KEEP_OUTPUT=true` it is streamed and also saved to a log file in the test's temporary directory. |

### Directory structure

```text
.integration-tests/
└── <run-id>/
    └── <test-file-name>.test.js/
        └── <test-case-name>/
            ├── output.log
            └── ...other test artifacts...
```

## Notes

- Integration tests live in the `integration-tests` directory, use a custom test runner, and are not part of the default `npm run test`.
- The `all` command runs `no sandboxing`, `docker` and `podman`.
- **WARNING** (from the source): if regenerating goldens locally, review the updated responses for any information about yourself or your system that gemini may have included. Run `await rig.cleanup()` at the end of your test, otherwise the golden files will not be updated.
- Before adding a new integration test, run it at least 5 times with the deflake script or workflow to ensure it is not flaky.
- Verbose output wraps each test as `--- TEST: <log dir>:<test-name> ---` ... `--- END TEST: <log dir>:<test-name> ---`.
- CI: `.github/workflows/chained_e2e.yml` runs the tests for pull requests against `main` or when a PR is added to a merge queue, in `sandbox:none`, `sandbox:docker` and `sandbox:podman`.
- Source: https://geminicli.com/docs/integration-tests (v0.72.1, retrieved 2026-12-07)

## Related

- [Memory and performance regression tests](./memory-and-perf-tests.md)
- [Behavioral evals](./behavioral-evals.md)
- [Release confidence](./release-confidence.md)
