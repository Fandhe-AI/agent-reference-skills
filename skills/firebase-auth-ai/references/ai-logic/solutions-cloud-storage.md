---
source: https://firebase.google.com/docs/ai-logic/solutions/cloud-storage
---

# Send files with Cloud Storage for Firebase URLs

Include images, PDFs, video, or audio in a multimodal request by their `gs://` URL instead of inline data. **This works only with the Agent Platform Gemini API (formerly Vertex AI).**

## Signature / Usage

1. Set up Cloud Storage for Firebase: create or import a bucket, apply [Security Rules](https://firebase.google.com/docs/storage/security), and add the Storage client library to the app ([Web setup](https://firebase.google.com/docs/storage/web/start)).
2. [Upload the file](https://firebase.google.com/docs/storage/web/upload-files). The upload assigns a MIME type (auto-detected, or set by you) and a `gs://` URL.
3. Send the MIME type and URL in a `fileData` part. This works with non-streaming and streaming requests and with chat.

`model` comes from the [getting started guide](./get-started.md), created with `AgentPlatformBackend`.

### Option 1: from a Storage reference

Use this right after uploading. `storage` and `file` come from your app.

Adapted (not in the official docs): check that `contentType` is set before building the part.

```javascript
// Upload an image file using Cloud Storage for Firebase.
const storageRef = ref(storage, "image.jpg");
const uploadResult = await uploadBytes(storageRef, file);

// Get the MIME type and Cloud Storage for Firebase URL.
// toString() is the simplest way to construct the Cloud Storage for Firebase URL
// in the required format.
const mimeType = uploadResult.metadata.contentType;
if (!mimeType) throw new Error("The uploaded file has no contentType.");
const storageUrl = uploadResult.ref.toString();

// Construct the imagePart with the MIME type and the URL.
const imagePart = { type: "fileData", fileData: { mimeType, fileUri: storageUrl }};

// To generate text output, call generateContent with the prompt and imagePart.
const result = await model.generateContent([prompt, imagePart]);
console.log(result.response.text());
```

### Option 2: explicit MIME type and URL

Use this when you already know both values. It also works without the Storage client library.

```javascript
const prompt = "What's in this picture?";
// Construct an imagePart that explicitly includes the MIME type and Cloud Storage for Firebase URL values.
const imagePart = { type: "fileData", fileData: { mimeType: "image/jpeg", fileUri: "gs://bucket-name/path/image.jpg" }};

// To generate text output, call generateContent with the prompt and imagePart.
const result = await model.generateContent([prompt, imagePart]);
console.log(result.response.text());
```

## Options / Props

### URL support by provider

| Provider | Files by URL |
| --- | --- |
| Agent Platform Gemini API | Cloud Storage for Firebase URLs (this page), plus other URL types |
| Gemini Developer API | No Cloud Storage URLs; a YouTube video URL is accepted |

The full list is in [input file requirements](./input-file-requirements.md).

### Requirements for files and URLs

| Requirement | Detail |
| --- | --- |
| File | Meets the MIME type and size rules in [input file requirements](./input-file-requirements.md) |
| Bucket | A Cloud Storage for Firebase bucket (visible in the Firebase console), in the same Firebase project as the app |
| URL | Starts with `gs://`; a "browser" URL (such as an image found on the internet) does not work |
| Access | Security Rules must allow access to the file |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/solutions/cloud-storage (retrieved 2026-12-23)
- **Important:** the maximum request size for Firebase AI Logic SDKs is **20 MB**; larger requests get HTTP 413. If a file would push the request over 20 MB, pass it by URL. Small files can go inline, but base64 encoding increases the size.
- The requirements above apply to Cloud Storage for Firebase URLs. The other URL types that the Agent Platform accepts are described in [input file requirements](./input-file-requirements.md).
- Adapted: `FileData.mimeType` is a required `string` in `@firebase/ai` 3.2.0, so Option 1 stops if the upload result has no `contentType`.
- `ref` and `uploadBytes` are Cloud Storage SDK functions; the official snippet does not show their imports.

### Security Rules

- **Public rules** let any user or client access the file. **Caution:** use them only to get started and during early prototyping (unless the files are meant to be wholly public).
- **Robust rules** ([content-owner access](https://firebase.google.com/docs/rules/basics#content-owner_only_access), strongly recommended) make Firebase check that the signed-in user or client may access the file before the call goes through. Apply them once you start seriously developing, and especially before production.

### Why use Cloud Storage

- Interrupted uploads and downloads resume where they stopped, which helps on poor networks.
- An uploaded file can be reused in later requests without uploading again.
- Security Rules restrict who can upload, download, or delete files.
- The same files can be processed server-side with the Google Cloud Storage APIs.

## Related

- [Input file requirements](./input-file-requirements.md)
- [Analyze images](./analyze-images.md)
- [Get started](./get-started.md)
