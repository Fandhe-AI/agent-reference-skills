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

A Win32 call, from the `counter` sample (enable the Cargo feature `Win32_System_Performance`):

```rust
fn main() -> windows::core::Result<()> {
    use windows::{Win32::System::Performance::*, core::*};

    fn check(status: u32) -> Result<()> {
        HRESULT(status as i32).ok()
    }

    unsafe {
        let mut query = PDH_HQUERY::default();
        check(PdhOpenQueryW(None, 0, &mut query))?;

        let mut counter = PDH_HCOUNTER::default();
        check(PdhAddEnglishCounterW(
            query,
            w!("\\Processor(_Total)\\% Processor Time"),
            0,
            &mut counter,
        ))?;

        // Rate counters need an initial sample before they can produce a value.
        check(PdhCollectQueryData(query))?;

        for _ in 0..10 {
            std::thread::sleep(std::time::Duration::from_secs(1));
            check(PdhCollectQueryData(query))?;

            let mut value = PDH_FMT_COUNTERVALUE::default();
            check(PdhGetFormattedCounterValue(
                counter,
                PDH_FMT_DOUBLE,
                None,
                &mut value,
            ))?;
            check(value.CStatus)?;
            println!("{:.2}%", value.Anonymous.doubleValue);
        }

        check(PdhCloseQuery(query))
    }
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
- Source: https://github.com/microsoft/windows-rs/releases/tag/101 and https://github.com/microsoft/windows-rs/blob/101/crates/libs/windows/readme.md (the `toml` block and the `XmlDocument` block above are from the README; fetched 2026-12-23)
- Source: https://github.com/microsoft/windows-rs/blob/101/crates/samples/windows/counter/src/main.rs (the `PdhOpenQueryW` block above; fetched 2026-12-24)

## Related

- [ComPtr / winrt::com_ptr](./com-smart-pointers.md)
