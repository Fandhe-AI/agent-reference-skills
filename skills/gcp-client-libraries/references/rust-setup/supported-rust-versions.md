---
source: https://docs.cloud.google.com/rust/docs/supported-rust-versions
---

# Supported Rust versions (MSRV)

The Cloud Client Libraries for Rust periodically raise their MSRV (Minimum Supported Rust Version) to the oldest Rust version released within the last year. A new release supports every Rust version released in the prior year.

## Signature / Usage

### MSRV declared by a crate

```toml
rust-version = "1.93.0"
```

## Notes

- Snippet taken from https://docs.rs/crate/google-cloud-auth/1.20.0/source/Cargo.toml (`rust-version` of google-cloud-auth 1.20.0).
- Policy: when a library drops compatibility with an earlier Rust version, it increments a minor version (see Semantic Versioning).
- The twin's worked example (a library released on 2026-08-01 supports Rust releases since 2025-08-01, "which is Rust 1.88") is a dated illustration. The pinned crates declare `rust_version` 1.93.0 (for example google-cloud-gax 1.16.0, google-cloud-auth 1.20.0), except google-cloud-lro 1.12.0, which declares 1.91.0. Use the crate's value, not 1.88.
- Recommended version for new development: the current Rust release, so the runtime stays within supported releases and receives security patches.
- Keep production current: `rustup update` updates Rust, `cargo update` updates dependencies.
- Current MSRV is listed in the google-cloud-rust README (`https://github.com/googleapis/google-cloud-rust/blob/release-20261215/README.md#minimum-supported-rust-version-msrv`); at `release-20261215` it is 1.93.
- Source: https://docs.cloud.google.com/rust/docs/supported-rust-versions (retrieved 2026-12-23; CC BY 4.0)
- Source: https://docs.rs/crate/google-cloud-auth/1.20.0/source/Cargo.toml (retrieved 2026-12-23; google-cloud-auth 1.20.0)
- Source: https://github.com/googleapis/google-cloud-rust/blob/release-20261215/README.md#minimum-supported-rust-version-msrv (retrieved 2026-12-23; pinned at tag release-20261215)

## Related

- [quickstart.md](./quickstart.md)
- [overview.md](./overview.md)
