---
source: https://docs.cloud.google.com/dataflow/docs/support/beam-runtime-support
---

# Apache Beam runtime support

Tables of the Java, Python and Go runtime versions supported by each Apache Beam SDK release on Dataflow.

## Signature / Usage

To determine the earliest supported Go version for an Apache Beam SDK release, review the SDK's `go.mod` file. Replace `BEAM_SDK_VERSION` with the Apache Beam SDK version number, such as `2.78.0`.

```text
https://raw.githubusercontent.com/apache/beam/vBEAM_SDK_VERSION/sdks/go.mod
```

## Options / Props

### Supported Java versions

| Apache Beam releases | Supported Java versions |
|---|---|
| 2.74.0-2.78.0 | 11, 17, 21, 25 |
| 2.69.0-2.73.0 | 8, 11, 17, 21, 25 |
| 2.52.0-2.68.0 | 8, 11, 17, 21 |
| 2.37.0-2.51.0 | 8, 11, 17 |
| 2.29.0-2.36.0 | 8, 11 |
| 2.28.0 or earlier | 8 |

### Supported Python versions

| Apache Beam releases | Supported Python versions |
|---|---|
| 2.78.0 | 3.11, 3.12, 3.13, 3.14 |
| 2.73.0-2.77.0 | 3.10, 3.11, 3.12, 3.13, 3.14 |
| 2.70.0-2.72.0 | 3.10, 3.11, 3.12, 3.13 |
| 2.69.0 | 3.9, 3.10, 3.11, 3.12, 3.13 |
| 2.61.0-2.68.0 | 3.9, 3.10, 3.11, 3.12 |
| 2.57.0-2.60.0 | 3.8, 3.9, 3.10, 3.11, 3.12 |
| 2.49.0-2.56.0 | 3.8, 3.9, 3.10, 3.11 |
| 2.47.0-2.48.0 | 3.7, 3.8, 3.9, 3.10, 3.11 |
| 2.43.0-2.46.0 | 3.7, 3.8, 3.9, 3.10 |
| 2.39.0-2.42.0 | 3.7, 3.8, 3.9 |
| 2.37.0-2.38.0 | 3.6, 3.7, 3.8, 3.9 |
| 2.25.0-2.36.0 | 3.6, 3.7, 3.8 |
| 2.23.0-2.24.0 | 2.7, 3.5, 3.6, 3.7, 3.8 |
| 2.16.0-2.22.0 | 2.7, 3.5, 3.6, 3.7 |
| 2.14.0-2.15.0 | 2.7, 3.5 (beta), 3.6 (beta), 3.7 (beta) |
| 2.12.0-2.13.0 | 2.7, 3.5 (alpha), 3.6 (alpha), 3.7 (alpha) |
| 2.11.0 | 2.7, 3.5 (alpha) |
| 2.10.0 or earlier | 2.7 |

### Earliest supported Go version

| Apache Beam releases | Supported Go versions |
|---|---|
| 2.73.0-2.78.0 | 1.26 or later |
| 2.69.0-2.72.0 | 1.25 or later |
| 2.64.0-2.68.0 | 1.23 or later |
| 2.63.0 | 1.22.10 or later |
| 2.59.0-2.62.0 | 1.21 or later |
| 2.50.0-2.58.0 | 1.20 or later |
| 2.46.0-2.49.0 | 1.19 or later |
| 2.40.0-2.45.0 | 1.18 or later |
| 2.39.0 or earlier | 1.16 or later |

## Notes

- The Go SDK recommendation is to use the latest version of Go. Go is compiled ahead of time to machine code and does not rely on a virtual machine or interpreter.
- Apache Beam 2.78.0 doesn't support Python 3.10; 2.77.0 is the last listed release that does.
- Python 2 appears in the older rows of the Python table as written in the source; the Python quickstart states: "Dataflow no longer supports pipelines using Python 2." (https://docs.cloud.google.com/dataflow/docs/guides/create-pipeline-python, retrieved 2026-11-28).
- Versions are copied exactly as the source writes them.
- Snippet is the `go.mod` URL pattern shown in the source.
- Source: https://docs.cloud.google.com/dataflow/docs/support/beam-runtime-support (retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)

## Related

- [create-pipeline-python.md](./create-pipeline-python.md)
- [setting-pipeline-options.md](./setting-pipeline-options.md)
