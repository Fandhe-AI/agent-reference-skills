# Cargo

Cargo is Rust's official package manager and build tool. It manages dependencies from [crates.io](https://crates.io), runs tests, benchmarks, and build scripts.

## Common Commands

```bash
cargo new my_project       # create a new binary project
cargo new --lib my_lib     # create a library project
cargo build                # compile (debug)
cargo build --release      # compile with optimizations
cargo run                  # build and run
cargo test                 # run tests
cargo doc --open           # build and open documentation
cargo clean                # remove build artifacts
```

## Cargo.toml — Project Manifest

```toml
[package]
name    = "my_project"
version = "0.1.0"
edition = "2024"

[dependencies]
serde = { version = "1", features = ["derive"] }
rand  = "0.10"

[dev-dependencies]
# dependencies only for tests / examples
pretty_assertions = "1"

[build-dependencies]
# dependencies for build scripts
cc = "1"
```

## Conventions

```
my_project/
  Cargo.toml
  Cargo.lock       # exact dependency versions
  src/
    main.rs        # binary entry point
    lib.rs         # library entry point (optional)
  tests/           # integration tests
  examples/        # runnable examples (cargo run --example name)
  benches/         # benchmarks
  build.rs         # build script (optional)
```

## Build Scripts

`build.rs` runs before compilation — useful for code generation or linking native libraries:

```rust
// build.rs
fn main() {
    println!("cargo:rustc-link-lib=ssl");
}
```

## Notes

- The Cargo FAQ says `cargo new` defaults to tracking `Cargo.lock` in version control, and whether you do depends on the needs of your package.
- Feature flags: `cargo build --features "feat1 feat2"`.
- Workspace: group multiple packages under one `[workspace]` in a root `Cargo.toml`.
- Source: https://doc.rust-lang.org/rust-by-example/cargo.html (pinned: https://github.com/rust-lang/rust-by-example/blob/dcc14f912bf8790792a2df082eddc82ab2539229/src/cargo.md and its subsections, rust-by-example@dcc14f9, retrieved 2026-12-26)
- Condensed summary; code examples are abridged or illustrative, not verbatim.

## Related

- [11-crates.md](./11-crates.md)
- [21-testing.md](./21-testing.md)
- [24-meta.md](./24-meta.md)
