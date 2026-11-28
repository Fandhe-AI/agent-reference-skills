---
source: https://docs.cloud.google.com/transcoder/docs/how-to/encrypt-content
---

# Encryption settings in the Transcoder job config

Encryption settings are specified using objects in the `encryptions` array at the `JobConfig` level. A unique identifier (`id`) is assigned to each configuration. Each `muxStream` uses an identifier (`encryptionId`) to indicate which encryption configuration to use, or omits that field to remain unencrypted. The key itself comes from a Secret Manager secret version (see [encrypt-content.md](./encrypt-content.md)).

## Signature / Usage

### JSON format

The source shows the format as an annotated schema (comments and type names), so it is in a `text` fence:

```text
{
  // Other JobConfig settings.

  "encryptions": [
    {
      // Identifier for this encryption configuration, to be specified in muxStream(s).
      "id": string,
      // Configuration for secrets stored in Google Secret Manager.
      "secretManagerKeySource": {
        // The name of the Secret Version containing the encryption key.
        // `projects/{project}/secrets/{secret_id}/versions/{version_number}`
        // Using {version_number} of `latest` is not supported.
        "secretVersion": string
      },
      // DRM system(s) that will be used. At least one must be specified. If a DRM system
      // is omitted, it will be considered disabled.
      "drmSystems": {
        // Widevine configuration.
        "widevine": {},
        // FairPlay configuration.
        "fairplay": {},
        // PlayReady configuration.
        "playready": {},
        // ClearKey configuration.
        "clearkey": {}
      },
      // Union field encryption_mode can be only one of the following:
      // Configuration for HLS AES-128 encryption.
      "aes128": {},
      // Configuration for HLS SAMPLE-AES encryption.
      "sampleAes": {},
      // Configuration for MPEG-DASH Common Encryption (MPEG-CENC).
      "mpegCenc": {
        // Specify the encryption scheme. Supported schemes:
        // - `cenc` - AES-CTR subsample
        // - `cbcs`- AES-CBC subsample pattern
        "scheme": string
      }
      // End of list of possible types for union field encryption_mode.
    }
    // Any other encryption configurations.
  ],
  "muxStreams": [
    {
      // Unique identifier for the muxStream.
      "key": string,
      // Identifier of the encryption configuration for the muxStream.
      "encryptionId": string
      // ... other muxStream settings.
    }
    // Other muxStreams.
  ],

  // Other JobConfig settings.
}
```

After you know the JSON configuration you want to use, create a job as normal (https://docs.cloud.google.com/transcoder/docs/how-to/jobs#create_jobs).

## Notes

- Source: https://docs.cloud.google.com/transcoder/docs/how-to/encrypt-content (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- `secretVersion` cannot use `latest` as the version number.
- At least one DRM system must be specified; an omitted DRM system is considered disabled. `aes128`, `sampleAes` and `mpegCenc` are a union (`encryption_mode`): set only one of them. `mpegCenc.scheme` is `cenc` (AES-CTR subsample) or `cbcs` (AES-CBC subsample pattern).
- Omitted blocks: the full ClearKey example (AES-128 muxStreams in HLS manifests, MPEG-CENC `cenc` and `cbcs` muxStreams in DASH manifests) and the FairPlay / PlayReady / Widevine example (FairPlay / SAMPLE-AES, Widevine / MPEG-CENC and PlayReady / MPEG-CENC muxStreams; Widevine and PlayReady muxStreams in both HLS and DASH manifests).
- `JobConfig` reference: https://docs.cloud.google.com/transcoder/docs/reference/rest/v1/JobConfig

## Related

- [encrypt-content.md](./encrypt-content.md)
- [config-examples.md](./config-examples.md)
