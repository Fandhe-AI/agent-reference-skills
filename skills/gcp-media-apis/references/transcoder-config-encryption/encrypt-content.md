---
source: https://docs.cloud.google.com/transcoder/docs/how-to/encrypt-content
---

# Encrypt transcoded content (Transcoder API)

The Transcoder API does not create or manage encryption keys or licenses directly; use a third-party digital rights management (DRM) provider. Once encryption keys have been created for your media, pass them to the Transcoder API through Secret Manager. Encryption settings go in `JobConfig` (see [encrypt-content-job-config.md](./encrypt-content-job-config.md)), and the output manifest includes the information required to decrypt the content in your media player.

## Signature / Usage

### Secret JSON format

The secret must contain the encryption key in this JSON format, along with other necessary information (see the DRM protocol documentation for each field; convert from snake case to camel case for JSON).

Adapted (not in the official docs): removed the `//` comments, which are not valid in JSON (their text is listed in Notes), and replaced the ClearKey `"key": "my-key"` with a dummy 128-bit key in 32 hexadecimal digits.

```json
{
  "encryptionKeys": [
    {
      "keyId": "d569cb35bd0548c7a99d92feb381df13",
      "key": "f1967daca83e81f38d80aa741e7b32c2",
      "iv": "8d80aa741e7b32c2f1967daca83e81f3",
      "keyUri": "skd://d569cb35bd0548c7a99d92feb381df13",
      "matchers": [
        {
          "muxStreams": ["ts_fairplay"]
        }
      ]
    },
    {
      "keyId": "44ec248b048c43a6a6ee58a752c6f9f8",
      "key": "f1967daca83e81f38d80aa741e7b32c2",
      "keyUri": "skd://44ec248b048c43a6a6ee58a752c6f9f8",
      "matchers": [
        {
          "muxStreams": [
            "fmp4_widevine_cenc_video",
            "fmp4_widevine_cenc_audio",
            "fmp4_widevine_cbcs_video",
            "fmp4_widevine_cbcs_audio"
          ]
        }
      ]
    },
    {
      "keyId": "8beed229709f480bb6004ec0f33e82d1",
      "key": "ad20cd838f354dcc8a77c443d08ff09f",
      "keyUri": "skd://8beed229709f480bb6004ec0f33e82d1",
      "matchers": [
        {
          "muxStreams": [
            "fmp4_playready_cenc_video",
            "fmp4_playready_cenc_audio",
            "fmp4_playready_cbcs_video",
            "fmp4_playready_cbcs_audio"
          ]
        }
      ]
    },
    {
      "keyId": "3d9dccb479c64adbb6e514790caa7822",
      "key": "00112233445566778899aabbccddeeff",
      "keyUri": "https://example.com/keys/my-key.bin",
      "iv": "8d80aa741e7b32c2f1967daca83e81f3"
    }
  ]
}
```

### Add the key to Secret Manager

1. Using the preceding JSON data, add your encryption key to Secret Manager (Create a secret). Implementing Secret Manager might incur some additional costs.
2. Grant the `secretmanager.secretAccessor` role (`roles/secretmanager.secretAccessor`) on the secret to the `service-PROJECT_NUMBER@gcp-sa-transcoder.iam.gserviceaccount.com` service account so that the Transcoder API can access the secret content.
3. Find the resource name of the secret version you created (for example, `projects/PROJECT_NUMBER/secrets/SECRET_ID/versions/VERSION_ID`); you need it to configure the job.
4. For a ClearKey configuration, the `keyUri` field must reference a URI that the media player has access to. Create a binary file from the key, then upload the file to a public URI (for example, in Cloud Storage):

Adapted (not in the official docs): the command uses the same dummy 32-hexadecimal-digit key instead of the source's `my-key`.

```bash
echo "00112233445566778899aabbccddeeff" | xxd -r -p > my-key.bin
```

## Options / Props

### Supported configurations

| Streaming protocol | Container | DRM system | Encryption scheme |
|---|---|---|---|
| HLS | TS | ClearKey | aes128 |
| HLS | TS | FairPlay | sampleAes |
| HLS | fMP4 | FairPlay | mpegCenc cbcs only |
| MPEG-DASH | fMP4 | Widevine | mpegCenc cenc or cbcs |
| MPEG-DASH | fMP4 | PlayReady | mpegCenc cenc or cbcs |

## Notes

- Source: https://docs.cloud.google.com/transcoder/docs/how-to/encrypt-content (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Adapted from the official docs: the secret JSON example had `//` comments (`// Key for FairPlay configuration.`, `// Key for Widevine configurations.`, `// Key for PlayReady configurations.`, `// Key for all ClearKey configurations.`, `// A URI that the media player can access` and ``// No `matchers` field. This is the default key to use when none of the keys above match.``); the last key (ClearKey) has no `matchers` and is the default key when none of the keys above match.
- Corrected from the official docs: the source's ClearKey entry sets `"key": "my-key"` and creates the binary file with `echo "my-key" | xxd -r -p > my-key.bin`. The DRM protocol reference defines `key` as a "128-bit encryption key represented as 32 hexadecimal digits" (https://docs.cloud.google.com/transcoder/docs/reference/drm, retrieved 2026-11-28), and `xxd -r -p` produces no bytes from `my-key`, so both use the dummy value `00112233445566778899aabbccddeeff` (which `xxd -r -p` turns into 16 bytes).
- All key, key ID and IV values on this page are examples. Real deployments replace them with the keys created with your DRM provider; never use the dummy key for real content.
- If an encryption configuration (for example FairPlay) requires an explicit initialization vector (IV) but none is included, the API uses the value of `keyId` as `iv`.
- The secret holds the encryption keys created with your DRM provider; the source grants access to it to the Transcoder service account (`secretmanager.secretAccessor`).
- Permissive: the source tells you to upload the ClearKey binary key file to a public URI; a public object can be read by anyone who has the URI.
- Recommended players: players based on `HLS.js` for HLS/TS decryption and players based on Shaka Player for DASH/fMP4 decryption. The PlayReady `cenc` scheme is supported on physical machines running Windows 10 with the Microsoft Edge browser, Xbox One (version 1703 or lower), and some non-Windows devices (for example, smart TVs); the PlayReady `cbcs` scheme is only supported on Xbox One version 1709 or higher.
- Encrypted output streams contain modified manifests with the information needed to decrypt the content for playback. The HLS AES-128 / ClearKey, HLS SAMPLE-AES / FairPlay and DASH MPEG-CENC / Widevine manifest examples are not reproduced.
- DRM protocol field reference: https://docs.cloud.google.com/transcoder/docs/reference/drm. Secret Manager itself belongs to the `gcp-security` skill.

## Related

- [encrypt-content-job-config.md](./encrypt-content-job-config.md)
- [config-examples.md](./config-examples.md)
- [stream-mappings.md](./stream-mappings.md)
