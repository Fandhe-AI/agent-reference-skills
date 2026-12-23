---
source: https://firebase.google.com/docs/ai-logic/analyze-documents
---

# Analyze documents

Generate text from text and PDFs, inline (base64) or via URL. Analyze diagrams, charts, and tables, extract structured information, answer questions, summarize, or transcribe documents (PDF or plain text) preserving layout.

## Signature / Usage

Adapted (not in the official docs): take the base64 part with `split(',')[1]` and the first file with `files[0]`.

```javascript
import { initializeApp } from "firebase/app";
import { getAI, getGenerativeModel, GoogleAIBackend } from "firebase/ai";

// TODO(developer): Replace the following with your app's Firebase configuration
// See: https://firebase.google.com/docs/web/learn-more#config-object
const firebaseConfig = {
  // ...
};

// Initialize FirebaseApp
const firebaseApp = initializeApp(firebaseConfig);

// Initialize the Gemini Developer API backend service.
const ai = getAI(firebaseApp, { backend: new GoogleAIBackend() });

// Create a `GenerativeModel` instance with a model that supports your use case.
const model = getGenerativeModel(ai, { model: "gemini-4-hydrogen" });


// Converts a File object to a Part object.
async function fileToGenerativePart(file) {
  const base64EncodedDataPromise = new Promise((resolve) => {
    const reader = new FileReader();
    reader.onloadend = () => resolve(reader.result.split(',')[1]);
    reader.readAsDataURL(file);
  });
  return {
    type: "inlineData",
    inlineData: { data: await base64EncodedDataPromise, mimeType: file.type },
  };
}

async function run() {
  // Provide a text prompt to include with the PDF file
  const prompt = "Summarize the important results in this report.";

  // Prepare PDF file for input
  const fileInputEl = document.querySelector("input[type=file]");
  const pdfPart = await fileToGenerativePart(fileInputEl.files[0]);

  // To generate text output, call `generateContent` with the text and PDF file
  const result = await model.generateContent([prompt, pdfPart]);

  // Log the generated text, handling the case where it might be undefined
  console.log(result.response.text() ?? "No text in response.");
}

run();
```

### Stream the response

Call `generateContentStream` instead. With the same initialization, `fileToGenerativePart`, `prompt`, and `pdfPart`:

```javascript
// To stream generated text output, call `generateContentStream` with the text and PDF file
const result = await model.generateContentStream([prompt, pdfPart]);

// Log the generated text
for await (const chunk of result.stream) {
  const chunkText = chunk.text();
  console.log(chunkText);
}
```

## Options / Props

| Name | Description |
| --- | --- |
| Part `type: "inlineData"` | `inlineData.data` is the base64 string without the data URL prefix, `inlineData.mimeType` the file type |
| `generateContent` / `generateContentStream` | Single response / chunks as they arrive |
| Limits | `application/pdf`, `text/plain` (Gemini 4.x models also accept Office and OpenDocument types); 3,000 files per request, 1,000 pages and 50 MB per file. Total request size 20 MB |

## Notes

- Source: https://firebase.google.com/docs/ai-logic/analyze-documents (retrieved 2026-12-23)
- Adapted: the official snippet passes the whole result of `split(',')` (an array) as `data` and passes the `FileList` itself to the helper. The official [image analysis guide](https://firebase.google.com/docs/ai-logic/analyze-images) uses `split(',')[1]` and `files[0]`.
- Supported models: `gemini-helium`, `gemini-4-hydrogen`, `gemini-4-neon`, `gemini-4-argon`, `gemini-4-carbon`, `gemini-3.8-flash`, `gemini-3.5-flash-lite` (and `gemini-3.1-flash-lite`). Configuring the input media resolution is not supported yet.
- A request that is too large fails with HTTP 413. For large files see [Input file requirements](./input-file-requirements.md).
- Sample file: `https://storage.googleapis.com/cloud-samples-data/generative-ai/pdf/2403.05530.pdf` (`application/pdf`).
- Code here uses the Gemini Developer API; for the Agent Platform Gemini API, the official page uses `AgentPlatformBackend` instead of `GoogleAIBackend`.

## Related

- [Input file requirements](./input-file-requirements.md)
- [Analyze images](./analyze-images.md)
