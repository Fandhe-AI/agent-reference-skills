---
source: https://docs.cloud.google.com/sensitive-data-protection/docs/supported-file-types
---

# Supported File Types and Scanning Modes

The types of files that Sensitive Data Protection can scan, the scanning modes it uses to analyze them, the file clusters used in discovery operations, and limits on bytes scanned per file.

## Signature / Usage

Sensitive Data Protection relies on file extensions and media (MIME) types to identify the file type and the scanning mode to apply. For example, a `.txt` file is scanned in plain text mode, even if it is structured as a CSV file, which is normally scanned in structured parsing mode.

Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-text (an excerpt of the Python file-inspection function: only the lines that map MIME types to `ByteContentItem` type indexes; the function signature, file reading and API call are left out):

```python
# Select the content type index from the list of supported types.
# https://github.com/googleapis/googleapis/blob/master/google/privacy/dlp/v2/dlp.proto / message ByteContentItem
supported_content_types = {
    None: 0,  # "Unspecified" or BYTES_TYPE_UNSPECIFIED
    "image/jpeg": 1,  # IMAGE_JPEG
    "image/bmp": 2,  # IMAGE_BMP
    "image/png": 3,  # IMAGE_PNG
    "image/svg": 4,  # IMAGE_SVG - Adjusted to "image/svg+xml" for correct MIME type
    "text/plain": 5,  # TEXT_UTF8
    # Note: No specific MIME type for general "image", mapping to IMAGE for any image type not specified
    "image": 6,  # IMAGE - Any image type
    "application/msword": 7,  # WORD_DOCUMENT
    "application/pdf": 8,  # PDF
    "application/powerpoint": 9,  # POWERPOINT_DOCUMENT
    "application/msexcel": 10,  # EXCEL_DOCUMENT
    "application/avro": 11,  # AVRO
    "text/csv": 12,  # CSV
    "text/tsv": 13,  # TSV
}
content_type_index = supported_content_types.get(mime_type, 0)
```

## Options / Props

### Supported file types in inspection and de-identification operations

| File type | File extensions | Limits | Scanning mode | Transformation support |
|---|---|---|---|---|
| `Apache Avro` | avro | [Avro limits](https://docs.cloud.google.com/sensitive-data-protection/limits#avro-limits) | Structured parsing | |
| `Comma- or tab-separated values` | csv, tsv | | Structured parsing | [De-identify content](https://docs.cloud.google.com/sensitive-data-protection/docs/examples-deid-tables) |
| `PDF` | pdf | [PDF limits](https://docs.cloud.google.com/sensitive-data-protection/limits#pdf-word-limits) | Intelligent document parsing | |
| `Text` | asc, brf, c, c++, cc, cpp, cs, css, cxx, dart, eml, go, h, h++, hh, hpp, hs, htm, html, hxx, ini, java, js, json, jsonl, lhs, m, markdown, md, mkd, ml, mli, ocaml, php, pht, phtml, pl, pm, py, pyw, rb, rbw, rc, rs, scala, sh, shtm, shtml, sql, tex, text, txt, vcard, vcs, wml, xhtml, xml, xsd, xsl, yaml, yml | | Plain text | [De-identify content](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.content/deidentify) |
| `Microsoft Word` | docm, docx, dotm, dotx | [Word limits](https://docs.cloud.google.com/sensitive-data-protection/limits#pdf-word-limits) | Intelligent document parsing | |
| `Microsoft Excel` | xlsm, xlsx, xltm, xltx | [Excel limits](https://docs.cloud.google.com/sensitive-data-protection/limits#pdf-word-limits) | Intelligent document parsing | |
| `Microsoft Powerpoint` | potm, potx, pptm, pptx | [Powerpoint limits](https://docs.cloud.google.com/sensitive-data-protection/limits#pdf-word-limits) | Intelligent document parsing | |
| `Image` | bmp, gif, jpe, jpeg, jpg, png, tif, tiff | [TIFF limits](https://docs.cloud.google.com/sensitive-data-protection/limits#tiff-limits) | OCR; image content detection; image content classification | [Redaction](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/projects.image/redact) for all image types except TIFF |
| `Binary` | [Unrecognized file types](https://docs.cloud.google.com/sensitive-data-protection/docs/supported-file-types#unrecognized-file-types) and images that can't be scanned using optical character recognition (OCR), image content detection, or image content classification. | | Binary | |

### Supported file clusters in discovery operations

| File cluster | File extensions | Limits | Scanning mode |
|---|---|---|---|
| `Text` | asc, eml, htm, html, ini, json, jsonL, log, markdown, md, mkd, plist, shtm, shtml, sql, tex, text, txt, vcard, vcs, xsd, xsl | | Plain text |
| `Source Code` | bat, brf, c, c++, cc, cmd, cpp, cs, css, cxx, dart, go, h, hh, hpp, hs, hxx, java, js, lhs, m, ml, ocaml, php, phtm, phtml, pl, ps1, py, pyw, rb, rbw, rc, rs, scala, scpt, scr, script, sh, sql, vb, vbs, wml, xml, yaml, yml | | Plain text |
| `Structured Data` | avro, csv, tsv, proto | | Structured parsing for avro, csv, and tsv files. Plain text parsing for proto files |
| `Rich Documents` | doc, docm, docx, dotm, dotx, pdf, potm, potx, ppt, pptm, pptx, xls, xlsm, xlsx, xltm, xltx | Supported PDF, Microsoft Word, Excel, and Powerpoint files smaller than 30 MiB are scanned. | Intelligent document parsing |
| `Images` | bmp, gif, heic, ico, jpe, jpeg, jpg, pm, png, svg, tif, tiff, webp | Supported images (bmp, gif, jpe, jpeg, jpg, png, tif, and tiff) smaller than 4 MiB are scanned using OCR in [regions that support image scanning](https://docs.cloud.google.com/sensitive-data-protection/docs/locations#image-limitations). TIFF images are subject to the [TIFF limits](https://docs.cloud.google.com/sensitive-data-protection/limits#tiff-limits). | OCR; image content detection; image content classification |
| `Executables` | ac, air, apk, app, appimage, bas, bin, bms, class, cls, com, command, ctl, ctx, dca, ddf, dep, dll, dob, dox, dsr, dsx, dws, exe, frm, frx, gadget, ipa, mpk, oca, ocx, pag, pgx, pif, pyc, res, run, scb, tlb, vbd, vbg, vbl, vbp, vbr, vbw, vbz, vlx, wct, widget, workflow, wsf, x86, x86_64, xap, xbe, xlm | | Not scanned at this time |
| `Archives` | 7z, a, ace, afa, alz, apk, ar, arc, arj, ark, b1, b6z, ba, bh, cab, car, cdx, cfs, cpio, cpt, dar, dd, dgc, dmg, ear, esd, gca, genozip, gz, ha, hki, ice, ima, img, iso, jar, kgb, lha, lpaq#\*, lzh, lzx, mou, pak, paq#\*, paq6, paq7, paq8 and variants, partimg, pea, phar, pim, pit, qda, rar, rk, run, s7z, sda, sea, sen, sfx, shar, shk, sit, sitx, sqx, swm, tar, tar.bz2, tar.gz, tar.lz4, tar.lzma, tar.xz, tar.z, tgz, uc, uc0, uc2, uca, ucn, ue2, uha, ur2, war, wim, xar, xp3, yz1, zip, zipx, zoo, zpaq, zz | | Sensitive Data Protection scans files within archives that have these file extensions: bz2, cpio, gz, jar, lz4, lzma, tar, tar.bz2, tar.gz, tar.lz4, tar.lzma, tar.xz, tar.z, xz, z, zip. The scanning mode used for each file depends on the type of the file. |
| `Multimedia` | 3g2, 3gp, 8svx, aa, aac, aax, act, aiff, alac, amr, amv, ape, asf, au, avi, awb, cda, drc, dss, dvf, f4a, f4b, f4p, f4v, flac, flv, gif, gifv, gsm, iklax, ivs, M2TS, m2v, m4a, m4b, m4p, m4p (with DRM), m4v, mkv, mmf, mng, mogg, mov, movpkg, mp2, mp3, mp4, mpc, mpe, mpeg, mpg, mpv, msv, MTS, mxf, nmf, nsv, oga, ogg, ogv, opus, qt, ra, raw, rf64, rm, rmvb, roq, sln, svi, TS, tta, viv, vob, voc, vox, wav, webm, wma, wmv, wv, yuv | | Not scanned at this time |
| `AI Models` | caffemodel, ckpt, coreml, dlc, ggjt, ggmf, ggml, gguf, h5, keras, llamafile, mar, mleap, nc, npy, npz, onnx, pb, pkl, prompt, pt, pt2, pte, pth, ptl, safetensors, surml, tflite, tfrecords | | Not scanned at this time |
| `Unknown` | Any other file not within another cluster. | These are files that lack extensions or use common but non-standard extensions, like .dat or .1 or .2 | Not scanned at this time |

### Scanning modes

| Scanning mode | Notes | Additional location details to be provided |
|---|---|---|
| Binary | If a file fails to be parsed as any other type, it will be converted to UTF_8 and scanned as text. Binary scanning affects detection quality. |   |
| Intelligent document parsing | Documents are parsed with text extracted from formatting. Embedded images are scanned using OCR in [regions that support it](https://docs.cloud.google.com/sensitive-data-protection/docs/locations#image-limitations). Outside these regions, images are scanned as binary files. | [`DocumentLocation`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/InspectResult#DocumentLocation) |
| Metadata extraction | All files scanned from Cloud Storage will have [`metadata`](https://docs.cloud.google.com/storage/docs/metadata) scanned in addition to the contents of the file. | [`MetadataLocation`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/InspectResult#MetadataLocation) |
| Optical character recognition (OCR) | In [regions that support image scanning](https://docs.cloud.google.com/sensitive-data-protection/docs/locations#image-limitations), Sensitive Data Protection uses OCR to find text-based infoTypes in images. | [`ImageLocation`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/InspectResult#ImageLocation) |
| Image content detection | In regions that support image scanning, Sensitive Data Protection can analyze image pixels and features directly, rather than text extracted from images. This scanning mode focuses on locating a specific item within the image and produces a bounding box around it. For example, this scanning mode can detect a person or a barcode at a specific location in an image. Sensitive Data Protection uses this scanning mode for any [object infoTypes](https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference#objects-images) that are specified in the inspection or redaction configuration. | [`ImageLocation`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/InspectResult#ImageLocation) |
| Image content classification | In regions that support image scanning, Sensitive Data Protection can analyze image pixels and features directly, rather than text extracted from images. This scanning mode analyzes the entire image to assign a single theme or category and produces a label or classification. Sensitive Data Protection uses this scanning mode for any [image context infoType detectors](https://docs.cloud.google.com/sensitive-data-protection/docs/infotypes-reference#image-context) that are specified in the inspection or redaction configuration. | [`ImageLocation`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/InspectResult#ImageLocation) |
| Plain text |  | No additional details |
| Structured parsing | Structural information is used to influence findings. In this scanning mode, Sensitive Data Protection uses the header information for context. It performs a cross-row and cross-column analysis to find correlated data. For example, this scanning mode can identify a street address whose components are distributed across multiple columns in a row. The scan results contain structural information, such as the row that contains the finding and the name of the column. Findings don't cross a table's cell boundaries. | [`RecordLocation`](https://docs.cloud.google.com/sensitive-data-protection/docs/reference/rest/v2/InspectResult#RecordLocation) |

## Notes

- Each scanning mode provides additional location details in inspection findings. For TIFF images, the `ImageLocation` object also includes a `pageNumber` field, which identifies the page that contains the finding. Page numbers start at 0.
- To scan a CSV or TSV file in structured parsing mode, make sure that the file's delimiter matches its file extension: a `.csv` file must be comma-delimited, and a `.tsv` file must be tab-delimited.
- During discovery, files are organized into file clusters. Not all detected files are scannable. Files might move between file clusters as support expands, and the discovery service might begin to scan files that were previously not scanned; you are billed as described in Discovery pricing (https://cloud.google.com/sensitive-data-protection/pricing#data_profiling_pricing).
- Unrecognized files in a Cloud Storage storage scan: by default scanned as a binary file (the content is converted to UTF_8 and scanned as plain text). In a discovery scan, an unrecognized file is not scanned. To skip files, specify an exclusion list with `CloudStorageOptions.file_set.regex_file_set.exclude_regex`.
- Limits on bytes scanned per file: in the Google Cloud console turn on sampling; in the API set `bytes_limit_per_file` or `bytesLimitPerFilePercent`. Sampling isn't supported in OCR and intelligent parsing modes: when Image, Microsoft Excel, Microsoft PowerPoint, Microsoft Word and PDF files are scanned in OCR or intelligent document parsing mode, the byte limits are ignored. If you scan these files in binary mode, the limits apply.
- Structured parsing may revert to binary scanning mode (without the structured enhancements) if the file or header is corrupted, or if size limits such as `bytesLimitPerFile` and `bytesLimitPerFilePercent` are too small (for example not large enough to include a full block header and at least one row of valid data).
- Sampling start position: starting from the top of the file helps ensure the block header is in the sample. Example from the source: an Avro file with 50 KB block headers and 2 MB data blocks; with a random start and a sample smaller than a data block the header may be missed, and increasing the sample size to 2.05 MB helps prevent reverting to binary parsing mode.
- Sensitive Data Protection was formerly Cloud Data Loss Prevention (Cloud DLP). The API stays `dlp.googleapis.com`.
- Cloud Storage itself (buckets, object metadata) is covered by the `gcp-storage` skill; this page covers only the Sensitive Data Protection scanning side.
- Snippet taken from https://docs.cloud.google.com/sensitive-data-protection/docs/inspecting-text
- Source: https://docs.cloud.google.com/sensitive-data-protection/docs/supported-file-types (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [inspecting-text.md](./inspecting-text.md)
- [inspecting-structured-text.md](./inspecting-structured-text.md)
- [concepts-templates.md](./concepts-templates.md)
