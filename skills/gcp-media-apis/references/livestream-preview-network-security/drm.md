---
source: https://docs.cloud.google.com/livestream/docs/reference/drm
---

# DRM protocol reference (EncryptionConfig)

Protocol buffer message reference for the Live Stream API DRM package `google.cloud.video.livestream.drm.v1`: the details required to encrypt a stream (`EncryptionConfig`, `EncryptionKey`, `EncryptionKeyMatcher`). Field names are the proto snake_case names written in the source.

## Signature / Usage

The source page is a proto reference with no code. The Transcoder API page on encrypting content shows a JSON object with the same structure in camelCase (`encryptionKeys`, `keyId`, `key`, `iv`, `keyUri`, `matchers.muxStreams`); it is the format of the Transcoder API secret, and whether the Live Stream API expects the same JSON is not confirmed in the Live Stream source. Snippet taken from https://docs.cloud.google.com/transcoder/docs/how-to/encrypt-content (excerpt: the opening of the "Example JSON" block and its first key entry, for FairPlay; the Widevine, PlayReady and ClearKey entries and the closing brackets are left out; `//` comments are in the source, so this is not valid JSON as written):

```text
{
  "encryptionKeys": [
    {
      // Key for FairPlay configuration.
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
```

## Options / Props

### EncryptionConfig

Details required to encrypt a stream.

| Field | Type | Label | Description |
|---|---|---|---|
| encryption_keys | EncryptionKey | repeated | List of encryption keys and associated information. |

### EncryptionKey

A single encryption key and associated information.

| Field | Type | Label | Description |
|---|---|---|---|
| key_id | string |   | Unique identifier for the key, as identified by your DRM provider, represented as 32 hexadecimal digits in UUID 8-4-4-4-12 format (for example, d569cb35-bd05-48c7-a99d-92feb381df13) or plain 32 hexadecimal digits (for example, d569cb35bd0548c7a99d92feb381df13). |
| key_uri | string |   | URI of the key. This URI is inserted into the M3U8 header. |
| key | string |   | 128-bit encryption key represented as 32 hexadecimal digits (for example, `f828863735a2d93fd538f4b8e9b8bd80`). |
| iv | string |   | 128-bit encryption IV represented as 32 hexadecimal digits (for example, `217719cae3ffc905b62a248956c9321f`). |
| matchers | EncryptionKeyMatcher | repeated | A list of rules indicating which muxStream(s) in your channel should use this key. A muxStream will use the first matching key it finds. If this field is omitted, all muxStreams will treat the key as a match. |

### EncryptionKeyMatcher

A single rule indicating which muxStream(s) in your channel should use the key.

| Field | Type | Label | Description |
|---|---|---|---|
| mux_streams | string | repeated | A list of muxStream IDs which should use the key. |

## Notes

- `key` and `iv` are 128-bit encryption key material represented as 32 hexadecimal digits; the values in the source are examples.
- A muxStream uses the first matching key it finds; omitting `matchers` makes the key match every muxStream.
- `key_uri` is inserted into the M3U8 header.
- Where `EncryptionConfig` is attached in a channel is not shown on this page.
- The source also has the generic proto "Scalar Value Types" table (double, float, int32, int64, uint32, uint64, sint32, sint64, fixed32, fixed64, sfixed32, sfixed64, bool, string, bytes), not reproduced; the fields of these messages use only `string` and the message types above.
- Live Stream has no local Discovery document, so the proto names are copied from the source only.
- The Transcoder page says "The Transcoder API requires your secret to contain the encryption key in the following JSON format" and "Note that you need to convert from snake case to camel case for JSON format."; Secret Manager is covered by `gcp-security`.
- Source: https://docs.cloud.google.com/livestream/docs/reference/drm (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)
- Snippet taken from https://docs.cloud.google.com/transcoder/docs/how-to/encrypt-content (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [preview-input-streams.md](./preview-input-streams.md)
