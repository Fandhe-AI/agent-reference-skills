---
source: https://docs.cloud.google.com/rust/docs/troubleshooting
---

# Troubleshoot the Rust client libraries

Start with debug logging. For gRPC issues, raise the `tonic` and `h2` log filters on the `tracing` subscriber; for proxy issues, see the client configuration page.

## Signature / Usage

### Debug logging

To diagnose request and response issues, enable client library logging. See [enable-logging.md](./enable-logging.md).

### Trace gRPC issues

Clients that use gRPC rely on `tonic` for the underlying transport. Use `tracing` subscriber filters to inspect specific gRPC and HTTP/2 crates. For `RUST_LOG` filters to take effect, initialize a `tracing_subscriber` with an `EnvFilter` (for example `tracing_subscriber::fmt::init()` with the `env-filter` feature enabled).

```sh
RUST_LOG=tonic=debug,h2=debug cargo run --example EXAMPLE_NAME
```

Replace `EXAMPLE_NAME` with the name of your Cargo example.

### Diagnose proxy issues

See `configure-client.md` (section "Configure a proxy"): the clients use the standard `reqwest` proxy environment variables.

### Report a problem

- With a Google Cloud support contract: create a case through Google Cloud Support (`https://cloud.google.com/support/`) instead of filing an issue on GitHub. A support case ensures a timely response.
- Without a support contract: file an issue in `https://github.com/googleapis/google-cloud-rust`. File Rust issues there unless you are certain the issue belongs elsewhere. Maintainers might move it to another repository, and GitHub notifies the email address associated with your account.

## Notes

- Debug output, with request/response logging enabled, may include sensitive data; see the warning in `enable-logging.md`.
- Source: https://docs.cloud.google.com/rust/docs/troubleshooting (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0; read from the HTML page, which has no Markdown twin)

## Related

- [enable-logging.md](./enable-logging.md)
- [configure-client.md](./configure-client.md)
- [observability.md](./observability.md)
