# Unstable Features

Unstable features are experimental Cargo capabilities available only on the **nightly toolchain**. They allow community testing before stabilization. Features with no major concerns are stabilized and appear on stable 6–12 weeks later.

## How to Enable

### New Cargo.toml Syntax

```toml
cargo-features = ["test-dummy-unstable"]

[package]
name = "my-package"
version = "0.1.0"
```

### Command-Line Flags

```bash
cargo +nightly build --artifact-dir=out -Z unstable-options
cargo +nightly build -Z mtime-on-use
```

### Config File

```toml
# .cargo/config.toml
[unstable]
mtime-on-use = true
build-std = ["core", "alloc"]
```

List all available `-Z` flags:

```bash
cargo -Z help
```

## Key Unstable Features

### Build and Compilation

| Feature | Description |
|---------|-------------|
| `build-std` | Compile the standard library from source instead of using pre-built binaries |
| `build-std-features` | Configure standard library features when using `build-std` |
| `mtime-on-use` | Update file modification times for better cache management |
| `panic-abort-tests` | Compile tests with `panic = "abort"` strategy |
| `host-config` | Separate configuration for host and target build platforms |
| `checksum-freshness` | Use checksums instead of mtimes to detect stale build artifacts |
| `build.fingerprint` | Config: select `mtime` (default) or `content` for detecting source input changes |

### Resolver and Dependencies

| Feature | Description |
|---------|-------------|
| `minimal-versions` | Force resolver to use the lowest compatible versions (for testing minimum version compliance) |
| `direct-minimal-versions` | Use minimum versions for direct dependencies only |
| `avoid-dev-deps` | Skip downloading dev-dependencies when not needed |
| `public-dependency` | Mark dependencies as `public` or `private` to control re-exports |
| `msrv-policy` | MSRV-aware resolver and version selection |
| `prerelease` | Allow `update --precise` to select pre-release versions not named by `Cargo.toml` |
| `builtin-dependencies` | Declare standard library crates as dependencies (`std = { builtin = true }`), pairs with `-Zbuild-std` |
| `feature-metadata` | Define features with a metadata table (`foo = { enables = [] }`, `doc` field) |

### Output and Artifacts

| Feature | Description |
|---------|-------------|
| `artifact-dir` | Copy built artifacts to a specified directory after build |
| `unit-graph` | Output JSON of Cargo's internal dependency compilation graph |
| `artifact-dependencies` | Depend on binary/library artifacts for use at build time |

### Documentation

| Feature | Description |
|---------|-------------|
| `rustdoc-map` | Map external documentation links to custom URLs (e.g., docs.rs) |
| `scrape-examples` | Include workspace example code in generated documentation |
| `output-format` | Generate documentation in JSON format |

### Paths and Environment

| Feature | Description |
|---------|-------------|
| `per-package-target` | Set `--target` per package via `forced-target` in `Cargo.toml` |

### Advanced

| Feature | Description |
|---------|-------------|
| `gitoxide` | Use the `gitoxide` library instead of `git2` for git operations |
| `script` | Run single-file `.rs` packages directly (`cargo +nightly script my-script.rs`) |
| `gc` | Global cache garbage collection with configurable frequency |
| `mem-stats` | `-Zmem-stats` adds a peak memory usage per build unit table to the `--timings` report (Unix and Windows) |
| `hint-min-opt-level` | `-Zhint-min-opt-level` enables `[hints] min-opt-level = 0..3`, the lowest `opt-level` Cargo uses to build that package |

```bash
cargo +nightly -Zmem-stats build --timings
```

```toml
[hints]
min-opt-level = 2
```

Other additions in the 1.101 reference:

- `build-std=always`: build-std is migrating to configuration keys that will replace `-Zbuild-std`.
- `feature-metadata`: `cargo metadata --format-version 1` also includes a `features_v2` field.
- Builtin dependencies can be referred to in a Package ID spec as `builtin://.#<name>` (for example `builtin://.#core`).
- Pre-release matching also applies when matching `[patch]` entries against dependency requirements.

```toml
[build]
build-std = { when = "always", crates = "std" }
```

## Example: artifact-dir

```bash
cargo +nightly build --artifact-dir=out -Z unstable-options
# Built artifacts are copied to out/
```

## Example: build-std

```toml
# .cargo/config.toml
[unstable]
build-std = ["core", "alloc"]

[build]
target = "thumbv7em-none-eabihf"
```

```bash
cargo +nightly build -Z build-std
```

## Notes

- Unstable features require the `nightly` toolchain. Use `rustup install nightly` if needed.
- Feature availability and behavior can change without notice.
- Check the official [Unstable Features page](https://doc.rust-lang.org/cargo/reference/unstable.html) for the current status of each feature and links to tracking issues.
- Some unstable features eventually become default behavior without explicit opt-in after stabilization.

### Stabilized or removed (as of Rust 1.101)

- `lockfile-path` (`resolver.lockfile-path`): stabilized in 1.97.0.
- `build.warnings` config field: stabilized in 1.97.
- `update-breaking`: the `cargo update -Zunstable-options --breaking` flag was removed in 1.99-nightly.
- `build-dir-new-layout`: stabilized in 1.100.0.
- `[lints.cargo]` (Cargo's linting system): stabilized in 1.100.
- `min-publish-age`: stabilized in 1.100.
- `trim-paths` profile option: stabilized in 1.101; see [reference-profiles.md](./reference-profiles.md).
- The unstable feature previously listed as `precise-pre-release` appears as `prerelease` in the Cargo reference at 1.100.0.

- Source: https://doc.rust-lang.org/cargo/reference/unstable.html (pinned: https://raw.githubusercontent.com/rust-lang/cargo/6b5fa4792519f6f5da5af5cc67d7f00ae8170532/doc/book/src/reference/unstable.md, cargo@6b5fa47, retrieved 2026-12-26)

## Related

- [reference-resolver.md](./reference-resolver.md)
- [reference-profiles.md](./reference-profiles.md)
- [reference-build-scripts.md](./reference-build-scripts.md)
- [commands.md](./commands.md)
