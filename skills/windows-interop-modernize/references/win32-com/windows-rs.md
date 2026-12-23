# windows-rs

The `windows` crate is Microsoft's official Rust binding to the Windows API surface (Win32, WinRT, and COM), generated from the same `win32metadata`/`winmd` sources used by CsWin32. It exposes Windows APIs under hierarchical modules such as `windows::Win32::...`.

## Signature / Usage

```toml
[dependencies]
windows = { version = "0.101", features = ["Data_Xml_Dom"] }
```

```rust
use windows::{core::*, Data::Xml::Dom::XmlDocument};

fn main() -> Result<()> {
    init_mta()?;
    let document = XmlDocument::new()?;
    document.LoadXml(h!("<message>Hello, Windows!</message>"))?;
    println!("{}", document.GetXml()?.display());
    Ok(())
}
```

## Options / Props

| Name | Description |
|------|-------------|
| `windows::Win32::*` | Direct bindings to low-level Win32 functions, structs, and constants |
| `windows::core::*` | Core types: `Result`, `HRESULT`, `HSTRING`, `w!` macro for `PCWSTR` literals |
| Cargo feature flags | Each Windows namespace/module must be enabled explicitly as a Cargo feature (keeps binaries small) |
| COM interop | Generated interfaces implement `windows::core::Interface`, analogous to `IUnknown::QueryInterface`/smart-pointer patterns in C++ |

## Notes

- Feature discovery: use the crate's online feature search (`microsoft.github.io/windows-rs/features`) to find the Cargo feature name for a given Win32 API.
- Most raw Win32 calls in the bindings are `unsafe`; the crate wraps COM activation/lifetime in safe `Result`-returning helpers where practical.
- Distinct from `windows-sys` (a lower-level, `unsafe`-only sibling crate with no `Result`/COM ergonomics) and from CsWin32 (C#/.NET only).
- The latest stable release of the `windows` crate is 0.101.0 (release tag `101`), and it requires Rust 1.85 or later.
- Release 101: `VARIANT` and `PROPVARIANT` no longer clear themselves on drop (`windows`), so code that relied on the automatic cleanup can now leak the held resources.
- Release 101: COM implementations made with `#[implement]` now require `'static + Send + Sync` (`windows-implement`), and `Weak` is no longer `Send` or `Sync` (`windows-core`).
- The crate README says to prefer a focused crate when one covers the task, and to use `windows` for a broad, pre-generated API or `windows-bindgen` for project-specific bindings.
- Source: https://github.com/microsoft/windows-rs/releases/tag/101 and https://github.com/microsoft/windows-rs/blob/101/crates/libs/windows/readme.md (both code blocks above are from the README; fetched 2026-12-23)

## Related

- [ComPtr / winrt::com_ptr](./com-smart-pointers.md)
